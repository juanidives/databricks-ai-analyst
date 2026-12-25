-- question: Compare revenue, cancellation rate and repeat customers by customer state.
-- guidance: Use when the KPIs live in different metric views. Aggregate each view on its own, then join the results by the same group.
WITH sales_by_state AS (
  SELECT sales.customer_state, MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
  GROUP BY ALL
),
cancellations_by_state AS (
  SELECT cancellations.customer_state, MEASURE(cancellations.cancellation_rate) AS cancellation_rate
  FROM ${semantic_schema}.cancellations
  GROUP BY ALL
),
customers_by_state AS (
  SELECT customers.customer_state, MEASURE(customers.repeat_customer_rate) AS repeat_customer_rate
  FROM ${semantic_schema}.customers
  GROUP BY ALL
)
SELECT
  cancellations_by_state.customer_state,
  sales_by_state.product_revenue,
  cancellations_by_state.cancellation_rate,
  customers_by_state.repeat_customer_rate
FROM cancellations_by_state
LEFT JOIN sales_by_state ON sales_by_state.customer_state = cancellations_by_state.customer_state
LEFT JOIN customers_by_state ON customers_by_state.customer_state = cancellations_by_state.customer_state
ORDER BY sales_by_state.product_revenue DESC
