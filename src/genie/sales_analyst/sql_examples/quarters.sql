-- question: What was the delivery time in each quarter of 2017?
-- guidance: Use for quarters and years. Group the months and let the measure calculate again. Never average monthly values.
SELECT
  date_trunc('QUARTER', sales.order_month) AS order_quarter,
  MEASURE(sales.delivery_time) AS delivery_time,
  MEASURE(sales.states_covered) AS states_covered
FROM ${semantic_schema}.sales
WHERE sales.order_month BETWEEN DATE'2017-01-01' AND DATE'2017-12-01'
GROUP BY ALL
ORDER BY order_quarter
