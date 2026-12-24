CREATE OR REFRESH MATERIALIZED VIEW ${silver_schema}.sellers (
  CONSTRAINT has_key EXPECT (seller_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  CONSTRAINT has_state EXPECT (seller_state IS NOT NULL) ON VIOLATION FAIL UPDATE
)
COMMENT 'One row per seller.'
AS SELECT
  trim(seller_id) AS seller_id,
  -- Kept as text: a postal code can start with zero.
  trim(seller_zip_code_prefix) AS seller_zip_code_prefix,
  trim(seller_city) AS seller_city,
  trim(seller_state) AS seller_state
FROM ${bronze_schema}.sellers;
