CREATE OR REPLACE VIEW ${semantic_schema}.categories (
  category COMMENT 'Product category in English, for example health_beauty. unknown when the product has no category'
)
COMMENT 'Names of the product categories, one row each. It has no sales: every number comes from the metric views'
AS SELECT DISTINCT category
FROM ${gold_schema}.dim_product
