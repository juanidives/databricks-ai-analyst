-- question: What share of the orders has a product of each category?
-- guidance: Use for a share of the total. Take the total from the measure and never from the sum of the groups, because one order can have several categories or sellers.
WITH total AS (
  SELECT
    MEASURE(sales.orders) AS orders,
    MEASURE(sales.states_covered) AS states_covered
  FROM ${semantic_schema}.sales
),
by_category AS (
  SELECT
    sales.category,
    MEASURE(sales.orders) AS orders
  FROM ${semantic_schema}.sales
  GROUP BY ALL
)
SELECT
  by_category.category,
  by_category.orders,
  try_divide(by_category.orders, total.orders) AS share_of_orders,
  total.states_covered
FROM by_category
CROSS JOIN total
ORDER BY by_category.orders DESC
