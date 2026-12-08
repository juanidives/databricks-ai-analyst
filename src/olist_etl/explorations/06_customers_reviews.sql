-- Repeat customers under each rule, and the review score under each rule for orders with two reviews.
WITH orders AS (
  SELECT o.order_id, o.customer_id, c.customer_unique_id, o.order_status, CAST(o.order_purchase_timestamp AS TIMESTAMP) AS purchased_at
  FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true) AS o
  JOIN read_files('/Volumes/workspace/landing/olist/olist_customers_dataset.csv', format => 'csv', header => true) AS c USING (customer_id)
),
gaps AS (
  SELECT *, lag(purchased_at) OVER (PARTITION BY customer_unique_id ORDER BY purchased_at, order_id) AS previous_at
  FROM orders
),
people AS (
  SELECT
    customer_unique_id,
    count(*) AS orders,
    count_if(order_status = 'delivered') AS delivered,
    count_if(order_status NOT IN ('canceled', 'unavailable')) AS valid,
    count(DISTINCT to_date(purchased_at)) AS days_with_order,
    count(DISTINCT CASE WHEN order_status NOT IN ('canceled', 'unavailable') THEN to_date(purchased_at) END) AS valid_days,
    count_if(purchased_at <= previous_at + INTERVAL 365 DAYS) AS within_a_year
  FROM gaps
  GROUP BY customer_unique_id
),
reviews AS (
  SELECT order_id, CAST(review_score AS INT) AS score, CAST(review_answer_timestamp AS TIMESTAMP) AS answered_at
  FROM read_files('/Volumes/workspace/landing/olist/olist_order_reviews_dataset.csv', format => 'csv', header => true, multiLine => true, escape => '"')
),
per_order AS (
  SELECT order_id, avg(score) AS mean_score, max_by(score, answered_at) AS latest_score FROM reviews GROUP BY order_id
)
SELECT 'customer_id values' AS metric, CAST(count(DISTINCT customer_id) AS DOUBLE) AS value FROM orders
UNION ALL SELECT 'people (customer_unique_id)', count(*) FROM people
UNION ALL SELECT 'people with 2+ orders, any status', count_if(orders > 1) FROM people
UNION ALL SELECT 'people with 2+ orders, not canceled or unavailable', count_if(valid > 1) FROM people
UNION ALL SELECT 'people with 1+ orders, not canceled or unavailable', count_if(valid > 0) FROM people
UNION ALL SELECT 'people with 2+ delivered orders', count_if(delivered > 1) FROM people
UNION ALL SELECT 'people with orders on 2+ different days', count_if(days_with_order > 1) FROM people
UNION ALL SELECT 'people with orders on 2+ different days, not canceled or unavailable', count_if(valid_days > 1) FROM people
UNION ALL SELECT 'people with 1+ delivered orders', count_if(delivered > 0) FROM people
UNION ALL SELECT 'people with a second order within 365 days', count_if(within_a_year > 0) FROM people
UNION ALL SELECT 'mean score, every review', round(avg(score), 4) FROM reviews
UNION ALL SELECT 'mean score, mean per order', round(avg(mean_score), 4) FROM per_order
UNION ALL SELECT 'mean score, latest review per order', round(avg(latest_score), 4) FROM per_order
