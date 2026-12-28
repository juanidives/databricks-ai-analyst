"""Assemble the Genie Agent from src/genie/sales_analyst, with the questions of the evaluation round, in build/.

The bundle runs it every time it is loaded, so the agent in Databricks is always the one in the repository.
The JSON cannot hold bundle variables, so the schema names are read from databricks.yml and written here.
"""
import hashlib
import json
from pathlib import Path
from string import Template

import yaml

ROOT = Path(__file__).resolve().parent.parent
AGENT = ROOT / "src" / "genie" / "sales_analyst"
EVALUATION = ROOT / "evaluation"


def read_yaml(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def new_id(text):
    # Genie asks for an ID of 32 hexadecimal characters. Taken from the text, it stays the same in every build.
    return hashlib.md5(text.encode()).hexdigest()


def by_id(items):
    return sorted(items, key=lambda item: item["id"])


def metric_view(view, schema):
    definition = read_yaml(ROOT / "src" / "semantic" / f"{view['name']}.metric_view.yaml")
    names = [column["name"] for part in ("dimensions", "measures") for column in definition[part]]
    hidden = view.get("hidden", [])
    if unknown := set(hidden) - set(names):
        raise SystemExit(f"tables.yml hides columns that do not exist in {view['name']}: {sorted(unknown)}")
    columns = []
    for name in sorted(names):
        # Off in every column, on purpose: see tables.yml.
        column = {"column_name": name, "enable_format_assistance": False, "enable_entity_matching": False}
        columns.append(column | ({"exclude": True} if name in hidden else {}))
    return {"identifier": f"{schema}.{view['name']}", "column_configs": columns}


def gold_table(table, schema):
    columns = [{"column_name": name, "exclude": True} for name in table["hidden"]]
    columns += [{"column_name": name, "enable_format_assistance": True, "enable_entity_matching": True}
                for name in table["sample_values"]]
    return {
        "identifier": f"{schema}.{table['name']}",
        "description": [table["description"]],
        "column_configs": sorted(columns, key=lambda column: column["column_name"]),
    }


def sql_example(path, schema):
    question, guidance, sql = path.read_text(encoding="utf-8").split("\n", 2)
    return {
        "id": new_id(path.name),
        "question": [question.removeprefix("-- question: ")],
        "sql": [Template(sql).substitute(semantic_schema=schema).strip()],
        "usage_guidance": [guidance.removeprefix("-- guidance: ")],
    }


def benchmark(schema):
    # Only the set of the round goes in, so the agent never holds a final question before the final test (decision 0023).
    source = read_yaml(EVALUATION / "questions.yaml")
    current = source["round"]
    if current == "trial":
        source = read_yaml(EVALUATION / "trial.yaml")
    chosen = [question for question in source["questions"] if question["set"] == current]
    if not chosen:
        raise SystemExit(f"questions.yaml: no question belongs to the round '{current}'")
    items = []
    for question in chosen:
        sql = Template(question.get("answer_sql", "")).substitute(semantic_schema=schema).strip()
        for letter, phrasing in zip("ab", question["phrasings"]):
            items.append({
                "id": new_id(question["id"] + letter),
                "question": [phrasing["text"]],
                "answer": [{"format": "SQL", "content": [sql] if sql else []}],
                "evaluation_note": [question["note"]],
            })
    return {"questions": by_id(items)}


def build(semantic, gold):
    space = read_yaml(AGENT / "space.yml")
    sources = read_yaml(AGENT / "tables.yml")
    # Genie asks for every list in order of name or ID.
    return {
        "version": 2,
        "config": {"sample_questions": by_id([{"id": new_id(q), "question": [q]} for q in space["sample_questions"]])},
        "data_sources": {
            "metric_views": sorted((metric_view(view, semantic) for view in sources["metric_views"]), key=lambda s: s["identifier"]),
            "tables": sorted((gold_table(table, gold) for table in sources["tables"]), key=lambda s: s["identifier"]),
        },
        "instructions": {
            "text_instructions": [{"id": new_id("instructions"), "content": [space["instructions"]]}],
            "example_question_sqls": by_id([sql_example(path, semantic) for path in (AGENT / "sql_examples").glob("*.sql")]),
        },
    }


bundle = read_yaml(ROOT / "databricks.yml")
for target, settings in bundle["targets"].items():
    file = ROOT / "build" / target / "sales_analyst.geniespace.json"
    file.parent.mkdir(parents=True, exist_ok=True)
    semantic, gold = (f"{settings['variables']['catalog']}.{bundle['variables'][schema]['default']}"
                      for schema in ("semantic_schema", "gold_schema"))
    space = build(semantic, gold)
    # The rounds run in dev. The agent of the business users holds no evaluation question.
    if target == "dev":
        space["benchmarks"] = benchmark(semantic)
    file.write_text(json.dumps(space, indent=2, ensure_ascii=False), encoding="utf-8")
