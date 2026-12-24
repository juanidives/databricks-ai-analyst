CREATE OR REFRESH MATERIALIZED VIEW ${silver_schema}.order_payments (
  -- A row without its keys cannot be counted or joined.
  CONSTRAINT has_keys EXPECT (order_id IS NOT NULL AND payment_sequential IS NOT NULL) ON VIOLATION FAIL UPDATE,
  -- The payment type of an order is the one with the highest amount, so both must be there. Zero is valid.
  CONSTRAINT has_type_and_amount EXPECT (
    payment_type IS NOT NULL AND payment_value IS NOT NULL AND payment_value >= 0
  ) ON VIOLATION FAIL UPDATE
)
COMMENT 'One row per payment of an order, with typed amounts in Brazilian reais.'
AS SELECT
  trim(order_id) AS order_id,
  CAST(payment_sequential AS INT) AS payment_sequential,
  trim(payment_type) AS payment_type,
  CAST(payment_installments AS INT) AS payment_installments,
  CAST(payment_value AS DECIMAL(10, 2)) AS payment_value
FROM ${bronze_schema}.order_payments;
