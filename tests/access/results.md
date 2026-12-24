# Access results

Evidence for decision 0017: what each role sees in gold.

- Date: 2026-12-24
- Commit: `adfe1fe`, deployed to `dev`
- Command: `databricks bundle run access_checks -t dev --profile <profile>`
- Result: 42 of 42 checks match

[access_rules.py](access_rules.py) gives the person who runs it one role after another and reads the gold tables each time. The expected side is what the technical role sees, already compared with the CSV files in [the reconciliation results](../reconciliation/results.md).

Not covered yet: a second login, which is the only way to prove that the filter follows the reader and not the owner; and the same questions through a metric view and the Genie Agent, which do not exist yet.

| Check | Expected | Actual | Match |
| --- | --- | --- | --- |
| technical: original codes seen | 393,313 | 393,313 | yes |
| board: rows of fct_orders | 99,441 | 99,441 | yes |
| board: rows of fct_order_items | 112,650 | 112,650 | yes |
| board: rows of dim_customer | 99,441 | 99,441 | yes |
| board: rows of dim_person | 94,990 | 94,990 | yes |
| board: original codes seen | 0 | 0 | yes |
| board: different people counted through the mask | 96,096 | 96,096 | yes |
| board: orders that lose their customer through the mask | 0 | 0 | yes |
| manager of RJ: rows of fct_orders | 12,852 | 12,852 | yes |
| manager of RJ: rows of other states in fct_orders | 0 | 0 | yes |
| manager of RJ: rows of fct_order_items | 14,579 | 14,579 | yes |
| manager of RJ: rows of other states in fct_order_items | 0 | 0 | yes |
| manager of RJ: rows of dim_customer | 12,852 | 12,852 | yes |
| manager of RJ: rows of other states in dim_customer | 0 | 0 | yes |
| manager of RJ: rows of dim_person | 12,239 | 12,239 | yes |
| manager of RJ: rows of other states in dim_person | 0 | 0 | yes |
| manager of RJ: original codes seen | 0 | 0 | yes |
| manager of RJ: orders that lose their customer through the mask | 0 | 0 | yes |
| manager of RJ: different people counted through the mask | 12,384 | 12,384 | yes |
| manager of RJ: repeat customers of RJ, against the Board | 302 | 302 | yes |
| manager of RJ: customers of RJ, against the Board | 12,239 | 12,239 | yes |
| manager of RJ and SP: rows of fct_orders | 54,598 | 54,598 | yes |
| manager of RJ and SP: rows of other states in fct_orders | 0 | 0 | yes |
| manager of RJ and SP: rows of fct_order_items | 62,028 | 62,028 | yes |
| manager of RJ and SP: rows of other states in fct_order_items | 0 | 0 | yes |
| manager of RJ and SP: rows of dim_customer | 54,598 | 54,598 | yes |
| manager of RJ and SP: rows of other states in dim_customer | 0 | 0 | yes |
| manager of RJ and SP: rows of dim_person | 51,982 | 51,982 | yes |
| manager of RJ and SP: rows of other states in dim_person | 0 | 0 | yes |
| manager of RJ and SP: original codes seen | 0 | 0 | yes |
| manager of RJ and SP: orders that lose their customer through the mask | 0 | 0 | yes |
| manager of RJ and SP: repeat customers of RJ, against the Board | 302 | 302 | yes |
| manager of RJ and SP: customers of RJ, against the Board | 12,239 | 12,239 | yes |
| not in the list: rows of fct_orders | 0 | 0 | yes |
| not in the list: rows of fct_order_items | 0 | 0 | yes |
| not in the list: rows of dim_customer | 0 | 0 | yes |
| not in the list: rows of dim_person | 0 | 0 | yes |
| typing mistakes refused by the list | 3 | 3 | yes |
| access put back as it was | 1 | 1 | yes |
| postal code, city or review text of a customer in silver and gold | 0 | 0 | yes |
| permissions to read below the metric views, given to others | 0 | 0 | yes |
| permissions on the access schema and its functions, given to others | 0 | 0 | yes |
