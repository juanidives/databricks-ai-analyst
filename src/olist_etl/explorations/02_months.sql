-- Orders and product value per purchase month, to find the incomplete months at both ends.
WITH orders AS (
  SELECT order_id, order_status, CAST(order_purchase_timestamp AS TIMESTAMP) AS purchased_at
  FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true)
),
items AS (
  SELECT order_id, sum(CAST(price AS DECIMAL(12, 2))) AS price
  FROM read_files('/Volumes/workspace/landing/olist/olist_order_items_dataset.csv', format => 'csv', header => true)
  GROUP BY order_id
)
SELECT
  date_format(purchased_at, 'yyyy-MM') AS month,
  count(*) AS orders,
  count_if(order_status = 'delivered') AS delivered,
  count_if(order_status IN ('canceled', 'unavailable')) AS canceled_or_unavailable,
  sum(price) AS product_value,
  min(purchased_at) AS first_order,
  max(purchased_at) AS last_order
FROM orders
LEFT JOIN items USING (order_id)
GROUP BY 1
ORDER BY 1
