-- question: Which orders to Minas Gerais in May 2018 arrived late?
-- guidance: Use to list single orders. Group by the order number and filter the measures with HAVING. For one order, the on-time delivery is 1 or 0, and it is empty when the order was not delivered.
SELECT
  sales.order_id,
  MEASURE(sales.delivery_time) AS delivery_days,
  MEASURE(sales.product_revenue) AS product_revenue,
  MEASURE(sales.states_covered) AS states_covered
FROM ${semantic_schema}.sales
WHERE sales.customer_state = 'MG'
  AND sales.order_month = DATE'2018-05-01'
GROUP BY ALL
HAVING MEASURE(sales.on_time_delivery_rate) = 0
ORDER BY product_revenue DESC
