CREATE OR REFRESH MATERIALIZED VIEW ${bronze_schema}.products
COMMENT 'One row per product. Faithful copy of olist_products_dataset.csv, every column as text.'
AS SELECT *, _metadata.file_name AS source_file
FROM read_files(
  '${landing_path}/olist_products_dataset.csv',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);
