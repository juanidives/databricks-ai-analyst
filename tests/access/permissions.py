"""Check who has a permission in the catalogs of every project (decision 0031), and that gold keeps its filters and masks.

The group business_<project> reads the schema of that project in prod_semantic, and nothing else in Databricks. In the
catalogs of the projects, any other permission belongs to the data team. Only the data team and the person who deploys
own something there. The rule has no exception, so a new project needs no change here.
The person who deploys owns the catalogs and the schemas until src/platform/catalogs.sql gives them to the data team
(decision 0028). This check accepts both owners, so it does not show whether that step ran.
It does not look at the permissions of the Genie Agent, the members of the groups, shares, external locations or models.
Run by the quality_checks job, in dev and in prod. Both look at the permissions and the owners of every catalog. The views,
the filters and the masks are the ones of the target that runs. It only reads, and it never prints the name of a person.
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
                 f"WHERE {index} AND (startswith({level}_owner, 'business_') "
                 f"OR ({level}_owner NOT IN ('{DATA_TEAM}', current_user()) AND {parts[0]} RLIKE '^(landing|dev_|prod_)'))")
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
# At least one: without any view, nothing was checked.
check(f"views of {SEMANTIC} owned by the data team", max(len(owners), 1), owners.count(DATA_TEAM))

# The views read gold, so gold keeps the rules of decision 0017: a table about customers has the filter by state, and a
# column with a customer code has the mask. The materializations are the internal copies of the pipeline.
catalog, schema = GOLD.split(".")
access = GOLD.replace("_gold.", "_access.")
protected = [bool(row[0]) for row in query(f"""
    SELECT f.table_name IS NOT NULL AND (c.column_name = 'customer_state' OR m.column_name IS NOT NULL)
    FROM {catalog}.information_schema.columns c
    LEFT JOIN {catalog}.information_schema.row_filters f
      ON f.table_schema = c.table_schema AND f.table_name = c.table_name
      AND f.filter_name = '{access}.can_see_state' AND f.target_columns = 'customer_state'
    LEFT JOIN {catalog}.information_schema.column_masks m
      ON m.table_schema = c.table_schema AND m.table_name = c.table_name AND m.column_name = c.column_name
      AND m.mask_name = '{access}.mask_code'
    WHERE c.table_schema = '{schema}' AND NOT startswith(c.table_name, '__materialization')
      AND c.column_name IN ('customer_state', 'customer_id', 'customer_unique_id')""")]
check(f"customer columns of {GOLD} with their filter and mask", max(len(protected), 1), sum(protected))

print("| Check | Expected | Actual | Match |\n| --- | --- | --- | --- |")
for name, expected, actual, match in results:
    print(f"| {name} | {expected:,} | {actual:,} | {'yes' if match else 'NO'} |")

failed = [r[0] for r in results if not r[3]]
print(f"\n{len(results) - len(failed)} of {len(results)} checks match")
for level, who, name, privilege in sorted(wrong + others):
    print(f"Wrong: {privilege} on the {level} {name}, given to {who if who.startswith('business_') else 'someone else'}")
if failed:
    sys.exit("Different: " + "; ".join(failed))
