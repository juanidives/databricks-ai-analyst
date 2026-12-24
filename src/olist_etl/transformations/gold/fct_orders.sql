-- Payments and reviews are reduced to one row per order before the join, so no order is counted twice.
-- Every gold table reads silver, never gold: a refresh through a filtered table would save only what the pipeline owner may see.
CREATE OR REFRESH MATERIALIZED VIEW ${gold_schema}.fct_orders (
  order_id STRING COMMENT 'Order number',
  customer_id STRING COMMENT 'Customer record of this order. Links to dim_customer. Masked outside the technical role' MASK ${access_schema}.mask_code,
  customer_state STRING COMMENT 'Brazilian state of the customer, two letters (SP is São Paulo)',
  order_status STRING COMMENT 'Last known status: created, approved, processing, invoiced, shipped, delivered, canceled or unavailable',
  purchased_at TIMESTAMP COMMENT 'Date and time of the purchase, local time',
  purchase_date DATE COMMENT 'Day of the purchase',
  delivered_at TIMESTAMP COMMENT 'Date and time the customer received the order, local time. Empty when there is no delivery date',
  promised_date DATE COMMENT 'Delivery day promised to the customer at the purchase',
  delivery_days DOUBLE COMMENT 'Days from purchase to delivery, with decimals. Empty when there is no delivery date',
  days_late INT COMMENT 'Calendar days between the promised day and the delivery. Zero is the promised day, negative is early, positive is late. Empty when there is no delivery date',
  main_payment_type STRING COMMENT 'Payment type with the highest amount paid in the order. A tie takes the first in alphabetical order. unknown when the order has no payment',
  review_score INT COMMENT 'Score from 1 (worst) to 5 (best) of the latest review of the order. Empty when there is no review'
)
COMMENT 'One row per order, whatever its status: purchase, delivery, payment type and review score. Official KPIs come from the metric views: this table also holds canceled and unavailable orders, which are not sales. Each person sees only the customer states they have access to.'
WITH ROW FILTER ${access_schema}.can_see_state ON (customer_state)
AS
WITH paid_by_type AS (
  SELECT order_id, payment_type, sum(payment_value) AS paid
  FROM ${silver_schema}.order_payments
  GROUP BY order_id, payment_type
),
main_payment AS (
  SELECT order_id, payment_type
  FROM paid_by_type
  QUALIFY row_number() OVER (PARTITION BY order_id ORDER BY paid DESC, payment_type) = 1
),
latest_review AS (
  SELECT order_id, review_score
  FROM ${silver_schema}.order_reviews
  QUALIFY row_number() OVER (PARTITION BY order_id ORDER BY review_answer_timestamp DESC, review_id) = 1
)
SELECT
  o.order_id,
  o.customer_id,
  c.customer_state,
  o.order_status,
  o.order_purchase_timestamp AS purchased_at,
  CAST(o.order_purchase_timestamp AS DATE) AS purchase_date,
  o.order_delivered_customer_date AS delivered_at,
  o.order_estimated_delivery_date AS promised_date,
  timestampdiff(SECOND, o.order_purchase_timestamp, o.order_delivered_customer_date) / 86400 AS delivery_days,
  datediff(CAST(o.order_delivered_customer_date AS DATE), o.order_estimated_delivery_date) AS days_late,
  coalesce(p.payment_type, 'unknown') AS main_payment_type,
  r.review_score
FROM ${silver_schema}.orders AS o
LEFT JOIN ${silver_schema}.customers AS c ON c.customer_id = o.customer_id
LEFT JOIN main_payment AS p ON p.order_id = o.order_id
LEFT JOIN latest_review AS r ON r.order_id = o.order_id;
