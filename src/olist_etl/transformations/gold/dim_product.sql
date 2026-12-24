CREATE OR REFRESH MATERIALIZED VIEW ${gold_schema}.dim_product (
  product_id STRING COMMENT 'Product. Olist publishes a code, not the name',
  category STRING COMMENT 'Product category in English, for example health_beauty. unknown when the product has no category'
)
COMMENT 'One row per product, with its category.'
AS SELECT
  p.product_id,
  -- A category without an English name keeps its Portuguese name, so it is never mistaken for a missing one.
  coalesce(t.product_category_name_english, p.product_category_name, 'unknown') AS category
FROM ${silver_schema}.products AS p
LEFT JOIN ${silver_schema}.product_category_name_translation AS t
  ON t.product_category_name = p.product_category_name;
