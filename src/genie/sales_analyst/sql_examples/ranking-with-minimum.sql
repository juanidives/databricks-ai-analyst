-- question: Which sellers with at least 100 orders have the lowest review score?
-- guidance: Use to rank groups by an average or a rate when the reader gives a minimum size. Filter a measure with HAVING, never with WHERE.
SELECT
  sales.seller,
  MEASURE(sales.average_review_score) AS average_review_score,
  MEASURE(sales.on_time_delivery_rate) AS on_time_delivery_rate,
  MEASURE(sales.orders) AS orders
FROM ${semantic_schema}.sales
WHERE sales.seller <> 'no items'
GROUP BY ALL
HAVING MEASURE(sales.orders) >= 100
ORDER BY average_review_score
LIMIT 10
