CREATE OR REFRESH MATERIALIZED VIEW ${silver_schema}.order_items (
  -- A row without its keys cannot be counted or joined.
  CONSTRAINT has_keys EXPECT (
    order_id IS NOT NULL AND order_item_id IS NOT NULL AND product_id IS NOT NULL AND seller_id IS NOT NULL
  ) ON VIOLATION FAIL UPDATE,
  -- Revenue comes from these two columns, so a bad value stops the pipeline. Free freight (zero) is valid.
  CONSTRAINT valid_price EXPECT (price IS NOT NULL AND price > 0) ON VIOLATION FAIL UPDATE,
  CONSTRAINT valid_freight EXPECT (freight_value IS NOT NULL AND freight_value >= 0) ON VIOLATION FAIL UPDATE
)
COMMENT 'One row per item of an order, with typed amounts in Brazilian reais.'
AS SELECT
  trim(order_id) AS order_id,
  CAST(order_item_id AS INT) AS order_item_id,
  trim(product_id) AS product_id,
  trim(seller_id) AS seller_id,
  CAST(shipping_limit_date AS TIMESTAMP) AS shipping_limit_date,
  -- Exact decimals: money must match to the cent.
  CAST(price AS DECIMAL(10, 2)) AS price,
  CAST(freight_value AS DECIMAL(10, 2)) AS freight_value
FROM ${bronze_schema}.order_items;
