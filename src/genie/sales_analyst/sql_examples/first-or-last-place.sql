-- question: Which seller has the best review score?
-- guidance: Use only when the reader asks for one, in the singular: which seller, which category, which state has the best, worst, highest or lowest KPI. For several, in the plural, rank them in a list of ten instead. Even for one, several can tie: keep all of them with QUALIFY, MAX for the highest and MIN for the lowest. Never use LIMIT 1 or RANK. groups_in_tie of groups_compared is how many tie out of how many: the ones that are not in the result have another value.
WITH total AS (
  SELECT MEASURE(sales.product_revenue) AS product_revenue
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
)
SELECT
  by_seller.seller,
  by_seller.average_review_score,
  by_seller.orders,
  by_seller.product_revenue,
  try_divide(by_seller.product_revenue, total.product_revenue) AS share_of_revenue,
  COUNT(*) OVER (PARTITION BY by_seller.average_review_score) AS groups_in_tie,
  COUNT(*) OVER () AS groups_compared
FROM by_seller
CROSS JOIN total
WHERE by_seller.average_review_score IS NOT NULL
QUALIFY by_seller.average_review_score = MAX(by_seller.average_review_score) OVER ()
ORDER BY by_seller.product_revenue DESC
