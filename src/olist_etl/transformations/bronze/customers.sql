CREATE OR REFRESH MATERIALIZED VIEW ${bronze_schema}.customers
COMMENT 'One row per order''s customer record. Faithful copy of olist_customers_dataset.csv, every column as text.'
AS SELECT *, _metadata.file_name AS source_file
FROM read_files(
  '${landing_path}/olist_customers_dataset.csv',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);
