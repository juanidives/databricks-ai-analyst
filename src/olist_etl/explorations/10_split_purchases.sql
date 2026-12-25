-- Why one person has two orders at almost the same time: how far apart consecutive sales are, and what they share.
-- A pair is a sale and the previous sale of the same person.
WITH payments AS (
  SELECT order_id, array_join(array_sort(collect_set(payment_type)), ', ') AS payment_types
  FROM read_files('/Volumes/workspace/landing/olist/olist_order_payments_dataset.csv', format => 'csv', header => true, inferSchema => false)
  GROUP BY order_id
),
items AS (
  SELECT order_id, collect_set(seller_id) AS sellers, collect_set(product_id) AS products
  FROM read_files('/Volumes/workspace/landing/olist/olist_order_items_dataset.csv', format => 'csv', header => true, inferSchema => false)
  GROUP BY order_id
),
sales AS (
  SELECT
    c.customer_unique_id,
    o.order_id,
    unix_timestamp(CAST(o.order_purchase_timestamp AS TIMESTAMP)) AS purchased_at,
    unix_timestamp(CAST(o.order_approved_at AS TIMESTAMP)) AS approved_at,
    p.payment_types,
    i.sellers,
    i.products
  FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true, inferSchema => false) AS o
  JOIN read_files('/Volumes/workspace/landing/olist/olist_customers_dataset.csv', format => 'csv', header => true, inferSchema => false) AS c ON c.customer_id = o.customer_id
  LEFT JOIN payments AS p ON p.order_id = o.order_id
  LEFT JOIN items AS i ON i.order_id = o.order_id
  WHERE o.order_status NOT IN ('canceled', 'unavailable')
),
pairs AS (
  SELECT
    purchased_at - lag(purchased_at) OVER w AS seconds,
    abs(approved_at - lag(approved_at) OVER w) AS approval_seconds,
    payment_types = lag(payment_types) OVER w AS same_payment,
    arrays_overlap(sellers, lag(sellers) OVER w) AS shares_seller,
    arrays_overlap(products, lag(products) OVER w) AS shares_product
  FROM sales
  WINDOW w AS (PARTITION BY customer_unique_id ORDER BY purchased_at, order_id)
)
SELECT
  CASE
    WHEN seconds = 0 THEN '1. same second'
    WHEN seconds < 60 THEN '2. 1 to 59 seconds'
    WHEN seconds < 600 THEN '3. 1 to 9 minutes'
    WHEN seconds < 86400 THEN '4. 10 minutes to 24 hours'
    ELSE '5. more than 24 hours'
  END AS gap,
  count(*) AS pairs,
  count_if(same_payment) AS same_payment_type,
  count_if(approval_seconds < 60) AS approved_within_a_minute,
  count_if(shares_seller) AS share_a_seller,
  count_if(shares_product) AS share_a_product
FROM pairs
WHERE seconds IS NOT NULL
GROUP BY ALL
ORDER BY gap
