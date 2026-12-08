-- Keys, gaps, and orders that belong to several sellers, categories, payments or reviews.
WITH orders AS (
  SELECT * FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true)
),
items AS (
  SELECT * FROM read_files('/Volumes/workspace/landing/olist/olist_order_items_dataset.csv', format => 'csv', header => true)
),
payments AS (
  SELECT * FROM read_files('/Volumes/workspace/landing/olist/olist_order_payments_dataset.csv', format => 'csv', header => true)
),
reviews AS (
  SELECT * FROM read_files('/Volumes/workspace/landing/olist/olist_order_reviews_dataset.csv', format => 'csv', header => true, multiLine => true, escape => '"')
),
products AS (
  SELECT * FROM read_files('/Volumes/workspace/landing/olist/olist_products_dataset.csv', format => 'csv', header => true)
),
sellers AS (
  SELECT * FROM read_files('/Volumes/workspace/landing/olist/olist_sellers_dataset.csv', format => 'csv', header => true)
),
categories AS (
  SELECT * FROM read_files('/Volumes/workspace/landing/olist/product_category_name_translation.csv', format => 'csv', header => true)
),
item_orders AS (
  SELECT
    order_id,
    count(DISTINCT seller_id) AS sellers,
    count(DISTINCT coalesce(product_category_name, 'none')) AS categories,
    sum(CAST(price AS DECIMAL(12, 2)) + CAST(freight_value AS DECIMAL(12, 2))) AS item_total
  FROM items LEFT JOIN products USING (product_id)
  GROUP BY order_id
),
payment_orders AS (
  SELECT order_id, count(*) AS payments, count(DISTINCT payment_type) AS types, sum(CAST(payment_value AS DECIMAL(12, 2))) AS paid
  FROM payments GROUP BY order_id
),
review_orders AS (
  SELECT order_id, count(*) AS reviews, count(DISTINCT review_score) AS scores FROM reviews GROUP BY order_id
)
SELECT 'orders: duplicate order_id' AS metric, count(*) - count(DISTINCT order_id) AS value FROM orders
UNION ALL SELECT 'items: duplicate order_id + order_item_id', count(*) - count(DISTINCT order_id, order_item_id) FROM items
UNION ALL SELECT 'payments: duplicate order_id + payment_sequential', count(*) - count(DISTINCT order_id, payment_sequential) FROM payments
UNION ALL SELECT 'reviews: duplicate review_id', count(*) - count(DISTINCT review_id) FROM reviews
UNION ALL SELECT 'reviews: duplicate review_id + order_id', count(*) - count(DISTINCT review_id, order_id) FROM reviews
UNION ALL SELECT 'products: duplicate product_id', count(*) - count(DISTINCT product_id) FROM products
UNION ALL SELECT 'sellers: duplicate seller_id', count(*) - count(DISTINCT seller_id) FROM sellers
UNION ALL SELECT 'reviews: score missing or outside 1 to 5', count_if(review_score IS NULL OR CAST(review_score AS INT) NOT BETWEEN 1 AND 5) FROM reviews
UNION ALL SELECT 'items: price missing, zero or negative', count_if(price IS NULL OR CAST(price AS DECIMAL(12, 2)) <= 0) FROM items
UNION ALL SELECT 'items: freight equal to zero', count_if(CAST(freight_value AS DECIMAL(12, 2)) = 0) FROM items
UNION ALL SELECT 'items: order not in orders', count(*) FROM items LEFT ANTI JOIN orders USING (order_id)
UNION ALL SELECT 'items: product not in products', count(*) FROM items LEFT ANTI JOIN products USING (product_id)
UNION ALL SELECT 'items: seller not in sellers', count(*) FROM items LEFT ANTI JOIN sellers USING (seller_id)
UNION ALL SELECT 'products: without category', count_if(product_category_name IS NULL) FROM products
UNION ALL SELECT 'items: product without category', count_if(product_category_name IS NULL) FROM items JOIN products USING (product_id)
UNION ALL SELECT 'categories without English name', count(DISTINCT product_category_name) FROM products LEFT ANTI JOIN categories USING (product_category_name) WHERE product_category_name IS NOT NULL
UNION ALL SELECT 'orders: without payment', count(*) FROM orders LEFT ANTI JOIN payment_orders USING (order_id)
UNION ALL SELECT 'orders: without review', count(*) FROM orders LEFT ANTI JOIN review_orders USING (order_id)
UNION ALL SELECT 'orders: more than one review', count_if(reviews > 1) FROM review_orders
UNION ALL SELECT 'orders: more than one review, different scores', count_if(scores > 1) FROM review_orders
UNION ALL SELECT 'orders: more than one payment line', count_if(payments > 1) FROM payment_orders
UNION ALL SELECT 'orders: more than one payment type', count_if(types > 1) FROM payment_orders
UNION ALL SELECT 'orders: more than one seller', count_if(sellers > 1) FROM item_orders
UNION ALL SELECT 'orders: more than one category', count_if(categories > 1) FROM item_orders
UNION ALL SELECT 'orders: paid differs from items + freight by more than 1 real', count_if(abs(paid - item_total) > 1) FROM item_orders JOIN payment_orders USING (order_id)
