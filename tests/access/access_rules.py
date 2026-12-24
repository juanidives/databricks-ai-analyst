"""Read gold as a manager, as the Board and as a person without access, and check what each one gets (decision 0017).

Run by the access_checks job, in dev only: it changes the access of the person who runs it and puts it back at the end.
If it is killed halfway, run the access_rules job again to get the technical role back.
The output holds counts only, never an e-mail or a customer code.
Arguments: catalog, then the bronze, silver, gold and access schemas.
"""
import sys

from pyspark.sql import SparkSession

CATALOG, BRONZE, SILVER, GOLD, ACCESS = sys.argv[1:6]
if not ACCESS.startswith("dev_"):
    sys.exit("This test changes who sees what, so it only runs in dev")

spark = SparkSession.builder.getOrCreate()
spark.sql(f"USE CATALOG {CATALOG}")
FILTERED = ["fct_orders", "fct_order_items", "dim_customer", "dim_person"]
MASKED = [("fct_orders", "customer_id"), ("dim_customer", "customer_id"),
          ("dim_customer", "customer_unique_id"), ("dim_person", "customer_unique_id")]
results = []


def query(sql):
    return [tuple(row) for row in spark.sql(sql).collect()]


def value(sql):
    return query(sql)[0][0]


def check(name, expected, actual):
    results.append((name, expected, actual, expected == actual))


def set_access(rows):
    spark.sql(f"DELETE FROM {ACCESS}.user_access WHERE user_email = current_user()")
    for role, state in rows:
        spark.sql(f"INSERT INTO {ACCESS}.user_access VALUES (current_user(), :role, :state)",
                  {"role": role, "state": state})


def my_access():
    return sorted(query(f"SELECT role, coalesce(customer_state, '') FROM {ACCESS}.user_access "
                        "WHERE user_email = current_user()"))


def refused(role, state):
    try:
        set_access([(role, state)])
    except Exception as error:
        return "valid_role" in str(error)
    return False


def rows_by_state():
    return {table: dict(query(f"SELECT customer_state, count(*) FROM {GOLD}.{table} GROUP BY customer_state"))
            for table in FILTERED}


def repeat_customers(state):
    return query(f"SELECT count_if(purchase_days >= 2), count(*) FROM {GOLD}.dim_person "
                 f"WHERE customer_state = '{state}'")[0]


def original_codes_seen():
    return sum(value(f"SELECT count(*) FROM {GOLD}.{table} LEFT SEMI JOIN {SILVER}.customers USING ({column})")
               for table, column in MASKED)


def people_seen():
    return value(f"SELECT count(DISTINCT customer_unique_id) FROM {GOLD}.dim_customer")


def broken_links():
    return value(f"SELECT count(*) FROM {GOLD}.fct_orders LEFT ANTI JOIN {GOLD}.dim_customer USING (customer_id)")


before = my_access()
if ("technical", "") not in before:
    sys.exit("Run the access_rules job first: this test starts from the technical role")

try:
    everything = rows_by_state()
    people = people_seen()
    people_in = dict(query(f"SELECT customer_state, count(DISTINCT customer_unique_id) FROM {GOLD}.dim_customer "
                           "GROUP BY customer_state"))
    check("technical: original codes seen", sum(sum(everything[table].values()) for table, _ in MASKED),
          original_codes_seen())

    set_access([("board", None)])
    seen = rows_by_state()
    for table in FILTERED:
        check(f"board: rows of {table}", sum(everything[table].values()), sum(seen[table].values()))
    check("board: original codes seen", 0, original_codes_seen())
    check("board: different people counted through the mask", people, people_seen())
    check("board: orders that lose their customer through the mask", 0, broken_links())
    board_repeat = repeat_customers("RJ")

    for states in (["RJ"], ["RJ", "SP"]):
        who = f"manager of {' and '.join(states)}"
        set_access([("manager", state) for state in states])
        seen = rows_by_state()
        for table in FILTERED:
            check(f"{who}: rows of {table}", sum(everything[table][state] for state in states),
                  sum(seen[table].get(state, 0) for state in states))
            check(f"{who}: rows of other states in {table}", 0,
                  sum(rows for state, rows in seen[table].items() if state not in states))
        check(f"{who}: original codes seen", 0, original_codes_seen())
        check(f"{who}: orders that lose their customer through the mask", 0, broken_links())
        if states == ["RJ"]:
            check(f"{who}: different people counted through the mask", people_in["RJ"], people_seen())
        for name, board, manager in zip(("repeat customers", "customers"), board_repeat, repeat_customers("RJ")):
            check(f"{who}: {name} of RJ, against the Board", board, manager)

    set_access([])
    seen = rows_by_state()
    for table in FILTERED:
        check(f"not in the list: rows of {table}", 0, sum(seen[table].values()))

    mistakes = [("Manager", "RJ"), ("manager", None), ("board", "RJ")]
    check("typing mistakes refused by the list", len(mistakes), sum(refused(*mistake) for mistake in mistakes))
finally:
    set_access([(role, state or None) for role, state in before])

check("access put back as it was", 1, int(my_access() == before))
check("postal code, city or review text of a customer in silver and gold", 0, value(
    f"SELECT count(*) FROM information_schema.columns WHERE table_schema IN ('{SILVER}', '{GOLD}') "
    "AND (column_name IN ('customer_zip_code_prefix', 'customer_city') OR column_name LIKE 'review_comment%')"))
# The owner needs no permission, so any line here is someone else.
me = value("SELECT current_user()")


def given_to_others(objects, allowed):
    return sum(row[0] != me and row[1] not in allowed for name in objects for row in query(f"SHOW GRANTS ON {name}"))


def schema_and_tables(schema):
    return [f"SCHEMA {schema}", *(f"TABLE {schema}.{table}" for (table,) in query(
        f"SELECT table_name FROM information_schema.tables WHERE table_schema = '{schema}'"))]


closed = [f"CATALOG {CATALOG}", "VOLUME landing.olist"]
for schema in ("landing", BRONZE, SILVER):
    closed += schema_and_tables(schema)
check("permissions on landing, bronze and silver, given to others", 0, given_to_others(closed, ["USE CATALOG"]))
check("permissions on gold beyond reading, given to others", 0,
      given_to_others(schema_and_tables(GOLD), ["USE CATALOG", "USE SCHEMA", "SELECT"]))
# With permission to run mask_code, anyone who knows an original code could find that person in gold.
functions = [f"FUNCTION {ACCESS}.{name}" for name in ("can_see_state", "mask_code")]
check("permissions on the access list, the key and the functions, given to others", 0,
      given_to_others([*schema_and_tables(ACCESS), *functions], ["USE CATALOG"]))

print("| Check | Expected | Actual | Match |\n| --- | --- | --- | --- |")
for name, expected, actual, match in results:
    print(f"| {name} | {expected:,} | {actual:,} | {'yes' if match else 'NO'} |")

failed = [r[0] for r in results if not r[3]]
print(f"\n{len(results) - len(failed)} of {len(results)} checks match")
if failed:
    sys.exit("Different: " + "; ".join(failed))
