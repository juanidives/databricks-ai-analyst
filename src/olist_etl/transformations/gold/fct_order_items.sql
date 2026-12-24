-- Date, status, customer and payment type live once, in fct_orders. Items reach them through order_id.
-- The state is the exception: the access filter needs it in every table with customer data.
CREATE OR REFRESH MATERIALIZED VIEW ${gold_schema}.fct_order_items (
  order_id STRING COMMENT 'Order the item belongs to. Links to fct_orders',
  order_item_id INT COMMENT 'Position of the item in the order: 1, 2, 3...',
  product_id STRING COMMENT 'Product sold. Links to dim_product',
  seller_id STRING COMMENT 'Seller of the item. Links to dim_seller',
  customer_state STRING COMMENT 'Brazilian state of the customer, two letters (SP is São Paulo). Not the state of the seller',
  price DECIMAL(10, 2) COMMENT 'Price of the item in Brazilian reais (BRL), without freight',
  freight_value DECIMAL(10, 2) COMMENT 'Freight of the item in Brazilian reais (BRL). Zero is free freight'
)
COMMENT 'One row per item of an order, whatever the status of the order. An order with three items has three rows. Official KPIs come from the metric views: this table also holds items of canceled and unavailable orders, which are not sales. Each person sees only the customer states they have access to.'
WITH ROW FILTER ${access_schema}.can_see_state ON (customer_state)
AS SELECT
  i.order_id,
  i.order_item_id,
  i.product_id,
  i.seller_id,
  c.customer_state,
  i.price,
  i.freight_value
FROM ${silver_schema}.order_items AS i
LEFT JOIN ${silver_schema}.orders AS o ON o.order_id = i.order_id
LEFT JOIN ${silver_schema}.customers AS c ON c.customer_id = o.customer_id;
