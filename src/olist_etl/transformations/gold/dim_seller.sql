CREATE OR REFRESH MATERIALIZED VIEW ${gold_schema}.dim_seller (
  seller_id STRING COMMENT 'Seller. Olist publishes a code, not the name',
  seller_state STRING COMMENT 'Brazilian state of the seller, two letters (SP is São Paulo)'
)
COMMENT 'One row per seller.'
AS SELECT
  seller_id,
  seller_state
FROM ${silver_schema}.sellers;
