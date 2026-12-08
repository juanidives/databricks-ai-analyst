-- Review comments hold line breaks and quotes, so this file needs two more parser options.
CREATE OR REFRESH MATERIALIZED VIEW ${bronze_schema}.order_reviews
COMMENT 'One row per review of an order. Faithful copy of olist_order_reviews_dataset.csv, every column as text.'
AS SELECT *, _metadata.file_name AS source_file
FROM read_files(
  '${landing_path}/olist_order_reviews_dataset.csv',
  format => 'csv',
  header => true,
  inferColumnTypes => false,
  multiLine => true,
  escape => '"'
);
