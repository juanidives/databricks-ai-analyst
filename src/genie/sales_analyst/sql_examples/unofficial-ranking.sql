-- question: Which categories have the most expensive items on average?
-- guidance: Use to rank sellers, categories or states by a metric that is not one of the official KPIs. When one MEASURE() alone gives the metric, it is official: use the ranking of a KPI, without official_kpi. An amount per item is the total amount divided by the items sold, and the items sold are the orders multiplied by the items per order. It is a ranking like any other, with the orders, the product revenue, the share of the total product revenue, also when the metric is about freight, few_orders and the ties, plus official_kpi and how_it_was_calculated.
WITH total AS (
  SELECT
    MEASURE(sales.product_revenue) AS product_revenue,
    MEASURE(sales.states_covered) AS states_covered
  FROM ${semantic_schema}.sales
),
by_category AS (
  SELECT
    sales.category,
    CAST(ROUND(MEASURE(sales.orders) * MEASURE(sales.items_per_order)) AS BIGINT) AS items_sold,
    try_divide(MEASURE(sales.product_revenue), MEASURE(sales.orders) * MEASURE(sales.items_per_order)) AS average_item_price,
    MEASURE(sales.orders) AS orders,
    MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
  WHERE sales.category <> 'no items'
  GROUP BY ALL
)
SELECT
  by_category.category,
  by_category.average_item_price,
  by_category.items_sold,
  -- How much each group weighs: always these three columns, whatever the metric is.
  by_category.orders,
  by_category.product_revenue,
  try_divide(by_category.product_revenue, total.product_revenue) AS share_of_revenue,
  by_category.orders < 5 AS few_orders,
  COUNT(*) OVER (PARTITION BY by_category.average_item_price) AS groups_in_tie,
  COUNT(*) OVER () AS groups_compared,
  total.states_covered,
  'No' AS official_kpi,
  'Product revenue divided by the items sold, which are the orders multiplied by the items per order' AS how_it_was_calculated
FROM by_category
CROSS JOIN total
WHERE by_category.average_item_price IS NOT NULL
ORDER BY by_category.average_item_price DESC, by_category.product_revenue DESC
LIMIT 10
