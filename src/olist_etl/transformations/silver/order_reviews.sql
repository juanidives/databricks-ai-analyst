-- The comment texts stay in bronze: version 1 uses the score only (decision 0011).
CREATE OR REFRESH MATERIALIZED VIEW ${silver_schema}.order_reviews (
  -- A row without its keys cannot be counted or joined.
  CONSTRAINT has_keys EXPECT (review_id IS NOT NULL AND order_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  -- Olist scores go from 1 to 5. Any other value would distort the average.
  CONSTRAINT valid_score EXPECT (review_score IS NOT NULL AND review_score BETWEEN 1 AND 5) ON VIOLATION FAIL UPDATE,
  -- The answer time decides which review of an order is the latest.
  CONSTRAINT has_answer_time EXPECT (review_answer_timestamp IS NOT NULL) ON VIOLATION FAIL UPDATE
)
COMMENT 'One row per review of an order. A review can cover several orders, so the key is review_id with order_id.'
AS SELECT
  trim(review_id) AS review_id,
  trim(order_id) AS order_id,
  CAST(review_score AS INT) AS review_score,
  CAST(review_creation_date AS TIMESTAMP) AS review_creation_date,
  CAST(review_answer_timestamp AS TIMESTAMP) AS review_answer_timestamp
FROM ${bronze_schema}.order_reviews;
