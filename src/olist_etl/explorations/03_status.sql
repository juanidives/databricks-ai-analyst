-- Orders by status, with the money in each one. This sizes the revenue and order rules (decision 0007).
WITH orders AS (
  SELECT order_id, order_status
  FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true)
),
items AS (
  SELECT order_id, count(*) AS items, sum(CAST(price AS DECIMAL(12, 2))) AS price, sum(CAST(freight_value AS DECIMAL(12, 2))) AS freight
  FROM read_files('/Volumes/workspace/landing/olist/olist_order_items_dataset.csv', format => 'csv', header => true)
  GROUP BY order_id
)
SELECT
  coalesce(order_status, 'TOTAL') AS order_status,
  count(*) AS orders,
  count_if(items IS NULL) AS orders_without_items,
  sum(items) AS items,
  sum(price) AS product_value,
  sum(freight) AS freight_value
FROM orders
LEFT JOIN items USING (order_id)
GROUP BY ROLLUP (order_status)
ORDER BY orders DESC
