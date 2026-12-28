-- question: What was the average price of an item sold in each month of 2018?
-- guidance: Use for a metric that is not one of the official KPIs, split by month, state, category or another group. The split does not make it official: official_kpi and how_it_was_calculated go in every row.
SELECT
  sales.order_month,
  MEASURE(sales.product_revenue) AS product_revenue,
  CAST(ROUND(MEASURE(sales.orders) * MEASURE(sales.items_per_order)) AS BIGINT) AS items_sold,
  try_divide(MEASURE(sales.product_revenue), MEASURE(sales.orders) * MEASURE(sales.items_per_order)) AS average_item_price,
  MEASURE(sales.states_covered) AS states_covered,
  'No' AS official_kpi,
  'Product revenue divided by the items sold, which are the orders multiplied by the items per order' AS how_it_was_calculated
FROM ${semantic_schema}.sales
WHERE sales.order_month BETWEEN DATE'2018-01-01' AND DATE'2018-08-01'
GROUP BY ALL
ORDER BY sales.order_month
