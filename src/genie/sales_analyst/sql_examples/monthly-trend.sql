-- question: How did revenue and orders change month by month in 2018?
-- guidance: Use for a trend over time. The year 2018 ends in August, the last month with continuous orders.
SELECT
  sales.order_month,
  MEASURE(sales.product_revenue) AS product_revenue,
  MEASURE(sales.orders) AS orders,
  MEASURE(sales.states_covered) AS states_covered
FROM ${semantic_schema}.sales
WHERE sales.order_month BETWEEN DATE'2018-01-01' AND DATE'2018-08-01'
GROUP BY ALL
ORDER BY sales.order_month
