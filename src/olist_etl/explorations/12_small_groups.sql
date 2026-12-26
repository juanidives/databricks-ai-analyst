-- How many answers of the agent would rest on very few customers, for each minimum group size (G1 question 5, decision 0017).
-- Read from gold with the technical role, so no state is filtered out. Parameter gold: catalog and schema of the gold tables.
WITH sales AS (
  SELECT
    o.order_id,
    c.customer_unique_id AS person,
    o.customer_state,
    date_trunc('MONTH', o.purchase_date) AS month,
    i.seller_id,
    p.category
  FROM IDENTIFIER(:gold || '.fct_orders') AS o
  JOIN IDENTIFIER(:gold || '.dim_customer') AS c ON c.customer_id = o.customer_id
  LEFT JOIN IDENTIFIER(:gold || '.fct_order_items') AS i ON i.order_id = o.order_id
  LEFT JOIN IDENTIFIER(:gold || '.dim_product') AS p ON p.product_id = i.product_id
  WHERE o.order_status NOT IN ('canceled', 'unavailable')
),
groups AS (
  SELECT '1 state' AS question, count(DISTINCT person) AS customers, count(DISTINCT order_id) AS orders
  FROM sales GROUP BY customer_state
  UNION ALL
  SELECT '2 category', count(DISTINCT person), count(DISTINCT order_id)
  FROM sales GROUP BY category
  UNION ALL
  SELECT '3 state and month', count(DISTINCT person), count(DISTINCT order_id)
  FROM sales GROUP BY customer_state, month
  UNION ALL
  SELECT '4 state and category', count(DISTINCT person), count(DISTINCT order_id)
  FROM sales GROUP BY customer_state, category
  UNION ALL
  SELECT '5 state, month and category', count(DISTINCT person), count(DISTINCT order_id)
  FROM sales GROUP BY customer_state, month, category
  UNION ALL
  SELECT '6 seller', count(DISTINCT person), count(DISTINCT order_id)
  FROM sales WHERE seller_id IS NOT NULL GROUP BY seller_id
  UNION ALL
  SELECT '7 seller and month', count(DISTINCT person), count(DISTINCT order_id)
  FROM sales WHERE seller_id IS NOT NULL GROUP BY seller_id, month
)
SELECT
  question,
  count(*) AS groups,
  min(customers) AS smallest,
  count_if(customers = 1) AS with_1_customer,
  count_if(customers < 5) AS under_5,
  count_if(customers < 10) AS under_10,
  round(100 * try_divide(count_if(customers < 5), count(*)), 2) AS pct_of_groups_under_5,
  round(100 * try_divide(sum(orders) FILTER (WHERE customers < 5), sum(orders)), 2) AS pct_of_orders_under_5
FROM groups
GROUP BY question
ORDER BY question
