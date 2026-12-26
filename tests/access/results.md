# Access results

Evidence for decision 0017: what each role sees in gold, in the metric views and in the answers of the Genie Agent.

- Date: December 2026
- Commit: `4dcf349`, deployed to `dev`
- Command: `databricks bundle run access_checks -t dev --profile <profile>`
- Result: 93 of 93 checks match

[access_rules.py](access_rules.py) gives the person who runs it one role after another. Each time it reads the gold tables and the metric views, and asks the agent for the product revenue of each customer state. The expected side is what the technical role sees, already compared with the CSV files and with manual SQL in [the reconciliation results](../reconciliation/results.md). For the KPIs of one state, it is what the Board sees for that state.

Not covered yet: a second login, which is the only way to prove that the filter follows the reader and not the owner.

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
| board: product_revenue | 13,494,400.74 | 13,494,400.74 | yes |
| board: freight_revenue | 2,241,126.29 | 2,241,126.29 | yes |
| board: orders | 98,207 | 98,207 | yes |
| board: average_order_value | 137.40772796236520818272 | 137.40772796236520818272 | yes |
| board: items_per_order | 1.1415 | 1.1415 | yes |
| board: delivery_time | 10.2175 | 10.2175 | yes |
| board: on_time_delivery_rate | 0.9323 | 0.9323 | yes |
| board: average_review_score | 4.0864 | 4.0864 | yes |
| board: cancellation_rate | 0.0124 | 0.0124 | yes |
| board: repeat_customer_rate | 0.0217 | 0.0217 | yes |
| board: states in the answer of the agent | 27 | 27 | yes |
| board: product revenue in the answer of the agent | 13,494,400.74 | 13,494,400.74 | yes |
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
| manager of RJ: different people of RJ counted through the mask | 12,384 | 12,384 | yes |
| manager of RJ: repeat customers of RJ, against the Board | 302 | 302 | yes |
| manager of RJ: customers of RJ, against the Board | 12,239 | 12,239 | yes |
| manager of RJ: states seen in sales | 1 | 1 | yes |
| manager of RJ: states seen in cancellations | 1 | 1 | yes |
| manager of RJ: states seen in customers | 1 | 1 | yes |
| manager of RJ: states in the answer of the agent | 1 | 1 | yes |
| manager of RJ: product revenue in the answer of the agent | 1,811,623.42 | 1,811,623.42 | yes |
| manager of RJ: product_revenue of RJ, against the Board | 1,811,623.42 | 1,811,623.42 | yes |
| manager of RJ: freight_revenue of RJ, against the Board | 304,044.14 | 304,044.14 | yes |
| manager of RJ: orders of RJ, against the Board | 12,698 | 12,698 | yes |
| manager of RJ: average_order_value of RJ, against the Board | 142.66998109938573003623 | 142.66998109938573003623 | yes |
| manager of RJ: items_per_order of RJ, against the Board | 1.1426 | 1.1426 | yes |
| manager of RJ: delivery_time of RJ, against the Board | 12.0416 | 12.0416 | yes |
| manager of RJ: on_time_delivery_rate of RJ, against the Board | 0.8789 | 0.8789 | yes |
| manager of RJ: average_review_score of RJ, against the Board | 3.8774 | 3.8774 | yes |
| manager of RJ: cancellation_rate of RJ, against the Board | 0.012 | 0.012 | yes |
| manager of RJ: repeat_customer_rate of RJ, against the Board | 0.0247 | 0.0247 | yes |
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
| manager of RJ and SP: different people of RJ counted through the mask | 12,384 | 12,384 | yes |
| manager of RJ and SP: repeat customers of RJ, against the Board | 302 | 302 | yes |
| manager of RJ and SP: customers of RJ, against the Board | 12,239 | 12,239 | yes |
| manager of RJ and SP: states seen in sales | 2 | 2 | yes |
| manager of RJ and SP: states seen in cancellations | 2 | 2 | yes |
| manager of RJ and SP: states seen in customers | 2 | 2 | yes |
| manager of RJ and SP: states in the answer of the agent | 2 | 2 | yes |
| manager of RJ and SP: product revenue in the answer of the agent | 6,975,490.64 | 6,975,490.64 | yes |
| manager of RJ and SP: product_revenue of RJ, against the Board | 1,811,623.42 | 1,811,623.42 | yes |
| manager of RJ and SP: freight_revenue of RJ, against the Board | 304,044.14 | 304,044.14 | yes |
| manager of RJ and SP: orders of RJ, against the Board | 12,698 | 12,698 | yes |
| manager of RJ and SP: average_order_value of RJ, against the Board | 142.66998109938573003623 | 142.66998109938573003623 | yes |
| manager of RJ and SP: items_per_order of RJ, against the Board | 1.1426 | 1.1426 | yes |
| manager of RJ and SP: delivery_time of RJ, against the Board | 12.0416 | 12.0416 | yes |
| manager of RJ and SP: on_time_delivery_rate of RJ, against the Board | 0.8789 | 0.8789 | yes |
| manager of RJ and SP: average_review_score of RJ, against the Board | 3.8774 | 3.8774 | yes |
| manager of RJ and SP: cancellation_rate of RJ, against the Board | 0.012 | 0.012 | yes |
| manager of RJ and SP: repeat_customer_rate of RJ, against the Board | 0.0247 | 0.0247 | yes |
| not in the list: rows of fct_orders | 0 | 0 | yes |
| not in the list: rows of fct_order_items | 0 | 0 | yes |
| not in the list: rows of dim_customer | 0 | 0 | yes |
| not in the list: rows of dim_person | 0 | 0 | yes |
| not in the list: states seen in sales | 0 | 0 | yes |
| not in the list: states seen in cancellations | 0 | 0 | yes |
| not in the list: states seen in customers | 0 | 0 | yes |
| not in the list: states in the answer of the agent | 0 | 0 | yes |
| not in the list: KPIs with a value, apart from zero orders | 0 | 0 | yes |
| typing mistakes refused by the list | 3 | 3 | yes |
| access put back as it was | 1 | 1 | yes |
| postal code, city or review text of a customer in silver and gold | 0 | 0 | yes |
| data sources of the agent other than the metric views and the category names | 0 | 0 | yes |
| columns of the metric views looked at in the agent | 21 | 21 | yes |
| sample values the agent shares from data filtered by state | 0 | 0 | yes |
| permissions in dev given to anyone else | 0 | 0 | yes |
| permissions on the agent given to anyone else than its owner and the administrators | 0 | 0 | yes |
