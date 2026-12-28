-- question: How many orders did customers in Pernambuco place in March 2018?
-- guidance: Use when the reader names one customer state. Return only the KPI the reader asks for and states_covered, without GROUP BY, so there is always one row. When states_covered is 'none', nothing matched: the state does not exist or is outside the ones the reader has access to, and the zero is not a number of sales. When it has the state, zero orders means that every order was canceled or unavailable.
SELECT
  MEASURE(sales.orders) AS orders,
  MEASURE(sales.states_covered) AS states_covered
FROM ${semantic_schema}.sales
WHERE sales.customer_state = 'PE'
  AND sales.order_month = DATE'2018-03-01'
