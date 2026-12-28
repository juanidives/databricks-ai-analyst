-- question: What can we do to sell more in São Paulo?
-- guidance: Use when the reader asks what to do about a seller, category or state they name. The data has no actions, but it shows where to look: put its KPIs next to the ones of all the data, and name the KPI where it is furthest behind as the one to look at next.
SELECT
  sales.customer_state,
  MEASURE(sales.orders) AS orders,
  MEASURE(sales.product_revenue) AS product_revenue,
  MEASURE(sales.average_order_value) AS average_order_value,
  MEASURE(sales.delivery_time) AS delivery_time,
  MEASURE(sales.on_time_delivery_rate) AS on_time_delivery_rate,
  MEASURE(sales.average_review_score) AS average_review_score,
  MEASURE(sales.states_covered) AS states_covered
FROM ${semantic_schema}.sales
WHERE sales.customer_state = 'SP'
GROUP BY ALL
UNION ALL
SELECT
  'all the data' AS customer_state,
  MEASURE(sales.orders) AS orders,
  MEASURE(sales.product_revenue) AS product_revenue,
  MEASURE(sales.average_order_value) AS average_order_value,
  MEASURE(sales.delivery_time) AS delivery_time,
  MEASURE(sales.on_time_delivery_rate) AS on_time_delivery_rate,
  MEASURE(sales.average_review_score) AS average_review_score,
  MEASURE(sales.states_covered) AS states_covered
FROM ${semantic_schema}.sales
