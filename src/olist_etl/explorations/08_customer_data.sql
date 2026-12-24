-- How easily the customer fields point to one person, and how many orders cross states (decision 0017).
WITH customers AS (
  SELECT * FROM read_files('/Volumes/workspace/landing/olist/olist_customers_dataset.csv', format => 'csv', header => true, inferSchema => false)
),
prefixes AS (
  SELECT count(DISTINCT customer_unique_id) AS people FROM customers GROUP BY customer_zip_code_prefix
),
cities AS (
  SELECT count(DISTINCT customer_unique_id) AS people FROM customers GROUP BY customer_state, customer_city
),
item_orders AS (
  SELECT i.order_id, max(CASE WHEN s.seller_state <> c.customer_state THEN 1 ELSE 0 END) AS crosses
  FROM read_files('/Volumes/workspace/landing/olist/olist_order_items_dataset.csv', format => 'csv', header => true) AS i
  JOIN read_files('/Volumes/workspace/landing/olist/olist_sellers_dataset.csv', format => 'csv', header => true) AS s ON s.seller_id = i.seller_id
  JOIN read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true) AS o ON o.order_id = i.order_id
  JOIN customers AS c ON c.customer_id = o.customer_id
  GROUP BY i.order_id
)
SELECT 'postal code prefixes' AS metric, count(*) AS value FROM prefixes
UNION ALL SELECT 'postal code prefixes with one person', count_if(people = 1) FROM prefixes
UNION ALL SELECT 'cities', count(*) FROM cities
UNION ALL SELECT 'cities with one person', count_if(people = 1) FROM cities
UNION ALL SELECT 'orders with items', count(*) FROM item_orders
UNION ALL SELECT 'orders with a seller from another state', sum(crosses) FROM item_orders
