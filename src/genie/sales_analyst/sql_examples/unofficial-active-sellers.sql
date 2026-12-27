-- question: How many sellers sold something in each month of 2018?
-- guidance: Use to count sellers, categories or states, or for an average per seller. First group by seller and keep with HAVING the ones with orders: a seller whose orders were all canceled or unavailable is in the view with zero orders, and sold nothing.
WITH by_seller AS (
  SELECT
    sales.order_month,
    sales.seller,
    MEASURE(sales.orders) AS orders
  FROM ${semantic_schema}.sales
  WHERE sales.order_month BETWEEN DATE'2018-01-01' AND DATE'2018-08-01'
    AND sales.seller <> 'no items'
  GROUP BY ALL
  HAVING MEASURE(sales.orders) > 0
)
SELECT
  by_seller.order_month,
  COUNT(*) AS sellers_with_sales,
  'No' AS official_kpi,
  'Number of sellers with at least one order that was not canceled or unavailable' AS how_it_was_calculated
FROM by_seller
GROUP BY by_seller.order_month
ORDER BY by_seller.order_month
