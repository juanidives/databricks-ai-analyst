-- question: Which sellers have the worst on-time delivery?
-- guidance: Use to rank sellers, categories or states by a KPI, or to find the best or the worst one. Without a number in the question, list ten, also when the reader asks for one, because several can tie. Never add a minimum number of orders. Always add the orders, the product revenue and the share of the total revenue, so the reader sees how much each group weighs, and few_orders, which marks the groups with fewer than 5 orders. Leave out 'no items', which is neither a seller nor a category, and the groups with no value for the KPI, or they come first. In a tie, the group that sells more comes first, and groups_in_tie of groups_compared says how many have the same value, out of how many: the list can show only some of them. states_covered comes from the total, the same in every row; leave it out when each group is a customer state.
WITH total AS (
  SELECT
    MEASURE(sales.product_revenue) AS product_revenue,
    MEASURE(sales.states_covered) AS states_covered
  FROM ${semantic_schema}.sales
),
by_seller AS (
  SELECT
    sales.seller,
    MEASURE(sales.on_time_delivery_rate) AS on_time_delivery_rate,
    MEASURE(sales.orders) AS orders,
    MEASURE(sales.product_revenue) AS product_revenue
  FROM ${semantic_schema}.sales
  WHERE sales.seller <> 'no items'
  GROUP BY ALL
)
SELECT
  by_seller.seller,
  by_seller.on_time_delivery_rate,
  by_seller.orders,
  by_seller.product_revenue,
  try_divide(by_seller.product_revenue, total.product_revenue) AS share_of_revenue,
  by_seller.orders < 5 AS few_orders,
  COUNT(*) OVER (PARTITION BY by_seller.on_time_delivery_rate) AS groups_in_tie,
  COUNT(*) OVER () AS groups_compared,
  total.states_covered
FROM by_seller
CROSS JOIN total
WHERE by_seller.on_time_delivery_rate IS NOT NULL
ORDER BY by_seller.on_time_delivery_rate, by_seller.product_revenue DESC
LIMIT 10
