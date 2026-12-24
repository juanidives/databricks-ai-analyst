CREATE OR REFRESH MATERIALIZED VIEW ${silver_schema}.orders (
  -- A row without its keys cannot be counted or joined.
  CONSTRAINT has_keys EXPECT (order_id IS NOT NULL AND customer_id IS NOT NULL) ON VIOLATION FAIL UPDATE,
  -- The purchase date gives the month of the KPIs and the purchase days of repeat customers.
  CONSTRAINT has_purchase_time EXPECT (order_purchase_timestamp IS NOT NULL) ON VIOLATION FAIL UPDATE,
  -- A new status would count as a sale without anyone deciding it (decision 0007), so the pipeline stops.
  CONSTRAINT known_status EXPECT (order_status IN (
    'created', 'approved', 'processing', 'invoiced', 'shipped', 'delivered', 'canceled', 'unavailable'
  )) ON VIOLATION FAIL UPDATE,
  -- Known gap, counted and kept: the sale is real even when the delivery date is missing.
  CONSTRAINT delivered_has_date EXPECT (order_status <> 'delivered' OR order_delivered_customer_date IS NOT NULL)
)
COMMENT 'One row per order, with typed dates.'
AS SELECT
  -- Trimmed here and in every silver table: a stray space would split a group or break a join.
  trim(order_id) AS order_id,
  trim(customer_id) AS customer_id,
  trim(order_status) AS order_status,
  -- Local Brazilian times without a time zone. Kept exactly as written: no conversion.
  CAST(order_purchase_timestamp AS TIMESTAMP) AS order_purchase_timestamp,
  CAST(order_approved_at AS TIMESTAMP) AS order_approved_at,
  CAST(order_delivered_carrier_date AS TIMESTAMP) AS order_delivered_carrier_date,
  CAST(order_delivered_customer_date AS TIMESTAMP) AS order_delivered_customer_date,
  -- The promise is a day: every value in the source is midnight.
  CAST(order_estimated_delivery_date AS DATE) AS order_estimated_delivery_date
FROM ${bronze_schema}.orders;
