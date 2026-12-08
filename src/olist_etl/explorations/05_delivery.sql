-- Delivery time and delay of delivered orders: mean against median, and the effect of a tolerance.
WITH delivered AS (
  SELECT
    CAST(order_purchase_timestamp AS TIMESTAMP) AS purchased_at,
    CAST(order_delivered_customer_date AS TIMESTAMP) AS delivered_at,
    CAST(order_estimated_delivery_date AS TIMESTAMP) AS promised_at
  FROM read_files('/Volumes/workspace/landing/olist/olist_orders_dataset.csv', format => 'csv', header => true)
  WHERE order_status = 'delivered'
),
timed AS (
  SELECT
    (unix_timestamp(delivered_at) - unix_timestamp(purchased_at)) / 86400 AS days,
    datediff(delivered_at, promised_at) AS days_late,
    delivered_at > promised_at AS late_by_timestamp,
    promised_at <> date_trunc('DAY', promised_at) AS promise_has_time
  FROM delivered
  WHERE delivered_at IS NOT NULL
)
SELECT
  (SELECT count(*) FROM delivered) AS delivered_orders,
  (SELECT count(*) FROM delivered WHERE delivered_at IS NULL) AS delivered_without_date,
  count_if(days < 0) AS delivered_before_purchase,
  count_if(promise_has_time) AS promises_not_at_midnight,
  round(avg(days), 2) AS mean_days,
  round(percentile(days, 0.5), 2) AS median_days,
  round(percentile(days, 0.9), 2) AS p90_days,
  round(max(days), 1) AS max_days,
  count_if(days > 60) AS over_60_days,
  round(100 * avg(CASE WHEN late_by_timestamp THEN 0 ELSE 1 END), 2) AS on_time_pct_by_timestamp,
  round(100 * avg(CASE WHEN days_late <= 0 THEN 1 ELSE 0 END), 2) AS on_time_pct_by_date,
  round(100 * avg(CASE WHEN days_late <= 1 THEN 1 ELSE 0 END), 2) AS on_time_pct_1_day_tolerance,
  round(100 * avg(CASE WHEN days_late <= 3 THEN 1 ELSE 0 END), 2) AS on_time_pct_3_day_tolerance
FROM timed
