CREATE OR REFRESH MATERIALIZED VIEW ${silver_schema}.customers (
  -- A row without its keys cannot be counted or joined.
  CONSTRAINT has_keys EXPECT (customer_id IS NOT NULL AND customer_unique_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  -- Every KPI can be read by state, so a missing one would leave orders out.
  CONSTRAINT has_state EXPECT (customer_state IS NOT NULL) ON VIOLATION FAIL UPDATE
)
COMMENT 'One row per customer record. Each order has its own customer_id; customer_unique_id is the person.'
AS SELECT
  trim(customer_id) AS customer_id,
  trim(customer_unique_id) AS customer_unique_id,
  -- Kept as text: a postal code can start with zero.
  trim(customer_zip_code_prefix) AS customer_zip_code_prefix,
  trim(customer_city) AS customer_city,
  trim(customer_state) AS customer_state
FROM ${bronze_schema}.customers;
