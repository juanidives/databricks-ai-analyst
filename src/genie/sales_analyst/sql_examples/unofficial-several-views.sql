-- question: How many orders did each state place, counting the canceled and unavailable ones?
-- guidance: Use for a metric that is not one of the official KPIs and needs KPIs of different metric views. Aggregate each view on its own, join the results, and return official_kpi and how_it_was_calculated.
WITH sales_by_state AS (
  SELECT sales.customer_state, MEASURE(sales.orders) AS orders
  FROM ${semantic_schema}.sales
  GROUP BY ALL
),
cancellations_by_state AS (
  SELECT cancellations.customer_state, MEASURE(cancellations.cancellation_rate) AS cancellation_rate
  FROM ${semantic_schema}.cancellations
  GROUP BY ALL
)
SELECT
  sales_by_state.customer_state,
  sales_by_state.orders,
  cancellations_by_state.cancellation_rate,
  ROUND(try_divide(sales_by_state.orders, 1 - cancellations_by_state.cancellation_rate)) AS all_orders,
  'No' AS official_kpi,
  'Orders divided by the share of orders that were not canceled or unavailable' AS how_it_was_calculated
FROM sales_by_state
JOIN cancellations_by_state ON cancellations_by_state.customer_state = sales_by_state.customer_state
ORDER BY all_orders DESC
