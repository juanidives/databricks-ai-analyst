"""Assemble the Genie Agent from src/genie/sales_analyst into one JSON file per target, in build/.

The bundle runs it before every validate and deploy, so the agent in Databricks is always the one in the repository.
The JSON cannot hold bundle variables, so the schema names are read from databricks.yml and written here.
"""
import hashlib
import json
from pathlib import Path
from string import Template

import yaml

ROOT = Path(__file__).resolve().parent.parent
AGENT = ROOT / "src" / "genie" / "sales_analyst"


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
catalog = bundle["variables"]["catalog"]["default"]
for target, settings in bundle["targets"].items():
    file = ROOT / "build" / target / "sales_analyst.geniespace.json"
    file.parent.mkdir(parents=True, exist_ok=True)
    space = build(*(f"{catalog}.{settings['variables'][schema]}" for schema in ("semantic_schema", "gold_schema")))
    file.write_text(json.dumps(space, indent=2, ensure_ascii=False), encoding="utf-8")
