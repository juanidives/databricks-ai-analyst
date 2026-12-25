-- People whose latest sale shares its second with another sale, and whether that leaves their state in doubt (decision 0016).
WITH sales AS (
  SELECT c.customer_unique_id, c.customer_state, CAST(o.order_purchase_timestamp AS TIMESTAMP) AS purchased_at
  FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true, inferSchema => false) AS o
  JOIN read_files('/Volumes/workspace/landing/olist/olist_customers_dataset.csv', format => 'csv', header => true, inferSchema => false) AS c ON c.customer_id = o.customer_id
  WHERE o.order_status NOT IN ('canceled', 'unavailable')
),
latest AS (
  SELECT * FROM sales QUALIFY rank() OVER (PARTITION BY customer_unique_id ORDER BY purchased_at DESC) = 1
),
people AS (
  SELECT customer_unique_id, count(*) AS orders, count(DISTINCT customer_state) AS states FROM latest GROUP BY customer_unique_id
)
SELECT
  count(*) AS people,
  count_if(orders > 1) AS people_with_tie,
  count_if(states > 1) AS people_with_tie_between_states
FROM people
