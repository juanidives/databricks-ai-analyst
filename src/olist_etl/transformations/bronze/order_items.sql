CREATE OR REFRESH MATERIALIZED VIEW ${bronze_schema}.order_items
COMMENT 'One row per item of an order. Faithful copy of olist_order_items_dataset.csv, every column as text.'
AS SELECT *, _metadata.file_name AS source_file
FROM read_files(
  '${landing_path}/olist_order_items_dataset.csv',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);
