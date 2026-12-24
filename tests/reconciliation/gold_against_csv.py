"""Compare silver and gold with the original CSV files. Run by the quality_checks job; any difference fails it.

The expected side is computed in plain Python from the files, without Spark and without the pipeline's SQL.
Arguments: landing folder, silver schema, gold schema.
"""
import csv
import sys
from collections import Counter, defaultdict
from datetime import datetime
from decimal import Decimal

from pyspark.sql import SparkSession

LANDING, SILVER, GOLD = sys.argv[1:4]
spark = SparkSession.builder.getOrCreate()
results = []


def read(name):
    with open(f"{LANDING}/{name}.csv", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def query(sql):
    return spark.sql(sql.format(silver=SILVER, gold=GOLD)).collect()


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

# Price by category: the join to the products and to the English names.
english = {r["product_category_name"]: r["product_category_name_english"] for r in categories}
english["pc_gamer"] = "gaming_computers"
english["portateis_cozinha_e_preparadores_de_alimentos"] = "portable_kitchen_and_food_preparation"
category = {r["product_id"]: english.get(r["product_category_name"], "unknown") for r in products}
expected = defaultdict(Decimal)
for r in items:
    expected[category[r["product_id"]]] += Decimal(r["price"])
actual = {r[0]: r[1] for r in query(
    "SELECT category, sum(price) FROM {gold}.fct_order_items JOIN {gold}.dim_product USING (product_id) GROUP BY category")}
check("categories with sold items", len(expected), len(actual))
check("categories with a different total price", 0, sum(expected.get(c) != actual.get(c) for c in {*expected, *actual}))

# Payment type of each order: the highest amount wins, then alphabetical order.
paid = defaultdict(lambda: defaultdict(Decimal))
for r in payments:
    paid[r["order_id"]][r["payment_type"]] += Decimal(r["payment_value"])
main = {o: min(types, key=lambda t: (-types[t], t)) for o, types in paid.items()}
expected = Counter(main.get(r["order_id"], "unknown") for r in orders)
actual = {r[0]: r[1] for r in query("SELECT main_payment_type, count(*) FROM {gold}.fct_orders GROUP BY 1")}
for payment_type in sorted({*expected, *actual}):
    check(f"orders by payment type: {payment_type}", expected.get(payment_type, 0), actual.get(payment_type, 0))

# Review score of each order: the latest answer.
latest = {}
for r in reviews:
    answer = (r["review_answer_timestamp"], int(r["review_score"]))
    latest[r["order_id"]] = max(latest.get(r["order_id"], answer), answer)
expected = Counter(score for _, score in latest.values())
actual = {r[0]: r[1] for r in query(
    "SELECT review_score, count(*) FROM {gold}.fct_orders WHERE review_score IS NOT NULL GROUP BY 1")}
for score in sorted({*expected, *actual}):
    check(f"orders by review score: {score}", expected.get(score, 0), actual.get(score, 0))

# Delivery: seconds from purchase to delivery, and calendar days after the promise.
seconds = late = dated = 0
for r in orders:
    if r["order_delivered_customer_date"]:
        delivered = datetime.fromisoformat(r["order_delivered_customer_date"])
        dated += 1
        seconds += int((delivered - datetime.fromisoformat(r["order_purchase_timestamp"])).total_seconds())
        late += (delivered.date() - datetime.fromisoformat(r["order_estimated_delivery_date"]).date()).days
row = query("SELECT count(delivery_days), sum(CAST(round(delivery_days * 86400) AS BIGINT)), sum(days_late) FROM {gold}.fct_orders")[0]
check("orders with a delivery date", dated, row[0])
check("seconds from purchase to delivery, all orders", seconds, row[1])
check("days after the promise, all orders (negative is early)", late, row[2])

print("| Check | CSV files | Tables | Match |\n| --- | --- | --- | --- |")
for name, expected, actual, match in results:
    print(f"| {name} | {expected:,} | {actual:,} | {'yes' if match else 'NO'} |")

failed = [r[0] for r in results if not r[3]]
print(f"\n{len(results) - len(failed)} of {len(results)} checks match")
if failed:
    sys.exit("Different: " + "; ".join(failed))
