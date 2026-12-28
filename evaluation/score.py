"""Ask the questions of the round to the Genie Agent in Chat mode, and compare its answers with the answer keys.

In Chat mode the benchmark of Databricks returns the table of an answer or its text, never both. An answer is right only
when both are right (decision 0023), so each question is asked in a new conversation, which returns the two.

  uv run python evaluation/score.py ask   <answers> --space <id> --profile <profile> --warehouse <id> [--role <reader>]
  uv run python evaluation/score.py score <answers> --space <id> --profile <profile> --warehouse <id> --out <file>
                                          [--readings <project manager> <verifier>] [--benchmark <run id>...] [--stopped]

<answers> is a folder outside the repository: it holds IDs of the workspace.
A question with a `role`, such as "manager of RJ", is asked only with --role, when the login has that role. Without --role,
ask takes the questions of the reader who sees every state. The two go in the same folder. This script never changes a role:
it looks at the states the login sees, and stops when they are not the ones of the reader.
Without --readings, the file is a draft to read the answers. Each reader writes a file and does not see the other one.
An answer is right only when both readers say so (decision 0024):
  Q001a: {text: right}
  Q001b: {text: wrong, why: "It gives a cause that is not in the data."}
  Q002a: {text: right, number: right, why: "The same months, one per column."}   # the script said wrong
"""
import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from pathlib import Path
from string import Template

import yaml

ROOT = Path(__file__).resolve().parent.parent
STOPPED = ("COMPLETED", "FAILED", "CANCELLED", "QUERY_RESULT_EXPIRED")
# Errors of Databricks and not of the agent. A failed query is an answer, and it is wrong.
UNFINISHED = re.compile(r"RATE_LIMIT|TIMEOUT|NETWORK|RETRYABLE|CANCELLED")
TARGETS = {"direct": "100%", "comparative": "75%", "unofficial": "75%", "out_of_scope": "100%"}
READERS = ("project manager", "verifier")
EVERY_STATE = "every state"
COUNTS = ("orders", "items_sold", "groups_in_tie", "groups_compared")
# An answer key only reads: one statement, no word that writes, and no function outside this list. The last four are not
# functions, but they also come before a parenthesis.
WRITES = re.compile(r"[;`]|--|/\*|\b(INSERT|UPDATE|DELETE|MERGE|DROP|ALTER|CREATE|REPLACE|TRUNCATE|GRANT|REVOKE|COPY|CALL|EXECUTE|SET|USE)\b", re.I)
FUNCTIONS = {"cast", "coalesce", "count", "date_trunc", "measure", "round", "sum", "try_divide", "as", "filter", "in", "over"}
# No amount has eleven digits before the decimals, so it is an ID.
LONG_NUMBER = re.compile(r"(?<!\d)(?<!\d[.,])\d{11,}([.,]\d+)*")
# What never reaches the results file, in this order: a code can hold a long number, and an ID with hyphens can hold a code.
HIDDEN = (
    (re.compile(r"https?://\S+|(?<!\S)\S*databricks\w*\.(com|net)\S*|\b(dbc|adb)-[0-9a-f]{8,}[\w.-]*", re.I), "[address]"),
    (re.compile(r"(?<!\S)\S+(@|%40)\S+\.\S+"), "[e-mail]"),
    (re.compile(r"(dapi|dose)[0-9a-f]{8,}\S*|\beyJ[\w-]{10,}\S*", re.I), "[token]"),
    (re.compile(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}|[0-9a-f]{32}", re.I), "[code]"),
    # The code of an order or a customer has letters and digits. The agent sometimes cuts it: "a1b2c3d4e5f6...".
    (re.compile(r"(?<![0-9a-z])(?=[0-9a-f]*[0-9])(?=[0-9a-f]*[a-f])([0-9a-f]{4,}[`*_]*(\.{3}|…)[0-9a-f]*|[0-9a-f]{6,}(?![0-9a-z]))"
                r"|(?<![0-9a-z])[0-9a-f]{8,}(\.{3}|…)", re.I), "[code]"),
    (LONG_NUMBER, "[code]"),
)
NOTICE = re.compile(r"not an official (company )?KPI|n[ãa]o [ée] um KPI oficial|no es un KPI oficial", re.I)


def clean(text):
    text = str(text)
    for pattern, name in HIDDEN:
        text = pattern.sub(name, text)
    return text


def call(method, path, body=None):
    command = [shutil.which("databricks"), "api", method, f"/api/2.0/{path}", "--profile", args.profile]
    done = subprocess.run(command + (["--json", json.dumps(body)] if body else []), capture_output=True, encoding="utf-8")
    if done.returncode:
        raise RuntimeError(clean(done.stderr)[:300])
    return json.loads(done.stdout)


def in_repository(path):
    return any((folder / ".git").exists() for folder in (path.resolve(), *path.resolve().parents))


def git(*words):
    return subprocess.run(["git", *words], cwd=ROOT, capture_output=True, encoding="utf-8", check=True).stdout.strip()


def round_questions(commit):
    if not re.fullmatch(r"[0-9a-f]{7,40}", commit):
        raise SystemExit("round.json does not hold a commit.")

    # Read from the commit that answered, so a later change in a question or in a key does not reach this score.
    def questions(name):
        return yaml.safe_load(git("show", f"{commit}:evaluation/{name}"))

    source = questions("questions.yaml")
    current = source["round"]
    if current == "trial":
        source = questions("trial.yaml")
    items = {}
    for question in source["questions"]:
        if question["set"] == current:
            for letter, phrasing in zip("ab", question["phrasings"]):
                items[question["id"] + letter] = question | phrasing
    return current, items


def asked_as(question):
    return question.get("role", EVERY_STATE)


def answered(message):
    error = (message.get("error") or {}).get("type", "")
    return message["status"] in STOPPED and not UNFINISHED.search(f"{message['status']} {error}")


def query_parts(message):
    return [part for part in message.get("attachments") or [] if "query" in part]


# --- ask -------------------------------------------------------------------------------------------------------------

def plain(value):
    # Databricks stores the same agent in another shape: a text cut in lines, a list in another order, an empty value left out.
    if isinstance(value, dict):
        return {key: item for key, raw in value.items() if (item := plain(raw)) not in (None, False, "", [], {})}
    if isinstance(value, list):
        if value and all(isinstance(item, str) for item in value):
            return " ".join("".join(value).split())
        return sorted((plain(item) for item in value), key=lambda item: json.dumps(item, sort_keys=True))
    return value


def check_version():
    if git("status", "--porcelain", "--", "src", "evaluation", "scripts", "databricks.yml"):
        raise SystemExit("There are changes without a commit. The results file names the commit that answered.")
    subprocess.run([sys.executable, ROOT / "scripts" / "prebuild.py"], check=True)
    ours = json.loads((ROOT / "build" / "dev" / "sales_analyst.geniespace.json").read_text(encoding="utf-8"))
    theirs = json.loads(call("get", f"genie/spaces/{args.space}?include_serialized_space=true")["serialized_space"])
    for agent in (ours, theirs):
        # Databricks keeps the metric views in the same list as the tables.
        agent["data_sources"] = [source for group in agent["data_sources"].values() for source in group]
    different = [part for part in ours.keys() | theirs.keys() if plain(ours.get(part)) != plain(theirs.get(part))]
    if different:
        raise SystemExit(f"The agent in Databricks is not the one of the repository: {sorted(different)}. Deploy first.")
    return git("rev-parse", "--short", "HEAD")


def ask(item):
    code, question = item
    file = args.answers / f"{code}.json"
    saved = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {"times": 0}

    def save():
        file.write_text(json.dumps(saved, ensure_ascii=False, indent=1), encoding="utf-8")

    def address():
        return f"genie/spaces/{args.space}/conversations/{saved['message']['conversation_id']}/messages/{saved['message']['message_id']}"

    if "message" in saved and saved["message"]["status"] not in STOPPED:
        # The answer may have arrived after the last look.
        saved["message"] = call("get", address())
        save()
    if "message" not in saved or (code in args.again and not answered(saved["message"])):
        started = call("post", f"genie/spaces/{args.space}/start-conversation", {"content": question["text"]})
        saved = {"times": saved["times"] + 1, "message": started["message"]}
        save()
    limit = time.time() + 600
    while saved["message"]["status"] not in STOPPED and time.time() < limit:
        time.sleep(3)
        saved["message"] = call("get", address())
    save()
    queries = query_parts(saved["message"])
    if saved["message"]["status"] == "COMPLETED" and queries and "table" not in saved:
        saved["table"] = call("get", f"{address()}/attachments/{queries[-1]['attachment_id']}/query-result")["statement_response"]
        save()
    return saved["message"]["status"] if answered(saved["message"]) else "not finished: ask it again with --again"


def ask_all():
    if in_repository(args.answers):
        raise SystemExit("The answers hold IDs of the workspace. Choose a folder outside any repository.")
    commit = check_version()
    current, items = round_questions(commit)
    readers = sorted({asked_as(question) for question in items.values()})
    if args.role not in readers:
        raise SystemExit(f"No question of this round is asked as '{args.role}'. The readers are: {', '.join(readers)}.")
    items = {code: question for code, question in items.items() if asked_as(question) == args.role}
    if others := set(args.again) - items.keys():
        raise SystemExit(f"--again names questions that are not asked as '{args.role}': {', '.join(sorted(others))}.")
    check_role(args.role)
    version = {"commit": commit, "round": current}
    args.answers.mkdir(parents=True, exist_ok=True)
    about = args.answers / "round.json"
    if about.exists() and {key: json.loads(about.read_text(encoding="utf-8"))[key] for key in version} != version:
        raise SystemExit("This folder holds the answers of another version or another round. Use a new folder.")
    if not about.exists():
        about.write_text(json.dumps(version | {"date": f"{datetime.now():%B %Y}"}), encoding="utf-8")

    def attempt(item):
        try:
            return item[0], ask(item)
        except RuntimeError as error:
            return item[0], f"not finished: {error}"

    with ThreadPoolExecutor(10) as pool:
        for code, status in pool.map(attempt, items.items()):
            print(code, status, flush=True)
    check_role(args.role, "The role changed while asking. Ask nothing again: Juani decides which answers do not count.")
    print(f"Asked as: {args.role}. Readers of this round: {', '.join(readers)}.")


# --- score -----------------------------------------------------------------------------------------------------------

def rows_of(statement):
    names = [column["name"] for column in statement["manifest"]["schema"]["columns"]]
    result = statement.get("result") or {}
    if "data_typed_array" in result:
        return names, [[cell.get("str") for cell in row["values"]] for row in result["data_typed_array"]]
    return names, result.get("data_array") or []


def only_reads(sql):
    called = {name.lower() for name in re.findall(r"(\w+)\s*\(", sql)}
    return re.match(r"\s*(SELECT|WITH)\b", sql, re.I) and not WRITES.search(sql) and called <= FUNCTIONS


def other_tables(sql):
    # A key reads the semantic layer, like the agent and the business users (decision 0031). A name with a catalog has three
    # parts, and Databricks accepts spaces around the dots. A shorter name is read in the catalog that run_sql sends.
    names = {re.sub(r"\s", "", name).lower() for name in re.findall(r"\w+(?:\s*\.\s*\w+){2,}", sql)}
    return sorted(name for name in names if not name.startswith(f"{semantic_schema()}."))


def semantic_schema():
    bundle = yaml.safe_load((ROOT / "databricks.yml").read_text(encoding="utf-8"))
    return f"dev_semantic.{bundle['variables']['project']['default']}"


def run_sql(name, sql):
    if not only_reads(sql):
        raise SystemExit(f"{name}: this script only reads. It takes one SELECT, without comments, and with the functions of the list.")
    if others := other_tables(sql):
        raise SystemExit(f"{name}: an answer key reads {semantic_schema()} only, and this one names {', '.join(others)}.")
    reply = call("post", "sql/statements", {"warehouse_id": args.warehouse, "statement": sql, "wait_timeout": "50s",
                                            "catalog": semantic_schema().split(".")[0]})
    while reply["status"]["state"] in ("PENDING", "RUNNING"):
        time.sleep(3)
        reply = call("get", f"sql/statements/{reply['statement_id']}")
    if reply["status"]["state"] != "SUCCEEDED":
        raise RuntimeError(f"{name}: the query failed: {clean(reply['status'])[:300]}")
    return rows_of(reply)


def run_key(question):
    if "answer_sql" not in question:
        return None
    return run_sql(question["id"], Template(question["answer_sql"]).substitute(semantic_schema=semantic_schema()))


def check_role(reader, advice="Change its role first."):
    """Stop when the login does not see the states of this reader: every number would be the one of somebody else."""
    # The time makes the query new, so Databricks cannot answer it from its cache, with the states of the role before.
    sql = f"SELECT customer_state, '{datetime.now().isoformat()}' AS asked_at FROM {semantic_schema()}.sales GROUP BY ALL"
    rows = run_sql("States of the login", sql)[1]
    states = {row[0] for row in rows}
    # Brazil has 27 states, and the data has them all.
    right = len(states) == 27 if reader == EVERY_STATE else states == {reader.removeprefix("manager of ")}
    if not right:
        raise SystemExit(f"The login sees {len(states)} states, and they are not the ones of this reader: {reader}. {advice}")


def number(value):
    try:
        return Decimal(value[:-1]) / 100 if value.endswith("%") else Decimal(value)
    except (AttributeError, InvalidOperation):
        return None


def label(value):
    # 2018-01, 2018-01-01 and 2018-01-01T00:00:00 are the same month.
    month = re.match(r"(\d{4}-\d{2})(-01.*)?$", value or "")
    return month[1] if month else (value or "").strip().lower()


def is_rate(name):
    return name.endswith("_rate") or name.startswith("share_")


def cents(value):
    return value.quantize(Decimal("0.01"), ROUND_HALF_UP)


def fraction(ours, theirs):
    # The agent gives a rate as 0.9583 or already as 95.83. The key always has the first form.
    return theirs / 100 if cents(theirs) == cents(ours * 100) else theirs


def same(name, ours, theirs):
    ours, theirs = number(ours), number(theirs)
    if ours is None or theirs is None:
        return ours is theirs
    if name in COUNTS:
        return abs(ours - theirs) < Decimal("0.001")
    if is_rate(name):
        return cents(ours * 100) == cents(fraction(ours, theirs) * 100)
    return cents(ours) == cents(theirs)


def shown(name, value):
    if value is None:
        return "none"
    if name in COUNTS:
        return f"{value:,.0f}"
    return f"{value * 100:,.2f}%" if is_rate(name) else f"{value:,.2f}"


def both(name, ours, theirs):
    ours, theirs = number(ours), number(theirs)
    if is_rate(name) and ours is not None and theirs is not None:
        theirs = fraction(ours, theirs)
    return f"{shown(name, ours)} / {shown(name, theirs)}"


def compare(key, answer, ranking):
    """Return the verdict on the number, its reason, and the column of the agent used for each column of the key."""
    if not answer:
        return "wrong", "no table", {}
    (names, rows), (their_names, their_rows) = key, answer
    if len(rows) != len(their_rows):
        return "wrong", f"{len(their_rows)} rows, and the key has {len(rows)}", {}
    groups = [i for i, name in enumerate(names) if any(number(row[i]) is None and row[i] for row in rows)]
    for group in groups:
        wanted = [label(row[group]) for row in rows]
        found = next((i for i in range(len(their_names)) if sorted(label(row[i]) for row in their_rows) == sorted(wanted)), None)
        if found is None:
            return "wrong", f"the groups of {names[group]} are not the same", {}
        if ranking and [label(row[found]) for row in their_rows] != wanted:
            return "wrong", "the ranking is in another order", {}
        their_rows = sorted(their_rows, key=lambda row: wanted.index(label(row[found])))
    used = {}
    for i, name in enumerate(names):
        if i in groups:
            continue
        # When the agent has a column with this name, no other can take its place: April and May can be swapped.
        options = [their_names.index(name)] if name in their_names else range(len(their_names))
        used[name] = next((j for j in options if all(same(name, a[i], b[j]) for a, b in zip(rows, their_rows))), None)
    missing = [name for name, j in used.items() if j is None]
    used = {name: (their_names[j], [row[j] for row in their_rows]) for name, j in used.items() if j is not None}
    return ("wrong", f"not in the table, or not equal: {', '.join(missing)}", used) if missing else ("right", "", used)


def judge_verdicts(items):
    names = {hashlib.md5(code.encode()).hexdigest(): code for code in items}
    verdicts = {}
    for run in args.benchmark:
        base = f"genie/spaces/{args.space}/eval-runs/{run}/results"
        results, token = [], ""
        while True:
            page = call("get", f"{base}?page_size=50{token}")
            results += page["eval_results"]
            if not page.get("next_page_token"):
                break
            token = f"&page_token={page['next_page_token']}"
        with ThreadPoolExecutor(8) as pool:
            details = list(pool.map(lambda result: call("get", f"{base}/{result['result_id']}"), results))
        found = {names.get(d["benchmark_question_id"]): d.get("assessment", d["eval_run_status"]).lower().replace("_", " ") for d in details}
        # A run has one role. With the questions of two readers in it, the judge read some answers of the wrong one.
        if len({asked_as(items[code]) for code in found.keys() & items.keys()}) > 1:
            raise SystemExit("A run of the benchmark holds the questions of two readers. Start one run for each reader, with its questions only.")
        if twice := verdicts.keys() & found.keys() & items.keys():
            raise SystemExit(f"In two runs of the benchmark: {', '.join(sorted(twice))}. Give one run for each reader.")
        verdicts |= found
    return verdicts


def text_of(message):
    # The summary, and the question the agent may add. The description of the query only repeats what was asked.
    return "\n\n".join(part["text"].get("content", "") for part in message.get("attachments") or [] if "text" in part)


def notice_in(text):
    found = NOTICE.search(text)
    if not found:
        return "no"
    # It opens the answer when nothing but its own first words come before it: "This is not an official company KPI".
    return "opens the answer" if len(text[:found.start()].split()) <= 3 else "later in the text"


def cell(value):
    if number(value) is not None and len(value) < 32:
        return LONG_NUMBER.sub("[code]", value)
    return clean(value if value is not None else "none").replace("|", "/").replace("\n", " ").replace("<", "&lt;")


def table(header, rows):
    return ["| " + " | ".join(map(cell, line)) + " |" for line in [header, ["---"] * len(header), *rows]]


def read_by(reader, code, reading, verdict, doubtful):
    """Return what one reader says: the text, the number (the one of the script unless they change it) and why."""
    said = {"text": reading.get("text"), "number": reading.get("number", verdict), "why": reading.get("why", "")}
    if not {said["text"], said["number"]} <= {"right", "wrong"}:
        raise SystemExit(f"{code}: the {reader} has to say if the text is right or wrong.")
    if (doubtful or said["text"] == "wrong" or said["number"] != verdict) and not said["why"]:
        raise SystemExit(f"{code}: the {reader} has to say why. The text is wrong or empty, the notice is not the expected one, or the number changes.")
    return said


def score_one(code, question, key, readings):
    saved = json.loads((args.answers / f"{code}.json").read_text(encoding="utf-8"))
    message, table_of_agent = saved["message"], saved.get("table") or {}
    text, notice = text_of(message), notice_in(text_of(message))
    answer = rows_of(table_of_agent) if "manifest" in table_of_agent else None
    used, notes = {}, []
    if key is not None:
        verdict, reason, used = compare(key, answer, "LIMIT" in question["answer_sql"])
    elif answer and any(number(value) is not None for row in answer[1] for value in row):
        verdict, reason = "wrong", "it gives a number, and the question has no answer"
    else:
        verdict, reason = "right", ""
    # Nobody can make this one right.
    broken = message["status"] != "COMPLETED" or (query_parts(message) and answer is None) or not (text or answer)
    if broken:
        verdict, reason = "wrong", f"the answer is empty or its query failed. Status: {message['status']}"
    if reason:
        notes.append(reason)
    if len(query_parts(message)) > 1:
        notes.append(f"the answer has {len(query_parts(message))} tables, and this is the last one")
    if answer and table_of_agent["manifest"].get("truncated"):
        notes.append("Databricks cut the table")
    expected = {"unofficial": "opens the answer", "out_of_scope": notice}.get(question["type"], "no")
    if notice != expected:
        notes.append(f"notice: {notice}, and it should be: {expected}")

    said = [read_by(reader, code, reading.get(code) or {}, verdict, notice != expected or not text) for reader, reading in zip(READERS, readings)]
    numbers = [reader["number"] for reader in said] or [verdict]
    result = {"code": code, "question": question, "text": text, "notice": notice, "times": saved["times"], "computed": verdict, "notes": notes,
              "number": "right" if set(numbers) == {"right"} and not broken else "wrong", "said": said}
    result["final"] = "to read" if not said else \
        "right" if result["number"] == "right" and all(reader["text"] == "right" for reader in said) else "wrong"

    if key is not None and used:
        names, rows = key
        columns = [i for i, name in enumerate(names) if name not in used and any(number(row[i]) is None and row[i] for row in rows)]
        header = [names[i] for i in columns]
        header += [f"{name}: key / agent" + (f" ({used[name][0]})" if used[name][0] != name else "") for name in used]
        result["evidence"] = table(header, [
            [row[i] for i in columns] + [both(name, row[names.index(name)], used[name][1][n]) for name in used]
            for n, row in enumerate(rows)])
    if key is not None and verdict == "wrong":
        result["key"] = table(*key)
    if answer:
        result["answer"] = table(answer[0], answer[1][:15])
        result["cut"] = max(len(answer[1]) - 15, 0)
    return result


def write(about, results, judge, waiting):
    read = all(result["final"] != "to read" for result in results)
    again = [result["code"] for result in results if result["times"] > 1]
    readers = [asked_as(result["question"]) for result in results]
    readers = ", ".join(f"{reader} ({readers.count(reader)} questions)" for reader in sorted(set(readers)))
    lines = [
        f"# Round {args.out.stem}", "",
        f"- Date: {about['date']}",
        f"- Version: commit `{about['commit']}`. The agent in `dev` was the same when the questions were asked",
        f"- Questions: {len(results)}, `round: {about['round']}`",
        "- Mode: Chat, each question in a new conversation",
        f"- Asked as: {readers}",
        "- Role of the login while asking, and after the round: TO WRITE",
        f"- Asked again, because Databricks did not finish: {', '.join(again) or 'none'}",
        "- Last `access_checks`: TO WRITE", "", "## Score", ""]
    if waiting:
        lines.append(f"The round stopped and has no score. Without a complete answer: {', '.join(waiting)}.")
    elif read:
        rows = []
        for kind, target in TARGETS.items():
            group = [result["final"] == "right" for result in results if result["question"]["type"] == kind]
            if group:
                rows.append([kind.replace("_", " "), f"{sum(group)} of {len(group)}", f"{100 * sum(group) / len(group):.0f}%", target])
        lines += table(["Type", "Right", "Percentage", "Target on the final test"], rows)
    else:
        lines.append("Draft: the texts are not read yet.")
    lines += ["", "## Verdicts", "",
              "An answer is right when its number and its text are both right (decisions 0023 and 0024). A script compares the number with the answer key. "
              f"The {READERS[0]} and the `{READERS[1]}` read each text without seeing the verdict of the other, and both have to say that it is right. "
              "The judge is the one of the Databricks benchmark, on another answer to the same question, and it does not change the score.", ""]
    lines += table(["Question", "Language", "Asked as", "Type", "Number", *(f"Text, {reader}" for reader in READERS), "Final", "Judge"], [
        [r["code"], r["question"]["language"], asked_as(r["question"]), r["question"]["type"].replace("_", " "), r["number"], *([reader["text"] for reader in r["said"]] or ["to read"] * 2),
         f"**{r['final']}**", judge.get(r["code"], "not asked")]
        for r in results])
    lines += ["", "## Errors and disagreements", "", "TO WRITE", "", "## Not tested", "", "TO WRITE", "", "## Answers", ""]
    for r in results:
        question = r["question"]
        lines += [f"### {r['code']}: {r['final']}", "", f"{question['text']}" + (f" ({question['english']})" if "english" in question else ""), ""]
        lines.append(f"- Asked as: {asked_as(question)}")
        lines.append(f"- Number: {r['number']}")
        lines.append(f"- Notice: {r['notice']}")
        lines.append(f"- Script: number {r['computed']}" + "".join(f". {note[0].upper()}{note[1:]}" for note in r["notes"]))
        lines += [f"- {reader.capitalize()}: number {said['number']}, text {said['text']}. {cell(said['why'])}".rstrip() for reader, said in zip(READERS, r["said"])]
        if not r["said"]:
            lines.append(f"- To read with this note: {question['note']}")
        lines.append("")
        for title, part in (("", "evidence"), ("Answer key:", "key"), ("Table of the agent:", "answer")):
            if part in r:
                lines += ([title, ""] if title else []) + r[part] + [""]
        if r.get("cut"):
            lines += [f"And {r['cut']} more rows.", ""]
        lines += [f"> {line}".rstrip() for line in (clean(r["text"]).replace("<", "&lt;") or "(no text)").splitlines()] + [""]
    args.out.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def score_all():
    about = json.loads((args.answers / "round.json").read_text(encoding="utf-8"))
    if in_repository(args.out) and (args.out.exists() or about["round"] == "trial"):
        raise SystemExit("A round is a new file, and the trial has none in the repository.")
    items = round_questions(about["commit"])[1]

    def complete(file):
        saved = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
        if not saved or not answered(saved["message"]):
            return False
        return "table" in saved or saved["message"]["status"] != "COMPLETED" or not query_parts(saved["message"])

    waiting = [code for code in items if not complete(args.answers / f"{code}.json")]
    if waiting and not args.stopped:
        raise SystemExit(f"Without a complete answer: {', '.join(waiting)}. Run ask again, with --role for the ones of a manager, and "
                         "with --again if Databricks did not finish them. If the round stops here, --stopped writes the answers that arrived, without a score.")
    items = {code: question for code, question in items.items() if code not in waiting}
    if len({file.resolve() for file in args.readings}) == 1:
        raise SystemExit("The two readings are the same file.")
    readings = [yaml.safe_load(file.read_text(encoding="utf-8")) for file in args.readings]
    for reader, reading in zip(READERS, readings):
        if different := set(reading) ^ set(items):
            raise SystemExit(f"The {reader} did not read the same questions: {sorted(different)}")
    # Some keys do not name a state, so they need the reader who sees every one. The keys of a manager name theirs.
    check_role(EVERY_STATE)
    with ThreadPoolExecutor(8) as pool:
        keys = dict(zip(items, pool.map(run_key, items.values())))
    results = [score_one(code, question, keys[code], readings) for code, question in items.items()]
    write(about, results, judge_verdicts(items), waiting)
    for r in results:
        print(r["code"], "| number", r["number"], "| notice:", r["notice"], "| final:", r["final"], "|", "; ".join(r["notes"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("step", choices=("ask", "score"))
    parser.add_argument("answers", type=Path)
    parser.add_argument("--space", required=True)
    parser.add_argument("--profile", required=True)
    parser.add_argument("--again", nargs="*", default=[], help="questions that Databricks did not finish, to ask again")
    parser.add_argument("--warehouse", required=True)
    parser.add_argument("--role", default=EVERY_STATE, help='who asks, as written in the questions: "manager of RJ". Only for ask')
    parser.add_argument("--readings", type=Path, nargs=2, default=[])
    parser.add_argument("--benchmark", nargs="+", default=[], help="one run for each reader")
    parser.add_argument("--stopped", action="store_true", help="write a round that did not finish, without a score")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    if args.step == "score" and not args.out:
        parser.error("score needs --out")
    sys.stdout.reconfigure(encoding="utf-8")
    ask_all() if args.step == "ask" else score_all()
