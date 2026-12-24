-- Counted here, before the access filter: otherwise a manager would miss the purchases a person made in another state,
-- and would see fewer repeat customers than the Board sees for the same state (decision 0017).
CREATE OR REFRESH MATERIALIZED VIEW ${gold_schema}.dim_person (
  customer_unique_id STRING COMMENT 'The person. Masked outside the technical role' MASK ${access_schema}.mask_code,
  customer_state STRING COMMENT 'Brazilian state of the latest sale of the person, two letters (SP is São Paulo)',
  purchase_days BIGINT COMMENT 'Different days on which the person bought, in the whole country'
)
COMMENT 'One row per person with at least one sale, which is an order that is not canceled or unavailable. Made for repeat customers. Each person sees only the states they have access to.'
WITH ROW FILTER ${access_schema}.can_see_state ON (customer_state)
AS SELECT
  c.customer_unique_id,
  -- The order number only breaks a tie between two sales at the same second.
  max_by(c.customer_state, struct(o.order_purchase_timestamp, o.order_id)) AS customer_state,
  count(DISTINCT CAST(o.order_purchase_timestamp AS DATE)) AS purchase_days
FROM ${silver_schema}.orders AS o
JOIN ${silver_schema}.customers AS c ON c.customer_id = o.customer_id
WHERE o.order_status NOT IN ('canceled', 'unavailable')
GROUP BY c.customer_unique_id;
