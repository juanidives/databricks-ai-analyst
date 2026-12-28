"""Check who has a permission in the catalogs of every project (decision 0031).

The group business_<project> reads the schema of that project in prod_semantic, and nothing else in Databricks. In the
catalogs of the projects, any other permission belongs to the data team. The rule has no exception, so a new project
needs no change here.
Run by the quality_checks job, in dev and in prod: both look at every catalog. It only reads, and it never prints the
name of a person.
Arguments: gold and semantic schemas, each with its catalog, then the group of the data team.
"""
import sys

from pyspark.sql import SparkSession

GOLD, SEMANTIC, DATA_TEAM = sys.argv[1:4]
spark = SparkSession.builder.getOrCreate()
OBJECTS = {
    "catalog": ["catalog_name"],
    "schema": ["catalog_name", "schema_name"],
    "table": ["table_catalog", "table_schema", "table_name"],
    "volume": ["volume_catalog", "volume_schema", "volume_name"],
    "routine": ["routine_catalog", "routine_schema", "routine_name"],
}
results = []


def check(name, expected, actual):
    results.append((name, expected, actual, expected == actual))


def allowed(level, group, name, privilege):
    catalog, *inside = name.split(".")
    if catalog != "prod_semantic":
        return False
    if level == "catalog":
        return privilege == "USE_CATALOG"
    return inside[0] == group.removeprefix("business_") and privilege in ("USE_SCHEMA", "SELECT")


# The owner of an object needs no permission, so it is not in these lists. A permission on a schema counts once, and not
# again for each table. Every user can read information_schema, the index of each catalog, because Databricks gives it.
lists = [f"SELECT '{level}', grantee, concat_ws('.', {', '.join(parts)}), privilege_type "
         f"FROM system.information_schema.{level}_privileges "
         f"WHERE inherited_from = 'NONE' AND {parts[1] if len(parts) > 1 else parts[0]} <> 'information_schema'"
         for level, parts in OBJECTS.items()]
permissions = [tuple(row) for row in spark.sql(" UNION ALL ".join(lists)).collect()]
business = [p for p in permissions if p[1].startswith("business_")]
others = [p for p in permissions if p[1] != DATA_TEAM and p not in business
          and p[2].split(".")[0].startswith(("landing", "dev_", "prod_"))]
wrong = [p for p in business if not allowed(*p)] + others

# Without it, an empty list would look like a passed test.
check(f"permissions of the data team to read {GOLD}", 2, sum(p[1:3] == (DATA_TEAM, GOLD) for p in permissions))
check("permissions of a business group other than to read its project in prod_semantic", 0, sum(p in business for p in wrong))
check("permissions of anyone else in the catalogs of the projects", 0, len(others))

catalog, schema = SEMANTIC.split(".")
owners = [row[0] for row in spark.sql(
    f"SELECT table_owner FROM {catalog}.information_schema.tables WHERE table_schema = '{schema}'").collect()]
check(f"views of {SEMANTIC} owned by the data team", len(owners), owners.count(DATA_TEAM))

print("| Check | Expected | Actual | Match |\n| --- | --- | --- | --- |")
for name, expected, actual, match in results:
    print(f"| {name} | {expected:,} | {actual:,} | {'yes' if match else 'NO'} |")

failed = [r[0] for r in results if not r[3]]
print(f"\n{len(results) - len(failed)} of {len(results)} checks match")
for level, who, name, privilege in sorted(wrong):
    print(f"Wrong: {privilege} on the {level} {name}, given to {who if who.startswith('business_') else 'someone else'}")
if failed:
    sys.exit("Different: " + "; ".join(failed))
