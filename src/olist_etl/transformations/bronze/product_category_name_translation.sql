CREATE OR REFRESH MATERIALIZED VIEW ${bronze_schema}.product_category_name_translation
COMMENT 'One row per category, with its English name. Faithful copy of product_category_name_translation.csv, every column as text.'
AS SELECT *, _metadata.file_name AS source_file
FROM read_files(
  '${landing_path}/product_category_name_translation.csv',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);
