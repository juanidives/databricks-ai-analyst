"""Compare silver and gold with the original CSV files. Run by the quality_checks job; any difference fails it.

Gold is compared row by row. The expected rows are built in plain Python from the files, without the pipeline's SQL.
Arguments: landing folder, silver schema, gold schema.
"""
import csv
import sys
from collections import Counter, defaultdict
from datetime import date, datetime
from decimal import Decimal

from pyspark.sql import SparkSession

LANDING, SILVER, GOLD = sys.argv[1:4]
spark = SparkSession.builder.getOrCreate()
results = []


def read(name):
    with open(f"{LANDING}/{name}.csv", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def query(sql):
    return [tuple(row) for row in spark.sql(sql.format(silver=SILVER, gold=GOLD)).collect()]


def check(name, expected, actual):
    results.append((name, expected, actual, expected == actual))


orders = read("olist_orders_dataset")
items = read("olist_order_items_dataset")
payments = read("olist_order_payments_dataset")
reviews = read("olist_order_reviews_dataset")
customers = read("olist_customers_dataset")
sellers = read("olist_sellers_dataset")
products = read("olist_products_dataset")
categories = read("product_category_name_translation")

state = {r["customer_id"]: r["customer_state"] for r in customers}
order_state = {r["order_id"]: state[r["customer_id"]] for r in orders}

# People with at least one sale: the state of the latest one, and the different days with a purchase.
person = {r["customer_id"]: r["customer_unique_id"] for r in customers}
purchases = defaultdict(list)
for r in orders:
    if r["order_status"] not in ("canceled", "unavailable"):
        purchases[person[r["customer_id"]]].append((r["order_purchase_timestamp"], r["order_id"]))
people = [(who, order_state[max(bought)[1]], len({day[:10] for day, _ in bought})) for who, bought in purchases.items()]

# Rows, and one row per key. The only expected difference: silver adds two English category names.
tables = [
    ("{silver}.orders", len(orders), "order_id"),
    ("{silver}.order_items", len(items), "order_id, order_item_id"),
    ("{silver}.order_payments", len(payments), "order_id, payment_sequential"),
    ("{silver}.order_reviews", len(reviews), "review_id, order_id"),
    ("{silver}.customers", len(customers), "customer_id"),
    ("{silver}.sellers", len(sellers), "seller_id"),
    ("{silver}.products", len(products), "product_id"),
    ("{silver}.product_category_name_translation", len(categories) + 2, "product_category_name"),
    ("{gold}.fct_orders", len(orders), "order_id"),
    ("{gold}.fct_order_items", len(items), "order_id, order_item_id"),
    ("{gold}.dim_customer", len(customers), "customer_id"),
    ("{gold}.dim_person", len(people), "customer_unique_id"),
    ("{gold}.dim_seller", len(sellers), "seller_id"),
    ("{gold}.dim_product", len(products), "product_id"),
]
counts = {name: (count, keys) for name, count, keys in query(" UNION ALL ".join(
    f"SELECT '{table}', count(*), count(DISTINCT {key}) FROM {table}" for table, _, key in tables))}
for table, rows, _ in tables:
    count, keys = counts[table.format(silver=SILVER, gold=GOLD)]
    layer, name = table[1:].split("}.")
    check(f"rows: {layer} {name}", rows, count)
    check(f"distinct keys: {layer} {name}", rows, keys)

# Every link finds its row, so no join loses revenue.
for name, broken in query(" UNION ALL ".join(
    f"SELECT '{table} to {target}', count(*) FROM {{gold}}.{table} LEFT ANTI JOIN {{gold}}.{target} USING ({key})"
    for table, key, target in [
        ("fct_orders", "customer_id", "dim_customer"),
        ("fct_order_items", "order_id", "fct_orders"),
        ("fct_order_items", "product_id", "dim_product"),
        ("fct_order_items", "seller_id", "dim_seller"),
    ])):
    check(f"broken links: {name}", 0, broken)

# Money, to the cent.
price, freight = query("SELECT sum(price), sum(freight_value) FROM {gold}.fct_order_items")[0]
check("total price (BRL)", sum(Decimal(r["price"]) for r in items), price)
check("total freight (BRL)", sum(Decimal(r["freight_value"]) for r in items), freight)
check("total paid (BRL)", sum(Decimal(r["payment_value"]) for r in payments),
      query("SELECT sum(payment_value) FROM {silver}.order_payments")[0][0])

# Payment type of each order: the highest amount wins, then alphabetical order.
paid = defaultdict(lambda: defaultdict(Decimal))
for r in payments:
    paid[r["order_id"]][r["payment_type"]] += Decimal(r["payment_value"])
payment_type = {order: min(types, key=lambda t: (-types[t], t)) for order, types in paid.items()}

# Review score of each order: the latest answer.
score = {r["order_id"]: int(r["review_score"]) for r in sorted(reviews, key=lambda r: r["review_answer_timestamp"])}

english = {r["product_category_name"]: r["product_category_name_english"] for r in categories}
english["pc_gamer"] = "gaming_computers"
english["portateis_cozinha_e_preparadores_de_alimentos"] = "portable_kitchen_and_food_preparation"


def order_row(r):
    bought, delivered = r["order_purchase_timestamp"], r["order_delivered_customer_date"]
    promised = r["order_estimated_delivery_date"][:10]
    seconds = days_late = None
    if delivered:
        seconds = int((datetime.fromisoformat(delivered) - datetime.fromisoformat(bought)).total_seconds())
        days_late = (date.fromisoformat(delivered[:10]) - date.fromisoformat(promised)).days
    return (r["order_id"], r["customer_id"], state[r["customer_id"]], r["order_status"], bought, bought[:10],
            delivered or None, promised, seconds, days_late, payment_type.get(r["order_id"], "unknown"), score.get(r["order_id"]))


# Every column of every gold row.
for table, columns, expected in [
    ("fct_orders",
     "order_id, customer_id, customer_state, order_status, CAST(purchased_at AS STRING), CAST(purchase_date AS STRING), "
     "CAST(delivered_at AS STRING), CAST(promised_date AS STRING), CAST(round(delivery_days * 86400) AS BIGINT), "
     "days_late, main_payment_type, review_score",
     map(order_row, orders)),
    ("fct_order_items", "order_id, order_item_id, product_id, seller_id, customer_state, price, freight_value",
     ((r["order_id"], int(r["order_item_id"]), r["product_id"], r["seller_id"], order_state[r["order_id"]],
       Decimal(r["price"]), Decimal(r["freight_value"])) for r in items)),
    ("dim_customer", "customer_id, customer_unique_id, customer_state",
     ((r["customer_id"], r["customer_unique_id"], r["customer_state"]) for r in customers)),
    ("dim_person", "customer_unique_id, customer_state, purchase_days", people),
    ("dim_seller", "seller_id, seller_state", ((r["seller_id"], r["seller_state"]) for r in sellers)),
    ("dim_product", "product_id, category",
     ((r["product_id"], english.get(r["product_category_name"], "unknown")) for r in products)),
]:
    expected = Counter(expected)
    identical = expected & Counter(query(f"SELECT {columns} FROM {{gold}}.{table}"))
    check(f"identical rows: gold {table}", expected.total(), identical.total())

print("| Check | CSV files | Tables | Match |\n| --- | --- | --- | --- |")
for name, expected, actual, match in results:
    print(f"| {name} | {expected:,} | {actual:,} | {'yes' if match else 'NO'} |")

failed = [r[0] for r in results if not r[3]]
print(f"\n{len(results) - len(failed)} of {len(results)} checks match")
if failed:
    sys.exit("Different: " + "; ".join(failed))
