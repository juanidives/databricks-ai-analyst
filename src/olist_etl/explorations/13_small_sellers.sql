-- Whether a seller with few customers also sells little (decision 0018). Sales only.
-- Read from gold with the technical role, so no state is filtered out. Parameter gold: catalog and schema of the gold tables.
WITH sellers AS (
  SELECT
    i.seller_id,
    count(DISTINCT c.customer_unique_id) AS customers,
    count(DISTINCT o.order_id) AS orders,
    sum(i.price) AS revenue
  FROM IDENTIFIER(:gold || '.fct_orders') AS o
  JOIN IDENTIFIER(:gold || '.dim_customer') AS c ON c.customer_id = o.customer_id
  JOIN IDENTIFIER(:gold || '.fct_order_items') AS i ON i.order_id = o.order_id
  WHERE o.order_status NOT IN ('canceled', 'unavailable')
  GROUP BY i.seller_id
),
ranked AS (
  SELECT
    seller_id,
    customers,
    orders,
    revenue,
    rank() OVER (ORDER BY revenue DESC) AS place,
    median(revenue) OVER () AS median_revenue
  FROM sellers
)
SELECT
  if(customers < 5, 'fewer than 5 customers', '5 customers or more') AS sellers_with,
  count(seller_id) AS sellers,
  sum(revenue) AS revenue,
  round(try_divide(sum(revenue), sum(sum(revenue)) OVER ()), 4) AS share_of_revenue,
  max(revenue) AS highest_revenue,
  min(place) AS best_place_by_revenue,
  max_by(orders, revenue) AS orders_of_the_highest,
  max_by(customers, revenue) AS customers_of_the_highest,
  count_if(revenue > median_revenue) AS above_the_median_seller,
  count_if(orders < 5) AS with_fewer_than_5_orders
FROM ranked
GROUP BY ALL
ORDER BY sellers_with DESC
