-- question: How many orders had home appliances?
-- guidance: Use when more than one category fits the name the reader uses. The data writes some categories with two names: home_appliances and home_appliances_2, home_confort and home_comfort_2. Filter by every name that fits, return one row for each, and never add them up, because one order can have both.
SELECT
  sales.category,
  MEASURE(sales.orders) AS orders,
  MEASURE(sales.states_covered) AS states_covered
FROM ${semantic_schema}.sales
WHERE sales.category IN ('home_appliances', 'home_appliances_2')
GROUP BY ALL
ORDER BY orders DESC
