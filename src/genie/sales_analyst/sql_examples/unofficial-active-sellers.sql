-- question: How many sellers sold something from May to August 2018?
-- guidance: Use to count sellers, categories or states, or for an average per seller. A question about a period gets one number for all of it. First group by seller and keep with HAVING the ones with orders: a seller whose orders were all canceled or unavailable is in the view with zero orders, and sold nothing.
WITH total AS (
  SELECT MEASURE(sales.states_covered) AS states_covered
  FROM ${semantic_schema}.sales
  WHERE sales.order_month BETWEEN DATE'2018-05-01' AND DATE'2018-08-01'
),
by_seller AS (
  SELECT
    sales.seller,
    MEASURE(sales.orders) AS orders
  FROM ${semantic_schema}.sales
  WHERE sales.order_month BETWEEN DATE'2018-05-01' AND DATE'2018-08-01'
    AND sales.seller <> 'no items'
  GROUP BY ALL
  HAVING MEASURE(sales.orders) > 0
)
SELECT
  COUNT(*) AS sellers_with_sales,
  (SELECT total.states_covered FROM total) AS states_covered,
  'No' AS official_kpi,
  'Number of sellers with at least one order that was not canceled or unavailable' AS how_it_was_calculated
FROM by_seller
