CREATE OR REFRESH MATERIALIZED VIEW ${silver_schema}.products (
  -- A row without its keys cannot be counted or joined.
  CONSTRAINT has_key EXPECT (product_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  -- Known gap, counted and kept: gold shows these products as 'unknown' (decision 0016).
  CONSTRAINT has_category EXPECT (product_category_name IS NOT NULL)
)
COMMENT 'One row per product, with its category in Portuguese.'
AS SELECT
  trim(product_id) AS product_id,
  trim(product_category_name) AS product_category_name,
  -- The source spells these two columns "lenght".
  CAST(product_name_lenght AS INT) AS product_name_length,
  CAST(product_description_lenght AS INT) AS product_description_length,
  CAST(product_photos_qty AS INT) AS product_photos_qty,
  CAST(product_weight_g AS INT) AS product_weight_g,
  CAST(product_length_cm AS INT) AS product_length_cm,
  CAST(product_height_cm AS INT) AS product_height_cm,
  CAST(product_width_cm AS INT) AS product_width_cm
FROM ${bronze_schema}.products;
