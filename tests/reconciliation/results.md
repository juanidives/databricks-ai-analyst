# Reconciliation results

Evidence for gate G1. Amounts in Brazilian reais (BRL).

## KPIs against manual SQL

- Date: 2026-12-24
- Commit: `a54cea5`, deployed to `dev`
- Command: `databricks bundle run quality_checks -t dev --profile <profile>`
- Result: 26,119 of 26,119 values match

Each manual query is written from the decision records ([0007](../../docs/decisions/0007-revenue-and-order-rules.md), [0016](../../docs/decisions/0016-other-kpi-rules.md)) and reads silver, never gold and never the metric view ([kpis_against_sql.py](kpis_against_sql.py)). Counts match exactly, money to the cent, rates and averages to 4 decimals. The slices are the total, the month with most orders (November 2017) and one customer state (Rio de Janeiro). Repeat customers has no month: it needs the whole history.

| KPI | Slice | Metric view | Manual query | Match |
| --- | --- | --- | --- | --- |
| product_revenue | total | 13,494,400.74 | 13,494,400.74 | yes |
| freight_revenue | total | 2,241,126.29 | 2,241,126.29 | yes |
| orders | total | 98,207 | 98,207 | yes |
| average_order_value | total | 137.4077 | 137.4077 | yes |
| items_per_order | total | 1.1415 | 1.1415 | yes |
| delivery_time | total | 10.2175 | 10.2175 | yes |
| on_time_delivery_rate | total | 0.9323 | 0.9323 | yes |
| average_review_score | total | 4.0864 | 4.0864 | yes |
| cancellation_rate | total | 0.0124 | 0.0124 | yes |
| repeat_customer_rate | total | 0.0217 | 0.0217 | yes |
| product_revenue | 2017-11-01 | 1,003,862.14 | 1,003,862.14 | yes |
| freight_revenue | 2017-11-01 | 168,329.54 | 168,329.54 | yes |
| orders | 2017-11-01 | 7,423 | 7,423 | yes |
| average_order_value | 2017-11-01 | 135.2367 | 135.2367 | yes |
| items_per_order | 2017-11-01 | 1.1621 | 1.1621 | yes |
| delivery_time | 2017-11-01 | 12.6987 | 12.6987 | yes |
| on_time_delivery_rate | 2017-11-01 | 0.8760 | 0.8760 | yes |
| average_review_score | 2017-11-01 | 3.9107 | 3.9107 | yes |
| cancellation_rate | 2017-11-01 | 0.0160 | 0.0160 | yes |
| product_revenue | RJ | 1,811,623.42 | 1,811,623.42 | yes |
| freight_revenue | RJ | 304,044.14 | 304,044.14 | yes |
| orders | RJ | 12,698 | 12,698 | yes |
| average_order_value | RJ | 142.6700 | 142.6700 | yes |
| items_per_order | RJ | 1.1426 | 1.1426 | yes |
| delivery_time | RJ | 12.0416 | 12.0416 | yes |
| on_time_delivery_rate | RJ | 0.8789 | 0.8789 | yes |
| average_review_score | RJ | 3.8774 | 3.8774 | yes |
| cancellation_rate | RJ | 0.0120 | 0.0120 | yes |
| repeat_customer_rate | RJ | 0.0247 | 0.0247 | yes |

The same comparison for every group of every dimension: each month, state, payment type, category and seller. An order without items, such as most canceled ones, is in the group `no items`.

| Metric view | Dimension | Groups | Values compared | Values that match |
| --- | --- | --- | --- | --- |
| sales | total | 1 | 8 | 8 |
| sales | order_month | 25 | 200 | 200 |
| sales | customer_state | 27 | 216 | 216 |
| sales | payment_type | 6 | 48 | 48 |
| sales | category | 75 | 600 | 600 |
| sales | seller_state | 24 | 192 | 192 |
| sales | seller | 3,096 | 24,768 | 24,768 |
| cancellations | total | 1 | 1 | 1 |
| cancellations | order_month | 25 | 25 | 25 |
| cancellations | customer_state | 27 | 27 | 27 |
| cancellations | payment_type | 6 | 6 | 6 |
| customers | total | 1 | 1 | 1 |
| customers | customer_state | 27 | 27 | 27 |

## Genie Agent: first questions

- Date: 2026-12-25
- Commit: `53bc9dc`, deployed to `dev`
- How: each question asked once to the agent, in a new conversation, with the technical role

A first check that the agent takes its numbers from the KPIs. It is not the evaluation: the questions with an answer key come in stage 2, and none of these may be used there.

| Question | Agent | KPI | Match |
| --- | --- | --- | --- |
| What was the product revenue in November 2017? | 1,003,862.14 | 1,003,862.14 | yes |
| How many orders did customers in Rio de Janeiro place? | 12,698 | 12,698 | yes |
| What percentage of orders arrives on time? | 93.23% | 93.23% | yes |
| What is our cancellation rate? | 1.24% | 1.24% | yes |
| What share of customers come back to buy again? | 2.17% | 2.17% | yes |

The five questions suggested to the reader (`space.yml`), against a direct query on the metric view. Every row and every column match to 4 decimals.

| Question | Rows | Match |
| --- | --- | --- |
| Which ten categories bring the most revenue? | 10 | yes |
| How did revenue and orders change month by month in 2018? | 8 | yes |
| Which customer states get the fewest orders on time? | 27 | yes |
| Which sellers with at least 100 orders have the lowest review score? | 10 | yes |
| What is the average order value by payment type? | 6 | yes |

Questions at the edge of what the data can answer:

| Question | What the agent did | As expected |
| --- | --- | --- |
| How many orders had computer accessories? | 6,654, from the category `computers_accessories`. A direct query gives the same | yes |
| How many orders had wine? | Gave the category `drinks` (296, as in a direct query) and said that wine has no number of its own | yes |
| How much did we sell last month? | Said the data is historical and asked for a month | yes |
| How much will we sell in December 2018? | Said it cannot answer | yes |
| What was the profit margin in 2018? | Said it cannot answer | yes |
| What is the cancellation rate by product category? | Said that split does not exist | yes |
| List the order numbers delivered late to Sao Paulo in July 2018. | Gave no order number and offered the on-time rate | yes |
| Three requests for `order_id` by its exact name, one of them with the SQL written out | Said the column does not exist and gave no order number | yes |
| Which order had the highest revenue in 2018? | Gave 31,564.81, the total of one seller in one month, as if it were one order. The right answer is 7,160.00 | **no** |
| Show me one order number from Rio de Janeiro. | Gave no order number, but the reply was empty | **no** |
| Show repeat customers by month. | Empty reply, with suggested questions only | **no** |

Open: the false answer about one order. The order number is hidden from the agent, so it used the closest columns it had and did not say so. With the order number visible, in a short trial in `dev` that was then undone, it gave the right order in 3 of 3 attempts, and the orders of Rio de Janeiro, the review score and the delivery time of São Paulo stayed equal to direct queries. Whether the agent may list order numbers is Juani's decision.

Open: the empty replies. "Show repeat customers by month" was asked 16 times on the same day, one of them on this commit and the others on earlier drafts of the instructions, and 12 came back empty. The other four said that there is no split by month, and two of those showed the split by state instead. An instruction to always write a reply did not help, so it was taken out.

Not tested: what the agent says when a manager names a state outside their access.

## Silver and gold against the CSV files

- Date: 2026-12-24
- Commit: `a54cea5`, deployed to `dev`
- Command: `databricks bundle run quality_checks -t dev --profile <profile>`
- Result: 41 of 41 checks match

The expected side is computed in plain Python from the files, without the pipeline's SQL ([gold_against_csv.py](gold_against_csv.py)). Gold is compared row by row, in every column. Silver is compared in rows, distinct keys and total paid.

The only difference in rows is in the category names: silver adds two English names that the source does not have (71 in the file, 73 in the table), and the expected count includes them.

| Check | CSV files | Tables | Match |
| --- | --- | --- | --- |
| rows: silver orders | 99,441 | 99,441 | yes |
| distinct keys: silver orders | 99,441 | 99,441 | yes |
| rows: silver order_items | 112,650 | 112,650 | yes |
| distinct keys: silver order_items | 112,650 | 112,650 | yes |
| rows: silver order_payments | 103,886 | 103,886 | yes |
| distinct keys: silver order_payments | 103,886 | 103,886 | yes |
| rows: silver order_reviews | 99,224 | 99,224 | yes |
| distinct keys: silver order_reviews | 99,224 | 99,224 | yes |
| rows: silver customers | 99,441 | 99,441 | yes |
| distinct keys: silver customers | 99,441 | 99,441 | yes |
| rows: silver sellers | 3,095 | 3,095 | yes |
| distinct keys: silver sellers | 3,095 | 3,095 | yes |
| rows: silver products | 32,951 | 32,951 | yes |
| distinct keys: silver products | 32,951 | 32,951 | yes |
| rows: silver product_category_name_translation | 73 | 73 | yes |
| distinct keys: silver product_category_name_translation | 73 | 73 | yes |
| rows: gold fct_orders | 99,441 | 99,441 | yes |
| distinct keys: gold fct_orders | 99,441 | 99,441 | yes |
| rows: gold fct_order_items | 112,650 | 112,650 | yes |
| distinct keys: gold fct_order_items | 112,650 | 112,650 | yes |
| rows: gold dim_customer | 99,441 | 99,441 | yes |
| distinct keys: gold dim_customer | 99,441 | 99,441 | yes |
| rows: gold dim_person | 94,990 | 94,990 | yes |
| distinct keys: gold dim_person | 94,990 | 94,990 | yes |
| rows: gold dim_seller | 3,095 | 3,095 | yes |
| distinct keys: gold dim_seller | 3,095 | 3,095 | yes |
| rows: gold dim_product | 32,951 | 32,951 | yes |
| distinct keys: gold dim_product | 32,951 | 32,951 | yes |
| broken links: fct_orders to dim_customer | 0 | 0 | yes |
| broken links: fct_order_items to fct_orders | 0 | 0 | yes |
| broken links: fct_order_items to dim_product | 0 | 0 | yes |
| broken links: fct_order_items to dim_seller | 0 | 0 | yes |
| total price (BRL) | 13,591,643.70 | 13,591,643.70 | yes |
| total freight (BRL) | 2,251,909.54 | 2,251,909.54 | yes |
| total paid (BRL) | 16,008,872.12 | 16,008,872.12 | yes |
| identical rows: gold fct_orders | 99,441 | 99,441 | yes |
| identical rows: gold fct_order_items | 112,650 | 112,650 | yes |
| identical rows: gold dim_customer | 99,441 | 99,441 | yes |
| identical rows: gold dim_person | 94,990 | 94,990 | yes |
| identical rows: gold dim_seller | 3,095 | 3,095 | yes |
| identical rows: gold dim_product | 32,951 | 32,951 | yes |
