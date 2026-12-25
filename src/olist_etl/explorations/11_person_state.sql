-- How many people have sales in more than one state, and whether another rule than the latest sale would settle their state (decision 0016).
WITH sales AS (
  SELECT c.customer_unique_id, c.customer_state, o.order_id, CAST(o.order_purchase_timestamp AS TIMESTAMP) AS purchased_at
  FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true, inferSchema => false) AS o
  JOIN read_files('/Volumes/workspace/landing/olist/olist_customers_dataset.csv', format => 'csv', header => true, inferSchema => false) AS c ON c.customer_id = o.customer_id
  WHERE o.order_status NOT IN ('canceled', 'unavailable')
),
by_state AS (
  SELECT customer_unique_id, customer_state, count(*) AS orders FROM sales GROUP BY customer_unique_id, customer_state
),
top_states AS (
  SELECT customer_unique_id, count(*) AS states_with_most_orders
  FROM (SELECT * FROM by_state QUALIFY rank() OVER (PARTITION BY customer_unique_id ORDER BY orders DESC) = 1)
  GROUP BY customer_unique_id
),
people AS (
  SELECT
    customer_unique_id,
    count(DISTINCT customer_state) AS states,
    min_by(customer_state, struct(purchased_at, order_id)) AS first_state,
    max_by(customer_state, struct(purchased_at, order_id)) AS latest_state
  FROM sales
  GROUP BY customer_unique_id
)
SELECT
  count(*) AS people,
  count_if(states = 1) AS one_state,
  count_if(states > 1) AS several_states,
  count_if(states_with_most_orders > 1) AS several_states_without_a_majority,
  count_if(first_state <> latest_state) AS first_and_latest_differ
FROM people
JOIN top_states USING (customer_unique_id)
