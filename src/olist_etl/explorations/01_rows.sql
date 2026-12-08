-- Rows per file. Review comments hold line breaks and quotes, so the parser options matter.
SELECT 'customers' AS file, count(*) AS row_count FROM read_files('/Volumes/workspace/landing/olist/olist_customers_dataset.csv', format => 'csv', header => true)
UNION ALL
SELECT 'order_items', count(*) FROM read_files('/Volumes/workspace/landing/olist/olist_order_items_dataset.csv', format => 'csv', header => true)
UNION ALL
SELECT 'order_payments', count(*) FROM read_files('/Volumes/workspace/landing/olist/olist_order_payments_dataset.csv', format => 'csv', header => true)
UNION ALL
SELECT 'order_reviews', count(*) FROM read_files('/Volumes/workspace/landing/olist/olist_order_reviews_dataset.csv', format => 'csv', header => true, multiLine => true, escape => '"')
UNION ALL
SELECT 'orders', count(*) FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true)
UNION ALL
SELECT 'products', count(*) FROM read_files('/Volumes/workspace/landing/olist/olist_products_dataset.csv', format => 'csv', header => true)
UNION ALL
SELECT 'sellers', count(*) FROM read_files('/Volumes/workspace/landing/olist/olist_sellers_dataset.csv', format => 'csv', header => true)
UNION ALL
SELECT 'product_category_name_translation', count(*) FROM read_files('/Volumes/workspace/landing/olist/product_category_name_translation.csv', format => 'csv', header => true)
ORDER BY file
