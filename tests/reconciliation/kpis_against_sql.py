"""Compare every KPI of the metric views with a manual query. Run by the quality_checks job; any difference fails it.

The manual queries follow decisions 0007 and 0016 and read silver, never gold and never the metric views.
Counts must match exactly, money to the cent, rates and averages to 4 decimals.
Arguments: silver schema, semantic schema.
"""
import sys
from concurrent.futures import ThreadPoolExecutor
from decimal import Decimal

from pyspark.sql import SparkSession

SILVER, SEMANTIC = sys.argv[1:3]
spark = SparkSession.builder.getOrCreate()

SALES = ["product_revenue", "freight_revenue", "orders", "average_order_value", "items_per_order",
         "delivery_time", "on_time_delivery_rate", "average_review_score"]
BY_ORDER = ["total", "order_month", "customer_state", "payment_type"]
BY_ITEM = ["category", "seller_state", "seller"]
SLICES = [("total", "total"), ("order_month", "2017-11-01"), ("customer_state", "RJ")]

# One row per order: one payment type, one review score, one delivery time.
ORDERS = f"""
paid AS (
  SELECT order_id, payment_type, sum(payment_value) AS amount FROM {SILVER}.order_payments GROUP BY order_id, payment_type
),
payment AS (
  SELECT order_id, min_by(payment_type, struct(-amount, payment_type)) AS payment_type FROM paid GROUP BY order_id
),
review AS (
  SELECT order_id, max_by(review_score, review_answer_timestamp) AS score FROM {SILVER}.order_reviews GROUP BY order_id
),
orders AS (
  SELECT
    o.order_id,
    'total' AS total,
    trunc(o.order_purchase_timestamp, 'MM') AS order_month,
    c.customer_state,
    coalesce(payment.payment_type, 'unknown') AS payment_type,
    o.order_status IN ('canceled', 'unavailable') AS lost,
    CASE WHEN o.order_status = 'delivered' THEN
      (unix_timestamp(o.order_delivered_customer_date) - unix_timestamp(o.order_purchase_timestamp)) / 86400 END AS days,
    CASE WHEN o.order_status = 'delivered' THEN
      if(to_date(o.order_delivered_customer_date) <= o.order_estimated_delivery_date, 1, 0) END AS on_time,
    o.order_delivered_customer_date IS NOT NULL AS has_delivery_date,
    review.score
  FROM {SILVER}.orders AS o
  JOIN {SILVER}.customers AS c ON c.customer_id = o.customer_id
  LEFT JOIN payment ON payment.order_id = o.order_id
  LEFT JOIN review ON review.order_id = o.order_id
)"""


def manual_sales(dimension):
    # An order with items of two categories becomes two rows, one per category, each with its own items.
    by_item = dimension in BY_ITEM
    return f"""
WITH {ORDERS},
items AS (
  SELECT
    i.order_id, i.price, i.freight_value, i.seller_id AS seller, s.seller_state,
    coalesce(t.product_category_name_english, p.product_category_name, 'unknown') AS category
  FROM {SILVER}.order_items AS i
  JOIN {SILVER}.products AS p ON p.product_id = i.product_id
  JOIN {SILVER}.sellers AS s ON s.seller_id = i.seller_id
  LEFT JOIN {SILVER}.product_category_name_translation AS t ON t.product_category_name = p.product_category_name
),
parts AS (
  SELECT order_id, {dimension if by_item else "'all'"} AS part,
    sum(price) AS price, sum(freight_value) AS freight, count(*) AS items
  FROM items GROUP BY ALL
)
SELECT
  CAST({"coalesce(parts.part, 'no items')" if by_item else f"orders.{dimension}"} AS STRING) AS slice,
  sum(CASE WHEN NOT lost THEN price END),
  sum(CASE WHEN NOT lost THEN freight END),
  count_if(NOT lost),
  sum(CASE WHEN NOT lost THEN price END) / nullif(count_if(NOT lost), 0),
  sum(CASE WHEN NOT lost THEN coalesce(items, 0) END) / nullif(count_if(NOT lost), 0),
  median(days),
  avg(CASE WHEN has_delivery_date THEN on_time END),
  avg(score)
FROM orders LEFT JOIN parts ON parts.order_id = orders.order_id
GROUP BY 1"""


def manual_cancellations(dimension):
    return f"WITH {ORDERS} SELECT CAST({dimension} AS STRING), count_if(lost) / count(*) FROM orders GROUP BY 1"


def manual_customers(dimension):
    return f"""
WITH people AS (
  SELECT c.customer_unique_id, 'total' AS total,
    max_by(c.customer_state, struct(o.order_purchase_timestamp, o.order_id)) AS customer_state,
    count(DISTINCT to_date(o.order_purchase_timestamp)) AS days
  FROM {SILVER}.orders AS o JOIN {SILVER}.customers AS c ON c.customer_id = o.customer_id
  WHERE o.order_status NOT IN ('canceled', 'unavailable')
  GROUP BY c.customer_unique_id
)
SELECT {dimension}, count_if(days >= 2) / count(*) FROM people GROUP BY 1"""


def metric_view(view, kpis, dimension):
    slice_ = "'total'" if dimension == "total" else f"CAST({dimension} AS STRING)"
    return f"SELECT {slice_}, {', '.join(f'MEASURE({kpi})' for kpi in kpis)} FROM {SEMANTIC}.{view} GROUP BY 1"


def read(sql):
    return {row[0]: list(row)[1:] for row in spark.sql(sql).collect()}


def same(kpi, official, manual):
    if official is None or manual is None:
        return official is manual
    if kpi in ("orders", "product_revenue", "freight_revenue"):
        return official == manual
    return abs(Decimal(official) - Decimal(manual)) < Decimal("0.00005")


def show(kpi, value, match):
    if value is None:
        return "empty"
    if kpi == "orders":
        return f"{value:,}"
    # Two decimals, as in the metric views. A difference shows four.
    if not match:
        return f"{value:,.4f}"
    return f"{value:.2%}" if kpi.endswith("_rate") else f"{value:,.2f}"


comparisons = [("sales", SALES, dimension, manual_sales) for dimension in BY_ORDER + BY_ITEM]
comparisons += [("cancellations", ["cancellation_rate"], dimension, manual_cancellations) for dimension in BY_ORDER]
comparisons += [("customers", ["repeat_customer_rate"], dimension, manual_customers) for dimension in ("total", "customer_state")]

with ThreadPoolExecutor(4) as pool:
    official = list(pool.map(lambda c: read(metric_view(c[0], c[1], c[2])), comparisons))
    manual = list(pool.map(lambda c: read(c[3](c[2])), comparisons))

chosen, coverage, failed = [], [], []
for (view, kpis, dimension, _), left, right in zip(comparisons, official, manual):
    empty = [None] * len(kpis)
    equal = 0
    # A chosen slice that is missing on both sides counts as different.
    expected = {slice_ for name, slice_ in SLICES if name == dimension}
    for slice_ in sorted(left.keys() | right.keys() | expected):
        for kpi, a, b in zip(kpis, left.get(slice_, empty), right.get(slice_, empty)):
            match = slice_ in left and slice_ in right and same(kpi, a, b)
            equal += match
            if not match:
                failed.append(f"{kpi} for {dimension} {slice_}: {show(kpi, a, match)} against {show(kpi, b, match)}")
            if (dimension, slice_) in SLICES:
                chosen.append((SLICES.index((dimension, slice_)), kpi, slice_, show(kpi, a, match), show(kpi, b, match), match))
    coverage.append((view, dimension, len(right), len(right) * len(kpis), equal))

print("| KPI | Slice | Metric view | Manual query | Match |\n| --- | --- | --- | --- | --- |")
for _, kpi, slice_, a, b, match in sorted(chosen, key=lambda line: line[0]):
    print(f"| {kpi} | {slice_} | {a} | {b} | {'yes' if match else 'NO'} |")

print("\n| Metric view | Dimension | Groups | Values compared | Values that match |\n| --- | --- | --- | --- | --- |")
for view, dimension, groups, values, equal in coverage:
    print(f"| {view} | {dimension} | {groups:,} | {values:,} | {equal:,} |")

print(f"\n{sum(line[4] for line in coverage):,} of {sum(line[3] for line in coverage):,} values match")
if failed:
    sys.exit(f"{len(failed)} different, for example: " + "; ".join(failed[:10]))
