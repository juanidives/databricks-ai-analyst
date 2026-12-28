-- question: Which sellers with at least 100 orders have the lowest review score?
-- guidance: Use only when the reader gives a minimum size, such as at least 100 orders. Without a number of groups in the question, list ten. Filter a measure with HAVING, never with WHERE.
WITH total AS (
  SELECT
    MEASURE(sales.product_revenue) AS product_revenue,
    MEASURE(sales.states_covered) AS states_covered
  FROM ${semantic_schema}.sales
),
by_seller AS (
  SELECT
    sales.seller,
    MEASURE(sales.average_review_score) AS average_review_score,
    MEASURE(sales.orders) AS orders,
    MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
  WHERE sales.seller <> 'no items'
  GROUP BY ALL
  HAVING MEASURE(sales.orders) >= 100
)
SELECT
  by_seller.seller,
  by_seller.average_review_score,
  by_seller.orders,
  by_seller.product_revenue,
  try_divide(by_seller.product_revenue, total.product_revenue) AS share_of_revenue,
  by_seller.orders < 5 AS few_orders,
  COUNT(*) OVER (PARTITION BY by_seller.average_review_score) AS groups_in_tie,
  COUNT(*) OVER () AS groups_compared,
  total.states_covered
FROM by_seller
CROSS JOIN total
WHERE by_seller.average_review_score IS NOT NULL
ORDER BY by_seller.average_review_score, by_seller.product_revenue DESC
LIMIT 10
