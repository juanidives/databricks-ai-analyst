# Reconciliation results

Evidence for gate G1. Amounts in Brazilian reais (BRL).

## Silver and gold against the CSV files

- Date: 2026-12-23
- Commit: `e901674`, deployed to `dev`
- Command: `databricks bundle run quality_checks -t dev --profile <profile>`
- Result: 49 of 49 checks match

The expected side is computed in plain Python from the files, without the pipeline's SQL ([gold_against_csv.py](gold_against_csv.py)). No row was dropped or changed on the way to gold. The only difference in rows is in the category names: silver adds two English names that the source does not have (71 in the file, 73 in the table).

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
| categories with sold items | 74 | 74 | yes |
| categories with a different total price | 0 | 0 | yes |
| orders by payment type: boleto | 19,784 | 19,784 | yes |
| orders by payment type: credit_card | 74,935 | 74,935 | yes |
| orders by payment type: debit_card | 1,527 | 1,527 | yes |
| orders by payment type: not_defined | 3 | 3 | yes |
| orders by payment type: unknown | 1 | 1 | yes |
| orders by payment type: voucher | 3,191 | 3,191 | yes |
| orders by review score: 1 | 11,363 | 11,363 | yes |
| orders by review score: 2 | 3,131 | 3,131 | yes |
| orders by review score: 3 | 8,133 | 8,133 | yes |
| orders by review score: 4 | 19,038 | 19,038 | yes |
| orders by review score: 5 | 57,008 | 57,008 | yes |
| orders with a delivery date | 96,476 | 96,476 | yes |
| seconds from purchase to delivery, all orders | 104,683,394,605 | 104,683,394,605 | yes |
| days after the promise, all orders (negative is early) | -1,145,834 | -1,145,834 | yes |
