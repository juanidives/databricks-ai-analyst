CREATE OR REFRESH MATERIALIZED VIEW ${bronze_schema}.orders
COMMENT 'One row per order. Faithful copy of olist_orders_dataset.csv, every column as text.'
AS SELECT *, _metadata.file_name AS source_file
FROM read_files(
  '${landing_path}/olist_orders_dataset.csv',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);
