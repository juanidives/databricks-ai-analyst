-- Effect of reviews from canceled and unavailable orders on the score, and ties for the latest review.
WITH r AS (
  SELECT order_id, review_id, CAST(review_score AS INT) AS score, CAST(review_answer_timestamp AS TIMESTAMP) AS answered_at
  FROM read_files('/Volumes/workspace/landing/olist/olist_order_reviews_dataset.csv', format => 'csv', header => true, multiLine => true, escape => '"')
),
o AS (
  SELECT order_id, order_status FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true)
),
latest AS (
  SELECT * FROM r QUALIFY row_number() OVER (PARTITION BY order_id ORDER BY answered_at DESC, review_id) = 1
),
ties AS (SELECT order_id, answered_at FROM r GROUP BY ALL HAVING count(*) > 1)
SELECT
  count(*) AS orders_with_review,
  round(avg(score), 4) AS all_orders,
  round(avg(CASE WHEN order_status NOT IN ('canceled', 'unavailable') THEN score END), 4) AS sales_only,
  round(avg(CASE WHEN order_status IN ('canceled', 'unavailable') THEN score END), 4) AS canceled_unavailable,
  count_if(order_status IN ('canceled', 'unavailable')) AS canceled_reviews,
  (SELECT count(*) FROM ties) AS ties
FROM latest JOIN o USING (order_id)
