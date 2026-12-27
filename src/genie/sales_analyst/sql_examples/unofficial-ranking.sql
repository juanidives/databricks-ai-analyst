-- question: Which categories have the most expensive items on average?
-- guidance: Use to rank sellers, categories or states by a metric that is not one of the official KPIs. It is a ranking like any other, with the orders, the product revenue, the share of the total revenue and the ties, plus official_kpi and how_it_was_calculated.
WITH total AS (
  SELECT MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
),
by_category AS (
  SELECT
    sales.category,
    try_divide(MEASURE(sales.average_order_value), MEASURE(sales.items_per_order)) AS average_item_price,
    MEASURE(sales.orders) AS orders,
    MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
  WHERE sales.category <> 'no items'
  GROUP BY ALL
)
SELECT
  by_category.category,
  by_category.average_item_price,
  by_category.orders,
  by_category.product_revenue,
  try_divide(by_category.product_revenue, total.product_revenue) AS share_of_revenue,
  COUNT(*) OVER (PARTITION BY by_category.average_item_price) AS groups_in_tie,
  COUNT(*) OVER () AS groups_compared,
  'No' AS official_kpi,
  'Average order value divided by items per order' AS how_it_was_calculated
FROM by_category
CROSS JOIN total
WHERE by_category.average_item_price IS NOT NULL
ORDER BY by_category.average_item_price DESC, by_category.product_revenue DESC
LIMIT 10
