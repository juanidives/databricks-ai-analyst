-- Date, status, customer and payment type live once, in fct_orders. Items reach them through order_id.
CREATE OR REFRESH MATERIALIZED VIEW ${gold_schema}.fct_order_items (
  order_id STRING COMMENT 'Order the item belongs to. Links to fct_orders',
  order_item_id INT COMMENT 'Position of the item in the order: 1, 2, 3...',
  product_id STRING COMMENT 'Product sold. Links to dim_product',
  seller_id STRING COMMENT 'Seller of the item. Links to dim_seller',
  price DECIMAL(10, 2) COMMENT 'Price of the item in Brazilian reais (BRL), without freight',
  freight_value DECIMAL(10, 2) COMMENT 'Freight of the item in Brazilian reais (BRL). Zero is free freight'
)
COMMENT 'One row per item of an order, whatever the status of the order. An order with three items has three rows.'
AS SELECT
  order_id,
  order_item_id,
  product_id,
  seller_id,
  price,
  freight_value
FROM ${silver_schema}.order_items;
