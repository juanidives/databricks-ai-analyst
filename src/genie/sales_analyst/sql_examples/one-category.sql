-- question: How many orders had toys?
-- guidance: Use when the reader names one category, state, payment type or seller. Always return the name next to the number: a name that does not exist then gives no rows, and never a false zero.
SELECT
  sales.category,
  MEASURE(sales.orders) AS orders
FROM ${semantic_schema}.sales
WHERE sales.category = 'toys'
GROUP BY ALL
