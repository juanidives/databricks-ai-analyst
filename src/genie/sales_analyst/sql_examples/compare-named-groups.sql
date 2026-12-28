-- question: Compare the review score of Bahia and Paraná in 2018.
-- guidance: Use whenever the question names two or more sellers, categories or states, also when it asks how they did and never says compare. Always add the orders, the product revenue, the share of the total revenue and few_orders, which marks the groups with fewer than 5 orders. The total keeps the period and the other filters, but not the names being compared. When the groups are sellers or categories, also return states_covered from the total.
WITH total AS (
  SELECT MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
  WHERE sales.order_month BETWEEN DATE'2018-01-01' AND DATE'2018-08-01'
),
by_state AS (
  SELECT
    sales.customer_state,
    MEASURE(sales.average_review_score) AS average_review_score,
    MEASURE(sales.orders) AS orders,
    MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
  WHERE sales.order_month BETWEEN DATE'2018-01-01' AND DATE'2018-08-01'
    AND sales.customer_state IN ('BA', 'PR')
  GROUP BY ALL
)
SELECT
  by_state.customer_state,
  by_state.average_review_score,
  by_state.orders,
  by_state.product_revenue,
  try_divide(by_state.product_revenue, total.product_revenue) AS share_of_revenue,
  by_state.orders < 5 AS few_orders
FROM by_state
CROSS JOIN total
ORDER BY by_state.average_review_score DESC
