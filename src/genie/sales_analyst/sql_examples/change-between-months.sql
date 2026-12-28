-- question: Which customer states lost the most revenue from June to July 2018?
-- guidance: Use to compare two periods by group. A group without sales in one of the two counts as zero, so it stays in the answer. When the groups are not customer states, also return states_covered for the two periods together.
WITH by_month AS (
  SELECT
    sales.customer_state,
    sales.order_month,
    MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
  WHERE sales.order_month IN (DATE'2018-06-01', DATE'2018-07-01')
  GROUP BY ALL
),
compared AS (
  SELECT
    by_month.customer_state,
    coalesce(sum(by_month.product_revenue) FILTER (WHERE by_month.order_month = DATE'2018-06-01'), 0) AS revenue_june,
    coalesce(sum(by_month.product_revenue) FILTER (WHERE by_month.order_month = DATE'2018-07-01'), 0) AS revenue_july
  FROM by_month
  GROUP BY by_month.customer_state
)
SELECT
  compared.customer_state,
  compared.revenue_june,
  compared.revenue_july,
  compared.revenue_july - compared.revenue_june AS revenue_change
FROM compared
WHERE compared.revenue_july < compared.revenue_june
ORDER BY revenue_change
LIMIT 5
