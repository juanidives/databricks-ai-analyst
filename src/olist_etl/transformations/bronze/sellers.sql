CREATE OR REFRESH MATERIALIZED VIEW ${bronze_schema}.sellers
COMMENT 'One row per seller. Faithful copy of olist_sellers_dataset.csv, every column as text.'
AS SELECT *, _metadata.file_name AS source_file
FROM read_files(
  '${landing_path}/olist_sellers_dataset.csv',
  format => 'csv',
  header => true,
  inferColumnTypes => false
);
