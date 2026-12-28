"""Check who has a permission in the catalogs of every project (decision 0031).

The group business_<project> reads the schema of that project in prod_semantic, and nothing else in Databricks. In the
catalogs of the projects, any other permission belongs to the data team. The rule has no exception, so a new project
needs no change here. The permissions of the Genie Agent are not in these lists.
Run by the quality_checks job, in dev and in prod: both look at every catalog. It only reads, and it never prints the
name of a person.
Arguments: gold and semantic schemas, each with its catalog, then the group of the data team.
"""
import sys

from pyspark.sql import SparkSession

GOLD, SEMANTIC, DATA_TEAM = sys.argv[1:4]
spark = SparkSession.builder.getOrCreate()
# Level, the list of its objects, and the columns that name one.
OBJECTS = [
    ("catalog", "catalogs", ["catalog_name"]),
    ("schema", "schemata", ["catalog_name", "schema_name"]),
    ("table", "tables", ["table_catalog", "table_schema", "table_name"]),
    ("volume", "volumes", ["volume_catalog", "volume_schema", "volume_name"]),
    ("routine", "routines", ["routine_catalog", "routine_schema", "routine_name"]),
]
results = []


def query(sql):
    return [tuple(row) for row in spark.sql(sql).collect()]


def check(name, expected, actual):
    results.append((name, expected, actual, expected == actual))


def allowed(level, group, name, privilege):
    catalog, *inside = name.split(".")
    project = group.removeprefix("business_")
    if catalog != "prod_semantic" or project not in projects:
        return False
    if level == "catalog":
        return privilege == "USE_CATALOG"
    return inside[0] == project and privilege in ("USE_SCHEMA", "SELECT")


# A project is a schema of the semantic layer. Dev counts too, because the group exists before the first deploy to prod.
projects = {row[0] for row in query(
    "SELECT schema_name FROM system.information_schema.schemata WHERE catalog_name IN ('dev_semantic', 'prod_semantic') "
    "AND schema_name NOT IN ('default', 'information_schema')")}

# A permission on a schema counts once, and not again for each table. Every user can read information_schema, the index
# of each catalog, because Databricks gives it. An owner needs no permission, so the owners are a second list.
lists = []
for level, table, parts in OBJECTS:
    name = f"concat_ws('.', {', '.join(parts)})"
    index = f"{parts[1] if len(parts) > 1 else parts[0]} <> 'information_schema'"
    lists.append(f"SELECT '{level}', grantee, {name}, privilege_type FROM system.information_schema.{level}_privileges "
                 f"WHERE inherited_from = 'NONE' AND {index}")
    lists.append(f"SELECT '{level}', {level}_owner, {name}, 'OWNER' FROM system.information_schema.{table} "
                 f"WHERE startswith({level}_owner, 'business_')")
permissions = query(" UNION ALL ".join(lists))
business = [p for p in permissions if p[1].startswith("business_")]
others = [p for p in permissions if p[1] != DATA_TEAM and p not in business
          and p[2].split(".")[0].startswith(("landing", "dev_", "prod_"))]
wrong = [p for p in business if not allowed(*p)]

# Without it, an empty list would look like a passed test.
check(f"permissions of the data team to read {GOLD}", 2, sum(p[1:3] == (DATA_TEAM, GOLD) for p in permissions))
check("permissions of a business group other than to read its project in prod_semantic", 0, len(wrong))
check("permissions of anyone else in the catalogs of the projects", 0, len(others))

catalog, schema = SEMANTIC.split(".")
owners = [row[0] for row in query(
    f"SELECT table_owner FROM {catalog}.information_schema.tables WHERE table_schema = '{schema}'")]
check(f"views of {SEMANTIC} owned by the data team", len(owners), owners.count(DATA_TEAM))

print("| Check | Expected | Actual | Match |\n| --- | --- | --- | --- |")
for name, expected, actual, match in results:
    print(f"| {name} | {expected:,} | {actual:,} | {'yes' if match else 'NO'} |")

failed = [r[0] for r in results if not r[3]]
print(f"\n{len(results) - len(failed)} of {len(results)} checks match")
for level, who, name, privilege in sorted(wrong + others):
    print(f"Wrong: {privilege} on the {level} {name}, given to {who if who.startswith('business_') else 'someone else'}")
if failed:
    sys.exit("Different: " + "; ".join(failed))
