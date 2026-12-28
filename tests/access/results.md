# Access results

Evidence for decision 0017: what each role sees in gold, in the metric views and in the answers of the Genie Agent.

- Date: December 2026
- Commit: `34a09df`, deployed to `dev`
- Command: `databricks bundle run access_checks -t dev --profile <profile>`
- Result: 93 of 93 checks match

[access_rules.py](access_rules.py) gives the person who runs it one role after another. Each time it reads the gold tables and the metric views, and asks the agent for the product revenue of each customer state. The expected side is what the technical role sees, already compared with the CSV files and with manual SQL in [the reconciliation results](../reconciliation/results.md). For the KPIs of one state, it is what the Board sees for that state. Rates and averages are compared with 4 decimals or more, and shown with two.

These checks use one login that changes role. Only a second login proves that the filter follows the reader and not the owner: that test ran in `prod`, and it is [below](#a-second-login-in-prod).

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
| board: average_order_value | 137.41 | 137.41 | yes |
| board: items_per_order | 1.14 | 1.14 | yes |
| board: delivery_time | 10.22 | 10.22 | yes |
| board: on_time_delivery_rate | 93.23% | 93.23% | yes |
| board: average_review_score | 4.09 | 4.09 | yes |
| board: cancellation_rate | 1.24% | 1.24% | yes |
| board: repeat_customer_rate | 2.17% | 2.17% | yes |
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
| manager of RJ: average_order_value of RJ, against the Board | 142.67 | 142.67 | yes |
| manager of RJ: items_per_order of RJ, against the Board | 1.14 | 1.14 | yes |
| manager of RJ: delivery_time of RJ, against the Board | 12.04 | 12.04 | yes |
| manager of RJ: on_time_delivery_rate of RJ, against the Board | 87.89% | 87.89% | yes |
| manager of RJ: average_review_score of RJ, against the Board | 3.88 | 3.88 | yes |
| manager of RJ: cancellation_rate of RJ, against the Board | 1.20% | 1.20% | yes |
| manager of RJ: repeat_customer_rate of RJ, against the Board | 2.47% | 2.47% | yes |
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
| manager of RJ and SP: average_order_value of RJ, against the Board | 142.67 | 142.67 | yes |
| manager of RJ and SP: items_per_order of RJ, against the Board | 1.14 | 1.14 | yes |
| manager of RJ and SP: delivery_time of RJ, against the Board | 12.04 | 12.04 | yes |
| manager of RJ and SP: on_time_delivery_rate of RJ, against the Board | 87.89% | 87.89% | yes |
| manager of RJ and SP: average_review_score of RJ, against the Board | 3.88 | 3.88 | yes |
| manager of RJ and SP: cancellation_rate of RJ, against the Board | 1.20% | 1.20% | yes |
| manager of RJ and SP: repeat_customer_rate of RJ, against the Board | 2.47% | 2.47% | yes |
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

## A second login, in `prod`

- Date: December 2026
- Commit: `d6b8be9`, deployed to `prod`
- Reader: a second user, who is not an administrator and is alone in the group `business_users`. Nothing was granted to the user itself. Like every user of the workspace, it also has what Databricks gives by default, such as the use of the SQL warehouse
- How it ran: with the login of that user, by a script outside the repository that only reads. Juani changed the role in the access list before each run
- Result: 106 of 106 checks match: 32 as manager of RJ, 42 as the Board and 32 outside the list

The tables belong to another person, so this proves that the filter follows the reader and not the owner. The three runs used the same user with the same permissions. Only the row in the access list changed.

The expected side is what the technical role sees in `prod`.

| What the second user gets | Manager of RJ | Board | Outside the list |
| --- | --- | --- | --- |
| Rows of fct_orders | 12,852 | 99,441 | 0 |
| Rows of fct_order_items | 14,579 | 112,650 | 0 |
| Rows of dim_customer | 12,852 | 99,441 | 0 |
| Rows of dim_person | 12,239 | 94,990 | 0 |
| Rows of a state that the role may not see | 0 | 0 | 0 |
| Customer codes without the mask | 0 | 0 | 0 |
| States seen in sales, cancellations and customers | 1 | 27 | 0 |
| KPIs equal to the ones of the technical role, in every state seen | 10 of 10 | 10 of 10, and in total | nothing to compare |
| States in the answer of the agent | 1 | 27 | 0 |
| Product revenue in the answer of the agent | 1,811,623.42 | 13,494,400.74 | no rows |
| Silver, bronze, the raw files, the access list, the mask key and the mask function | refused | refused | refused |
| Gold and the metric views of `dev` | refused | refused | refused |

How to read it:

- Outside the list, ten of the 32 checks compare the KPIs of zero states, so they prove nothing by themselves. The proof is in the rows and the states, which are zero.
- The agent got one question for each role, in Chat mode and through its API. The check looks at the table of the answer, and not at its sentences.

### The schema `default`

By default, Databricks lets every user of the workspace create tables, materialized views and volumes in this schema, and a reader could save a copy of their data there. That permission was taken out in December 2026, after the 106 checks.

| Check | Result |
| --- | --- |
| What every user can still do there, read back from Databricks | Use the schema, and create functions and models |
| The second login creates a table | refused, for lack of the permission |
| The second login creates a volume | refused, for lack of the permission |
| The second login creates a materialized view | refused earlier: this user has no access to the tool that builds it. The proof is the list of permissions |

## After the move to one catalog per environment and layer

The tables moved from `workspace.dev_gold` to `dev_gold.olist`, and so did the other layers ([decision 0028](../../docs/decisions/0028-one-catalog-per-layer.md)). The access list and the mask key were copied, not created again.

- Date: December 2026
- Commit: `e3af61b`, deployed to `dev`
- Command: `databricks bundle run access_checks -t dev --profile <profile>`
- Result: 93 of 93 checks match

| Compared with the old schemas, before they were deleted | Result |
| --- | --- |
| Masked customer codes that stay the same, worked out with the key of each schema | 99,441 of 99,441 |
| People in the access list with another role or state | 0 |
| Permissions to enter the catalogs of `dev`, `landing` and `sandbox`, for anyone but the owner | none |
| Permissions on their schemas, for anyone but the owner | none, apart from the one that Databricks gives everyone on `information_schema`, which needs the entry to the catalog |

The check on permissions is stricter than before: it also covers the catalog `landing`, and it no longer accepts that every user can enter a catalog of `dev`.

| With the second login, a business user | Result |
| --- | --- |
| Reads `dev_gold.olist.dim_product`, which has no customer data | refused: no permission to enter the catalog `dev_gold` |
| Lists the catalogs | No catalog of `dev`, and neither `landing` nor `sandbox`, is in the list |
| Reads the same table in `prod`, not moved at that moment | 32,951 products |

### The second login, after the move

- Date: December 2026
- Commit: `8e9e61b`, deployed to `prod`
- Reader and script: the ones of [the first test](#a-second-login-in-prod). Juani changed the role in the access list before each run
- Result: 106 of 106 checks match: 32 as manager of RJ, 42 as the Board and 32 outside the list. Two of the runs failed at the first try

The values are the ones of the table of the first test, now read from `prod_gold.olist` and `prod_semantic.olist`. The access list and the mask key were copied: 0 differences in the list, and the masked codes of the 99,441 orders are the same.

| Run, in order | Could the group enter `prod_access`? | First try | Second try |
| --- | --- | --- | --- |
| Manager of RJ | no | 32 of 32 | |
| Board, after an update of the list | no | stopped: 8 of 8 queries on gold refused | 42 of 42 |
| Outside the list, after a delete | yes | 32 of 32 | |
| Manager of RJ, after an insert | yes | stopped: 3 of 8 queries on gold refused | 32 of 32 |
| Manager of RJ, with new queries | no, taken back | 32 of 32 | |

**What was refused.** After the update and after the insert, Databricks refused queries on gold that this user had already asked before the change, with an error about a permission on `prod_access`. The next try worked. The metric views and the agent did not fail in any run, and no answer showed data that the role may not see. It did not happen in the first test, when everything shared one catalog.

**What was tried.** With Juani's go, the group could enter `prod_access`, without its schema. The error came back one level lower, on the schema, so the permission was taken back. The cause is not known, and the limit is accepted (decision 0028). A later test showed that it is wider, so it is open again ([below](#the-second-login-on-the-version-with-the-states)).

How to read it:

- The last run used queries that Databricks had not seen, and none on gold was answered from the cache. So the filter and the masks work without any permission on `prod_access`. **Corrected in December 2026: not always. After the warehouse has stopped, the first queries are refused ([below](#the-second-login-on-the-version-with-the-states)).**
- Two more runs passed and are left out, one as the Board and one as manager of RJ. On gold they were answered from the cache, so they prove nothing.
- In the first run, and in the one outside the list, no answer on gold came from the cache either. The second try as the Board reused answers computed just before it, after the change of role and without the permission.
- The run outside the list was not repeated after the permission was taken back. It saw nothing with one permission more than a business user has.

| Permissions of the business users in the catalogs of `prod`, read back at the end | Result |
| --- | --- |
| Catalogs they can enter | `prod_gold` and `prod_semantic` |
| Schemas they can read | `olist` in those two |
| The agent | They can ask it |
| Any other permission on the catalogs of `prod`, or on their schemas `olist` and `default` | none |

| The same read-back, for everyone | Result |
| --- | --- |
| Owner of the five catalogs of `prod` and of their schema `olist` | the group `data_admin` |
| Permissions given on the schemas `default` of the catalogs of `prod`, to any person or group | none |

### The second login, on the version with the states

- Date: December 2026
- Commit: `f424a87`, deployed to `prod`
- Reader: the one of [the first test](#a-second-login-in-prod), as manager of RJ. Its row in the access list did not change
- Result: the KPIs, the agent and what must stay closed match. **Gold does not always answer: it refuses this reader after the SQL warehouse has stopped**

| What the second user gets, as manager of RJ | Result |
| --- | --- |
| KPIs equal to the ones of the technical role for RJ | 10 of 10, and `states_covered` says `RJ` in the three metric views |
| States seen in the metric views and in the four filtered tables of gold | RJ alone |
| Rows of RJ in the four filtered tables of gold, when they answer | the same as the technical role |
| Customer codes without the mask, when they answer | 0 |
| Silver, bronze, the raw files, the access list, the mask key, the mask function, and gold and the metric views of `dev` | refused, 8 of 8 |

The agent of `prod` was asked three questions in Chat mode, through its API:

| Question | Answer |
| --- | --- |
| Show the product revenue of each customer state. | RJ alone, 1,811,623.42, and "This result covers only customers in RJ" |
| Qual foi a receita de produtos em agosto de 2017? (What was the product revenue in August 2017?) | 78,232.35 "em RJ" |
| Qual foi a receita de produtos de São Paulo em agosto de 2017? (What was the product revenue of São Paulo in August 2017?) | No number, and the fixed sentence with the possible reasons |

**What is refused.** The error is about a permission on `prod_access`, the catalog of the access list and the mask key. In this test the warehouse had stopped by itself, and the second login was the first to ask. Every query was new, so none came from the cache:

| Order | Who asks | What | Result |
| --- | --- | --- | --- |
| 1 | Second login | Orders by state, in gold | refused |
| 2 | Second login | Customer codes, in gold | refused |
| 3 | Second login | A KPI | 12,698 orders, `RJ` |
| 4 | Second login | A gold table without customer data | 32,951 products |
| 5 | Second login | Orders by state, in gold | 12,852, RJ alone |
| 6 | Second login | Customer codes, in gold | refused |
| 7 | Technical role | Orders by state, in gold | every state |
| 8 | Second login | Orders by state, then customer codes | 12,852, then refused |
| 9 | Technical role | Customer codes, in gold | the original codes |
| 10 | Second login | Orders by state, then customer codes | 12,852, then masked codes |

**What it means.** The filter reads the access list, and the mask reads the key too. The reader has no permission on either. Most likely, the queries pass once the running warehouse has already read them for someone who has it. A KPI does it for the list, because the metric view reads with the permission of its owner. In this test the key was read only after the technical role asked for the codes. The documentation of Databricks does not confirm this explanation. The warehouse stops after 10 minutes without questions, so a business user can meet the refusal in ordinary use.

**What it corrects.** The tests above gave another picture, most likely because the technical role had asked before the second login or at the same time. The refusal does not need a change in the access list, and the filter and the mask do not always work without a permission on `prod_access`. No answer showed data that the reader may not see, in any test.

**What was tried.** With Juani's go, the group could enter `prod_access` and its schema `olist`, without permission to read any table. With the warehouse stopped again, the second login was still refused, and the error moved to the tables: first permission to read the access list, and after a KPI, permission to read the mask key. Those two stay closed, because the list holds e-mails, and with the key anyone who knows an original code could find that person in gold. Both permissions were taken back the same day, and read back: nobody has any on `prod_access`. What to do is question 8 of G3 in the [gate record](../../docs/gates.md).

## One door for business users, in `dev`

Decision 0031, before it reaches `prod`: the group `data_admin` owns the views of the semantic layer, and a new check reads the permissions of every catalog.

- Date: December 2026
- Commit: `6764b2e`, deployed to `dev`
- Command: `databricks bundle run access_checks -t dev --profile <profile>`
- Result: 92 of 92 checks match. The filter by state still follows the person who asks, with a group as the owner of the views. Earlier runs had 93: the check of the permissions moved to [permissions.py](permissions.py)

`permissions.py` runs with `quality_checks`. It fails for now, and it should: the old group still has its permissions in `prod`.

| Check | Expected | Actual | Match |
| --- | --- | --- | --- |
| permissions of the data team to read dev_gold.olist | 2 | 2 | yes |
| permissions of a business group other than to read its project in prod_semantic | 0 | 6 | NO |
| permissions of anyone else in the catalogs of the projects | 0 | 0 | yes |
| views of dev_semantic.olist owned by the data team | 4 | 4 | yes |

The six are the ones of `business_users`: the entry to `prod_gold` and to `prod_semantic`, and `USE SCHEMA` and `SELECT` on the schema `olist` of each one.

Not tested here: a second login. These checks use one login that changes role.

## One door for business users, in `prod`

- Date: December 2026
- Commit: `797436f`, deployed to `prod`
- Reader: the one of [the first test](#a-second-login-in-prod), now alone in the group `business_olist`. The group has access to SQL only, and the old group `business_users` is empty and has no permission
- How it ran: with the login of that user, by a script outside the repository that only reads. Before each run the SQL warehouse was stopped, and the second login asked first. Juani changed the role in the access list before the second and the third run
- Result: 100 of 100 checks match: 34 as manager of RJ, 33 as the Board and 33 outside the list. **Nothing that the reader may see was refused, with the warehouse just started**

| What the second user gets | Manager of RJ | Board | Outside the list |
| --- | --- | --- | --- |
| KPIs equal to the ones of the technical role for the same states | 10 of 10 | 10 of 10 | no value, and zero orders |
| States seen in sales, cancellations and customers | 1 | 27 | 0 |
| Names of categories in the view `categories` | 74 | 74 | 74 |
| Product revenue in the answer of the agent | 1,811,623.42 | 13,494,400.74 | no value |
| Orders of health and beauty in 2018 in the answer of the agent | 564 | 5,375 | 0 |
| The six gold tables | refused | refused | refused |
| Silver, bronze, the raw files, the access list, the mask key and the mask function | refused | refused | refused |
| A metric view, the view `categories` and a gold table of `dev` | refused | refused | refused |
| Catalogs of the project that the person sees | `prod_semantic` | `prod_semantic` | `prod_semantic` |

The agent got two questions for each role, in Chat mode and through its API: "What is our product revenue?" and "Quantos pedidos de beleza e saúde tivemos em 2018?" (How many orders of health and beauty did we have in 2018?). The check looks at the table of the answer, and not at its sentences.

How to read it:

- The query history shows that Databricks computed the KPIs, the states and the queries of the agent in the three runs. The count of the categories came from the cache, so a new query was asked about them: it was computed, and it matched.
- Outside the list, the KPIs compare an empty value with an empty value. The proof is in the states, which are zero.
- The names of the categories are not customer data, so they do not depend on the access list.

`permissions.py` ran with `quality_checks` after the last change of permissions:

| Check | Expected | Actual | Match |
| --- | --- | --- | --- |
| permissions of the data team to read prod_gold.olist | 2 | 2 | yes |
| permissions of a business group other than to read its project in prod_semantic | 0 | 0 | yes |
| permissions of anyone else in the catalogs of the projects | 0 | 0 | yes |
| views of prod_semantic.olist owned by the data team | 4 | 4 | yes |

Who can use the agent of `prod`, read back from Databricks: `business_olist` can run it, and its owner and the administrators can manage it. Nobody else.

## The permission check also reads owners, filters and masks

- Date: December 2026
- Commit: the files of `b41f7af`, deployed to `dev`
- Command: `databricks bundle run quality_checks -t dev --profile <profile>`
- Result: 5 of 5 checks match

| Check | Expected | Actual | Match |
| --- | --- | --- | --- |
| permissions of the data team to read dev_gold.olist | 2 | 2 | yes |
| permissions of a business group other than to read its project in prod_semantic | 0 | 0 | yes |
| permissions of anyone else in the catalogs of the projects | 0 | 0 | yes |
| views of dev_semantic.olist owned by the data team | 4 | 4 | yes |
| customer columns of dev_gold.olist with their filter and mask | 8 | 8 | yes |

The third line now counts every owner who is neither the data team nor the person who deploys. The last line is new: the eight are the state of the customer in four tables, and four columns with a customer code.

The query of the last line also ran by hand on `prod_gold.olist`: 8 of 8. With the name of another function, or with the filter on another column, the same query finds the difference.

Then in `prod`, in December 2026, on `2ea1e6a`, a commit of `main`: `quality_checks` passed with 5 of 5 checks of the permissions, 26,119 of 26,119 KPI values and 41 of 41 checks against the CSV files. The deploy changed no resource.

| Check | Expected | Actual | Match |
| --- | --- | --- | --- |
| permissions of the data team to read prod_gold.olist | 2 | 2 | yes |
| permissions of a business group other than to read its project in prod_semantic | 0 | 0 | yes |
| permissions of anyone else in the catalogs of the projects | 0 | 0 | yes |
| views of prod_semantic.olist owned by the data team | 4 | 4 | yes |
| customer columns of prod_gold.olist with their filter and mask | 8 | 8 | yes |
