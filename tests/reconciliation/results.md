# Reconciliation results

Evidence for gate G1. Amounts in Brazilian reais (BRL).

## Silver and gold against the CSV files

- Date: 2026-12-24
- Commit: `8532361`, deployed to `dev`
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
