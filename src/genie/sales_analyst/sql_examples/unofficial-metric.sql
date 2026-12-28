-- question: How much freight does an order pay on average?
-- guidance: Use for a metric that is not one of the official KPIs and is calculated from them. Always return official_kpi and how_it_was_calculated, so the reader knows that the number is not official.
SELECT
  MEASURE(sales.freight_revenue) AS freight_revenue,
  MEASURE(sales.orders) AS orders,
  try_divide(MEASURE(sales.freight_revenue), MEASURE(sales.orders)) AS freight_per_order,
  MEASURE(sales.states_covered) AS states_covered,
  'No' AS official_kpi,
  'Freight revenue divided by orders' AS how_it_was_calculated
FROM ${semantic_schema}.sales
