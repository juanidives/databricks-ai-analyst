-- question: How many orders had toys?
-- guidance: Use when the reader names one category, payment type or seller, and no customer state. Return the name, only the KPI the reader asks for and states_covered: the orders, the revenue and the share belong to rankings and comparisons. Always return the name next to the number: a name that does not exist then gives no rows, and never a false zero.
SELECT
  sales.category,
  MEASURE(sales.orders) AS orders,
  MEASURE(sales.states_covered) AS states_covered
FROM ${semantic_schema}.sales
WHERE sales.category = 'toys'
GROUP BY ALL
