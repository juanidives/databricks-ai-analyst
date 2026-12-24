"""Read gold and the metric views as a manager, as the Board and as a person without access, and check what each one gets (decision 0017).

Run by the access_checks job, in dev only: it changes the access of the person who runs it and puts it back at the end.
If it is killed halfway, run the access_rules job again to get the technical role back.
The output holds counts only, never an e-mail or a customer code.
Arguments: catalog, then the bronze, silver, gold, semantic and access schemas.
"""
import sys
from concurrent.futures import ThreadPoolExecutor

from pyspark.sql import SparkSession

CATALOG, BRONZE, SILVER, GOLD, SEMANTIC, ACCESS = sys.argv[1:7]
if not ACCESS.startswith("dev_"):
    sys.exit("This test changes who sees what, so it only runs in dev")

spark = SparkSession.builder.getOrCreate()
spark.sql(f"USE CATALOG {CATALOG}")
FILTERED = ["fct_orders", "fct_order_items", "dim_customer", "dim_person"]
MASKED = [("fct_orders", "customer_id"), ("dim_customer", "customer_id"),
          ("dim_customer", "customer_unique_id"), ("dim_person", "customer_unique_id")]
KPIS = {
    "sales": ["product_revenue", "freight_revenue", "orders", "average_order_value", "items_per_order",
              "delivery_time", "on_time_delivery_rate", "average_review_score"],
    "cancellations": ["cancellation_rate"],
    "customers": ["repeat_customer_rate"],
}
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


def see():
    """Everything the current role gets. The questions do not depend on each other, so they run at the same time."""
    questions = {("rows", table): f"SELECT customer_state, count(*) FROM {GOLD}.{table} GROUP BY customer_state" for table in FILTERED}
    questions |= {("codes", table, column): f"SELECT count(*) FROM {GOLD}.{table} LEFT SEMI JOIN {SILVER}.customers USING ({column})"
                  for table, column in MASKED}
    questions["people"] = f"SELECT count(DISTINCT customer_unique_id) FROM {GOLD}.dim_customer"
    questions["people of RJ"] = f"SELECT count(DISTINCT customer_unique_id) FROM {GOLD}.dim_customer WHERE customer_state = 'RJ'"
    questions["broken links"] = f"SELECT count(*) FROM {GOLD}.fct_orders LEFT ANTI JOIN {GOLD}.dim_customer USING (customer_id)"
    questions["repeat"] = f"SELECT count_if(purchase_days >= 2), count(*) FROM {GOLD}.dim_person WHERE customer_state = 'RJ'"
    for view, names in KPIS.items():
        measures = f"SELECT {', '.join(f'MEASURE({name})' for name in names)} FROM {SEMANTIC}.{view}"
        questions["kpis", view] = measures
        questions["kpis of RJ", view] = f"{measures} WHERE customer_state = 'RJ'"
        questions["states", view] = f"SELECT count(*) FROM (SELECT customer_state FROM {SEMANTIC}.{view} GROUP BY customer_state)"
    with ThreadPoolExecutor(8) as pool:
        answers = dict(zip(questions, pool.map(query, questions.values())))

    def kpis(question):
        # Averages to 4 decimals.
        return {name: round(v, 4) if isinstance(v, float) else v
                for view, names in KPIS.items() for name, v in zip(names, answers[question, view][0])}

    return {
        "rows": {table: dict(answers["rows", table]) for table in FILTERED},
        "codes": sum(answers["codes", table, column][0][0] for table, column in MASKED),
        "people": answers["people"][0][0],
        "people of RJ": answers["people of RJ"][0][0],
        "broken links": answers["broken links"][0][0],
        "repeat": answers["repeat"][0],
        "kpis": kpis("kpis"),
        "kpis of RJ": kpis("kpis of RJ"),
        "states": {view: answers["states", view][0][0] for view in KPIS},
    }


before = my_access()
if ("technical", "") not in before:
    sys.exit("Run the access_rules job first: this test starts from the technical role")

try:
    everything = see()
    check("technical: original codes seen", sum(sum(everything["rows"][table].values()) for table, _ in MASKED), everything["codes"])

    set_access([("board", None)])
    board = see()
    for table in FILTERED:
        check(f"board: rows of {table}", sum(everything["rows"][table].values()), sum(board["rows"][table].values()))
    check("board: original codes seen", 0, board["codes"])
    check("board: different people counted through the mask", everything["people"], board["people"])
    check("board: orders that lose their customer through the mask", 0, board["broken links"])
    for kpi, expected in everything["kpis"].items():
        check(f"board: {kpi}", expected, board["kpis"][kpi])

    for states in (["RJ"], ["RJ", "SP"]):
        who = f"manager of {' and '.join(states)}"
        set_access([("manager", state) for state in states])
        seen = see()
        for table in FILTERED:
            check(f"{who}: rows of {table}", sum(everything["rows"][table][state] for state in states),
                  sum(seen["rows"][table].get(state, 0) for state in states))
            check(f"{who}: rows of other states in {table}", 0,
                  sum(rows for state, rows in seen["rows"][table].items() if state not in states))
        check(f"{who}: original codes seen", 0, seen["codes"])
        check(f"{who}: orders that lose their customer through the mask", 0, seen["broken links"])
        check(f"{who}: different people of RJ counted through the mask", everything["people of RJ"], seen["people of RJ"])
        for name, expected, actual in zip(("repeat customers", "customers"), board["repeat"], seen["repeat"]):
            check(f"{who}: {name} of RJ, against the Board", expected, actual)
        for view in KPIS:
            check(f"{who}: states seen in {view}", len(states), seen["states"][view])
        # The manager of one state gets it without asking for it: "my revenue" is the revenue of RJ.
        question = "kpis" if states == ["RJ"] else "kpis of RJ"
        for kpi, expected in board["kpis of RJ"].items():
            check(f"{who}: {kpi} of RJ, against the Board", expected, seen[question][kpi])

    set_access([])
    stranger = see()
    for table in FILTERED:
        check(f"not in the list: rows of {table}", 0, sum(stranger["rows"][table].values()))
    for view in KPIS:
        check(f"not in the list: states seen in {view}", 0, stranger["states"][view])
    check("not in the list: KPIs with a value, apart from zero orders", 0, sum(bool(v) for v in stranger["kpis"].values()))

    mistakes = [("Manager", "RJ"), ("manager", None), ("board", "RJ")]
    check("typing mistakes refused by the list", len(mistakes), sum(refused(*mistake) for mistake in mistakes))
finally:
    set_access([(role, state or None) for role, state in before])

check("access put back as it was", 1, int(my_access() == before))
check("postal code, city or review text of a customer in silver and gold", 0, value(
    f"SELECT count(*) FROM information_schema.columns WHERE table_schema IN ('{SILVER}', '{GOLD}') "
    "AND (column_name IN ('customer_zip_code_prefix', 'customer_city') OR column_name LIKE 'review_comment%')"))

# Dev is for the data team alone, gold and metric views included. The owner needs no permission, so any line is someone else.
me = value("SELECT current_user()")
objects = [f"CATALOG {CATALOG}", "VOLUME landing.olist"]
for schema in ("landing", BRONZE, SILVER, GOLD, SEMANTIC, ACCESS):
    objects.append(f"SCHEMA {schema}")
    objects += [f"TABLE {schema}.{table}" for (table,) in
                query(f"SELECT table_name FROM information_schema.tables WHERE table_schema = '{schema}'")]
# With permission to run mask_code, anyone who knows an original code could find that person in gold.
objects += [f"FUNCTION {ACCESS}.{name}" for name in ("can_see_state", "mask_code")]
with ThreadPoolExecutor(8) as pool:
    grants = list(pool.map(lambda name: query(f"SHOW GRANTS ON {name}"), objects))
check("permissions in dev given to anyone else", 0, sum(
    row[0] != me and row[1] != "USE CATALOG" for rows in grants for row in rows))

print("| Check | Expected | Actual | Match |\n| --- | --- | --- | --- |")
for name, expected, actual, match in results:
    print(f"| {name} | {expected:,} | {actual:,} | {'yes' if match else 'NO'} |")

failed = [r[0] for r in results if not r[3]]
print(f"\n{len(results) - len(failed)} of {len(results)} checks match")
if failed:
    sys.exit("Different: " + "; ".join(failed))
