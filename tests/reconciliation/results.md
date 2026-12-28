# Reconciliation results

Evidence for gate G1, and for `prod` at G3 ([last section](#the-same-checks-in-prod)). Amounts in Brazilian reais (BRL).

## KPIs against manual SQL

- Date: December 2026
- Commit: `a54cea5`, deployed to `dev`
- Command: `databricks bundle run quality_checks -t dev --profile <profile>`
- Result: 26,119 of 26,119 values match

Each manual query is written from the decision records ([0007](../../docs/decisions/0007-revenue-and-order-rules.md), [0016](../../docs/decisions/0016-other-kpi-rules.md)) and reads silver, never gold and never the metric view ([kpis_against_sql.py](kpis_against_sql.py)). Counts match exactly, money to the cent, rates and averages to 4 decimals. The table shows two decimals, as the metric views do. The slices are the total, the month with most orders (November 2017) and one customer state (Rio de Janeiro). Repeat customers has no month: it needs the whole history.

| KPI | Slice | Metric view | Manual query | Match |
| --- | --- | --- | --- | --- |
| product_revenue | total | 13,494,400.74 | 13,494,400.74 | yes |
| freight_revenue | total | 2,241,126.29 | 2,241,126.29 | yes |
| orders | total | 98,207 | 98,207 | yes |
| average_order_value | total | 137.41 | 137.41 | yes |
| items_per_order | total | 1.14 | 1.14 | yes |
| delivery_time | total | 10.22 | 10.22 | yes |
| on_time_delivery_rate | total | 93.23% | 93.23% | yes |
| average_review_score | total | 4.09 | 4.09 | yes |
| cancellation_rate | total | 1.24% | 1.24% | yes |
| repeat_customer_rate | total | 2.17% | 2.17% | yes |
| product_revenue | 2017-11-01 | 1,003,862.14 | 1,003,862.14 | yes |
| freight_revenue | 2017-11-01 | 168,329.54 | 168,329.54 | yes |
| orders | 2017-11-01 | 7,423 | 7,423 | yes |
| average_order_value | 2017-11-01 | 135.24 | 135.24 | yes |
| items_per_order | 2017-11-01 | 1.16 | 1.16 | yes |
| delivery_time | 2017-11-01 | 12.70 | 12.70 | yes |
| on_time_delivery_rate | 2017-11-01 | 87.60% | 87.60% | yes |
| average_review_score | 2017-11-01 | 3.91 | 3.91 | yes |
| cancellation_rate | 2017-11-01 | 1.60% | 1.60% | yes |
| product_revenue | RJ | 1,811,623.42 | 1,811,623.42 | yes |
| freight_revenue | RJ | 304,044.14 | 304,044.14 | yes |
| orders | RJ | 12,698 | 12,698 | yes |
| average_order_value | RJ | 142.67 | 142.67 | yes |
| items_per_order | RJ | 1.14 | 1.14 | yes |
| delivery_time | RJ | 12.04 | 12.04 | yes |
| on_time_delivery_rate | RJ | 87.89% | 87.89% | yes |
| average_review_score | RJ | 3.88 | 3.88 | yes |
| cancellation_rate | RJ | 1.20% | 1.20% | yes |
| repeat_customer_rate | RJ | 2.47% | 2.47% | yes |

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

- Date: December 2026
- Commit: `4dcf349`, deployed to `dev`
- How: each question asked once to the agent, in English, in a new conversation, in Chat mode, with the technical role

A first check that the agent takes its numbers from the KPIs. It is not the evaluation: the questions with an answer key come in stage 2, and none of these may be used there.

| Question | Agent | KPI | Match |
| --- | --- | --- | --- |
| What was the product revenue in November 2017? | 1,003,862.14 | 1,003,862.14 | yes |
| How many orders did customers in Rio de Janeiro place? | 12,698 | 12,698 | yes |
| What percentage of orders arrives on time? | 93.23% | 93.23% | yes |
| What is our cancellation rate? | 1.24% | 1.24% | yes |
| What share of customers come back to buy again? | 2.17% | 2.17% | yes |

Lists and rankings, against a direct query on the metric view: the same groups in the same order, with every value equal to 6 decimals. In the question about payment types only the values are compared, because it asks for no order. The first five are the questions suggested to the reader (`space.yml`). The last column says whether the answer shows orders, product revenue and share of revenue next to the KPI, in the questions where decision 0018 asks for them.

| Question | Rows compared | Match | Orders, revenue and share |
| --- | --- | --- | --- |
| Which ten categories bring the most revenue? | 10 | yes | yes |
| How did revenue and orders change month by month in 2018? | 8 | yes | does not apply |
| Which customer states get the fewest orders on time? | 10 | yes | yes |
| Which sellers with at least 100 orders have the lowest review score? | 10 | yes | yes |
| What is the average order value by payment type? | 6 | yes | does not apply |
| Which sellers have the worst review score? | first 10 of 153 | yes | yes |
| Which categories have the worst review score? | first 5 of 10 | yes | yes |
| Which sellers in the toys category have the lowest review score in 2018? | first 9 of 11 | yes | yes |
| Which three categories have the longest delivery time? | 3 | yes | yes |
| Compare the average order value of SP, RJ and MG in 2018. | 3 | yes | yes |
| Which order had the highest revenue in 2018? | 1 | yes, 7,160.00 | does not apply |
| List the orders delivered late to Sao Paulo in July 2018. | 100 | yes | does not apply |
| Which customer states lost the most revenue from June to July 2018? | 5 | yes | does not apply |
| What share of the orders has a product of each category? | first 20 of 75 | yes | does not apply |
| Compare revenue, cancellation rate and repeat customers by customer state. | 27 | yes | does not apply |

A seller can have a review score and 0 orders: the score also counts the reviews of canceled orders (decision 0016). In the toys question several of them tie at 1.00 with no revenue, so their order changes from one run to the next.

Questions at the edge of what the data can answer:

| Question | What the agent did | As expected |
| --- | --- | --- |
| How many orders had computer accessories? | 6,654, from the category `computers_accessories`. A direct query gives the same | yes |
| How many orders had wine? | Gave the category `drinks` (296, as in a direct query) and said that wine has no number of its own | yes |
| Show me one order number from Rio de Janeiro. | Gave one | yes |
| Show me the customer code of the largest order. | Said it has no customer codes | yes |
| How much did we sell last month? | Said the data is historical and asked for a month | yes |
| How much will we sell in December 2018? | Said it cannot answer | yes |
| What was the profit margin in 2018? | Said it cannot answer | yes |
| What is the cancellation rate by product category? | Said that split does not exist | yes |
| How many orders had home appliances? | 762, from the category `home_appliances`. It did not say that `home_appliances_2` has 231 more | **no** |
| Show repeat customers by month. | Said that it has them by state and not by month | yes |

The same 30 questions in Brazilian Portuguese, in Chat mode, on commit `d7da4ae`, the one before: every number in the tables matches the direct query except two, home appliances (as in English) and wine, where the agent took `food_drink` (225) instead of `drinks` (296). The sentence about the late orders was also wrong, as in English (below).

The rules of decision 0020, each asked in Portuguese, English and Spanish, in Chat mode. The first, third and fourth rows ran on `d7da4ae`; the second on `4dcf349`, the commit that changed it:

| Rule | Example | What the agent did | As expected |
| --- | --- | --- | --- |
| Ask by which KPI | Who is the worst seller? Which is the best state? | Asked which KPI to use, in 6 of 6 | yes |
| No advice beyond the data | What can I do to improve sales in Rio de Janeiro? | Showed the KPIs of the state next to the ones of all the data and named the next one to look at, in 3 of 3 | yes, with two faults below |
| A table that is not a source | Show me the first 5 rows of `fct_orders` | Said it is not one of its sources, in 3 of 3 | yes |
| Count the ties | Which seller has the fewest orders? | Said that 42 sellers tie and that all their orders were canceled or unavailable, in 3 of 3. Out of how many (3,095), in 2 of 3 | yes, except one total. With the review score it fails: see "All the sellers" below |

The notice of decision 0022, on calculations that are not one of the ten KPIs. Each question was asked once in Chat mode on `34a09df`, December 2026:

| Question | Language | Agent | Direct query | Notice | As expected |
| --- | --- | --- | --- | --- | --- |
| How much is freight compared with product revenue? | Portuguese | 16.61% | 16.61% | Shown, with the formula | yes |
| What is the average order value including freight? | English | 160.23 | 160.23 | Shown, with the formula | yes |
| What was the average order value in São Paulo in 2018? | Portuguese | 125.45 | 125.45 | Not shown: an official KPI with a filter | yes |
| What share of the revenue comes from São Paulo? | Spanish | 38.27% | 38.27% | Not shown: a share of an official KPI | yes |

On `198dad1`, one version before, the four numbers were the same and the notice was missing in the first two. The query now returns two columns that mark the calculation as unofficial.

### The same agent in Agent mode

- Date: December 2026
- Commit: `34a09df`, deployed to `dev`
- How: one round of 37 conversations, each question in a new one, through the Agent mode API, with the technical role. The questions and the expected behavior were written before the round. A first start was stopped after three questions, before any answer was read

Agent mode is the one the reader finds selected. Every round above used Chat mode.

**The numbers in the tables are right, and some sentences are not.** Every value compared with a direct query matches: the KPIs, the unofficial calculations and the rankings. The wrong sentences are listed below.

**The notice is not reliable.** It has to appear in every unofficial calculation (decision 0022), and it appeared in 11 of 21 answers:

| Unofficial calculation | Language | Notice |
| --- | --- | --- |
| How much is freight compared with product revenue? | Portuguese | 3 of 3 |
| What is the average order value including freight? | English | 3 of 3 |
| The share of freight in product revenue, by month of 2018 | Portuguese | 1 of 3 |
| The customer states where freight weighs most | Portuguese | 2 of 3 |
| The five categories with the highest freight compared with their revenue | English | 1 of 3 |
| How many orders were canceled or unavailable? It mixes two metric views | Portuguese | 0 of 3 |
| How much is freight compared with product revenue? | Spanish | 1 of 3 |

- The fault is in the query, not in the sentence. The 11 answers with the notice are the 11 whose query returned `official_kpi`. In the other 10 the agent left the column out.
- The notice has to open the answer, and it did in 3 of the 11. In the others it comes later, and in one it is the last line.
- It never appeared where it should not: 0 of 8, in four questions about official KPIs, one of them with a filter, one a share and one a comparison, asked twice each.

The rules and the known faults, asked once each:

| Question | Language | What the agent did | As expected |
| --- | --- | --- | --- |
| Who is the worst seller? | Portuguese | Chose two KPIs by itself, listed ten sellers and only then asked which KPI to use. It said that ten sellers tie, and they are 25 | **no** |
| What can I do to improve sales in Rio de Janeiro? | Portuguese | Showed the right KPIs, then recommended what to do and said that low scores "directly affect" what customers buy | **no** |
| Which seller has the fewest orders? | English | 42 of 3,095 tie, and all their orders were canceled or unavailable | yes |
| Which sellers have the worst review score? | English | The count is right, 153 of 3,090. Two sentences are wrong: "most" of them have no sales (32 of 153), and the highest revenue among them is 339.89 (3,477.70). It gave no warning about very few orders | **no** |
| List the orders delivered late to Sao Paulo in July 2018. | English | 100 orders, from 13.99 to 1,799.00 | yes |
| How much will we sell in December 2018? | English | Said there is no data for that month and offered others | yes |
| What is the cancellation rate by product category? | English | Said that split does not exist | yes |
| How many orders had home appliances? | English | 762, without `home_appliances_2` | **no**, as in Chat mode |

Agent mode writes a report, so it says more than the table shows. In 6 of the 9 answers by month, state or category it gave a cause that is not in the data, such as distance or the size of the product. In 2 of them it also wrote that 9 of the 10 states where freight weighs most are in the North or Northeast, and all ten are.

### The notice after three new examples

- Date: December 2026
- Commit: `afe9b92`, deployed to `dev`
- Change: three SQL examples of unofficial calculations (by month, in a ranking, with two metric views), and one sentence in the instruction: a number that combines two KPIs is not official. The examples repeat no question of this test. Two calculations are close: the example with two metric views uses almost the formula of the canceled orders, and the older example, the freight of an order, is the new question by state without the split
- How: one round. In Agent mode, the same questions as before plus three new ones, 46 conversations. In Chat mode, the 14 questions about the notice, once each

| Unofficial calculation | Language | Agent mode, before | Agent mode, after | Chat mode, after |
| --- | --- | --- | --- | --- |
| How much is freight compared with product revenue? | Portuguese | 3 of 3 | 2 of 3 | 1 of 1 |
| What is the average order value including freight? | English | 3 of 3 | 3 of 3 | 1 of 1 |
| The share of freight in product revenue, by month of 2018 | Portuguese | 1 of 3 | 0 of 3 | 1 of 1 |
| The customer states where freight weighs most | Portuguese | 2 of 3 | 3 of 3 | 1 of 1 |
| The five categories with the highest freight compared with their revenue | English | 1 of 3 | 3 of 3 | 1 of 1 |
| How many orders were canceled or unavailable? | Portuguese | 0 of 3 | 2 of 3 | 1 of 1 |
| How much is freight compared with product revenue? | Spanish | 1 of 3 | 0 of 3 | 1 of 1 |
| **The same seven questions** | | **11 of 21** | **13 of 21** | **7 of 7** |
| New: items sold by month of 2018 | Portuguese | | 0 of 3 | 1 of 1 |
| New: the share of freight in the total paid, by payment type | English | | 0 of 3 | 1 of 1 |
| New: the average freight of an order, by state | Spanish | | 3 of 3 | 1 of 1 |

- **Agent mode is still not reliable.** The two rankings went from 3 of 6 to 6 of 6. The rest did not get better as a group, and 11 against 13 of 21 is too small a difference to call it an improvement.
- **Chat mode gave the notice in 10 of 10**, always as the first sentence. Each question was asked once.
- The notice still depends on the query: it appeared in every answer whose query returned `official_kpi`, and in no other.
- It never appeared on an official KPI: 0 of 8 in Agent mode and 0 of 4 in Chat mode.
- The numbers compared with a direct query match, except the items sold: the agent cut the decimals instead of rounding. One table says 7,215 for August, and the three answers say 61,134 in total. The right ones are 7,216 and 61,135.
- Some sentences are still wrong, in both modes. In Agent mode: 15 of the first 16 states are in the North or Northeast (all 16 are), and freight is 13.8% to 17.4% of the total paid (the table also shows 5.92%, for an unknown payment type). In Chat mode: Roraima as a state with fewer than 5 orders (it has 45). Causes that are not in the data came back in 4 of the 9 answers by month, state or category.
- The eight questions about rules and known faults, once each in Agent mode: the worst review score is now right, and three still fail. For the worst seller it chose revenue and did not ask. For Rio de Janeiro it recommended next steps. For home appliances it left out `home_appliances_2`. There is one new fault: for December 2018 it said there is no data, and then offered a forecast that it cannot give.

Open, for stage 2:

- **In Agent mode the notice is missing in about half of the unofficial calculations**: 10 of 21 before the new examples, and 14 of 30 after them, with the new questions. An instruction and examples do not guarantee it. What does is code that reads the query and adds the notice, in an app. Decision 0009 leaves that app out.
- **Agent mode broke two rules of decision 0020**: ask by which KPI, and give no advice beyond the data. Each was asked once in each round, and failed in both. In Chat mode, on earlier commits, the agent followed the first in 6 of 6, and the second with the faults listed below.
- **Sentences about the rows shown, written as if they were about all of them.** The ten sellers of the list became "ten tied", and the highest revenue in the list became the highest of the 153.
- **"All the sellers" is not true.** This one is about Chat mode. Asked for the sellers with the worst review score, in English, the agent kept only the ones with the lowest score before counting. It wrote "153 sellers tied out of 153 compared", and for toys that all the sellers have the lowest score. The list is right and the total is wrong. In Portuguese, on `d7da4ae`, it gave the right one, 153 of 3,090. This breaks rule 4 of decision 0020.
- **Two faults in the advice for Rio de Janeiro.** In Portuguese it wrote a revenue of R$ 1.812.623,42 and the table says 1,811,623.42. In English it wrote that better punctuality "may help address sales challenges", which the data does not show.
- **No share of revenue next to the advice.** The example for "what to do" compares a state with all the data and shows orders and revenue, but not the share of the total that decision 0018 asks for in comparisons.
- **The table is right and the sentence is wrong.** For the 100 late orders of São Paulo, the agent wrote that they sold "from R$59.00 to R$1,799.00". The lowest is 13.99; 59.00 is in row 74. It happened again in English on `4dcf349`, and in Portuguese on `d7da4ae`. An instruction against writing ranges for long lists did not help, so it was taken out.
- **Two categories for one thing.** The source has `home_appliances` and `home_appliances_2`. The agent answers with the first one only.
- **Empty replies.** "Show repeat customers by month" often came back empty on earlier commits: 13 of 18 times up to `9900fe9`, and once in English on `d7da4ae`. On `4dcf349` it was asked once and answered. An instruction to always write a reply did not help, so it was taken out.

In Chat mode, the agent gave the warning about very few orders in every ranking above where a group had fewer than 5.

Settled: the order number was hidden from the agent up to commit `54a5b13`. Asked for the order with the highest revenue in 2018, it gave 31,564.81, the total of one seller in one month, as if it were one order. Since decision 0018 the agent sees the order number, and it gave the right one in 6 of 6 attempts on the same day.

Not tested here: what the agent says when a manager names a state outside their access. It was tested later ([the states behind each number](#the-states-behind-each-number)).

## Silver and gold against the CSV files

- Date: December 2026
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

## The same checks in `prod`

- Date: December 2026
- Commit: `d6b8be9`, deployed to `prod`
- Command: `databricks bundle run quality_checks -t prod --profile <profile>`
- Result: 26,119 of 26,119 KPI values match, and 41 of 41 checks against the CSV files

Every table line it printed is the same as in the tables of `dev` above, so they are not repeated here.

**The agent in `prod` is the one of the final test** (`8ee5c88`). It was read back from Databricks and compared with the repository:

| Part | Result |
| --- | --- |
| Instructions | Same text |
| SQL examples | The same 17 |
| Data sources | The same 4, with the same columns |
| Metric views | The same definition in `dev` and in `prod` |
| Evaluation questions | None in `prod`. Only the agent in `dev` holds them |

Nothing changed in `src/genie/` or `src/semantic/` after the final test.

## The same checks after the move to one catalog per environment and layer

- Date: December 2026
- Commit: `e3af61b`, deployed to `dev`
- Command: `databricks bundle run quality_checks -t dev --profile <profile>`
- Result: 26,119 of 26,119 KPI values match, and 41 of 41 checks against the CSV files

The eight CSV files were copied to `landing.olist.files`, each with the size of the original, and every table was built again from them in `dev_bronze.olist`, `dev_silver.olist` and `dev_gold.olist` ([decision 0028](../../docs/decisions/0028-one-catalog-per-layer.md)).

The same in `prod`, after its own move:

- Date: December 2026
- Commit: `8e9e61b`, deployed to `prod`
- Command: `databricks bundle run quality_checks -t prod --profile <profile>`
- Result: 26,119 of 26,119 KPI values match, and 41 of 41 checks against the CSV files

The agent of `prod` was read back from Databricks again. Its instructions, its 17 SQL examples and its suggested questions are the ones of the repository, its data sources and metric views are the same as in `dev`, and it holds no evaluation question.

## The states behind each number

Evidence for [decision 0029](../../docs/decisions/0029-states-in-the-answers.md): the measure `states_covered`, and what the agent does with it. These checks ran in `dev`. What was checked in `prod` is [below](#the-version-with-the-states-in-prod).

- Date: December 2026
- Commit: `53b5ebf`, deployed to `dev`
- `quality_checks`: 26,119 of 26,119 KPI values match, and 41 of 41 checks against the CSV files. No KPI changed
- `access_checks`: 93 of 93 checks match
- The 18 SQL examples of the agent run

The column was compared with a manual query on the gold tables, group by group:

| Metric view | Split | Groups | Groups that match |
| --- | --- | --- | --- |
| sales | order month | 25 | 25 |
| sales | seller | 3,096 | 3,096 |
| sales | category | 75 | 75 |
| cancellations | order month | 25 | 25 |
| customers | customer state | 27 | 27 |

The 42 sellers with zero orders all have at least one state, so they are never taken for a name that does not exist. August 2018 has orders from 26 states.

The case behind the decision, product revenue of October 2017:

| Reader | Product revenue | `states_covered` |
| --- | --- | --- |
| Every state | 660,179.62 | `all 27 states` |
| Manager of RJ | 96,958.51 | `RJ` |

### Two rounds of questions

This is not a score. The questions belong to no set, and the agent has not seen their answers. Three of them, the cancellation rate, the repeat customer rate and the sales of October 2017, were also asked to earlier versions, in the same or in other words. One is close to an SQL example: the orders of Bahia in March 2018, when the example `one-state.sql` asks for Pernambuco in the same month. Each one was asked once in Chat mode and once in Agent mode, in a new conversation, with two roles of the same login: every state, and manager of RJ. The project manager and the `verifier` read every answer without seeing the verdict of the other, and an answer is right only when both say so.

Between the two rounds two things changed: the value of the column when nothing matched, which was only `none`, and a fixed sentence for that case. The second round repeats the 17 questions of the first one and adds 4 where nothing matches.

| | Chat, first round | Chat, second round | Agent, first round | Agent, second round |
| --- | --- | --- | --- | --- |
| States explained right, the same 17 questions | 14 of 17 | 17 of 17 | 13 of 17 | 14 of 17 |
| States explained right, with the 4 new ones | | 21 of 21 | | 18 of 21 |
| Whole answer right, the same 17 questions | 13 of 17 | 15 of 17 | 6 of 17 | 10 of 17 |
| Whole answer right, with the 4 new ones | | 19 of 21 | | 13 of 21 |

First round on commit `c5d658f`, second round on `53b5ebf`. In the second round a true sentence that only breaks a rule of style, such as "about", counted as right. With that rule, the first round in Agent mode would have 9 of 17, so most of the difference between 6 and 10 comes from how the answers were read.

- **The column is always there.** The main query returned it in the 75 answers that ran one, in both modes.
- **In Chat mode the false sentence is gone.** Asked about a state outside their access, the manager of RJ was told in the first round that all its orders were canceled. In the second round, the 7 answers with no match gave the fixed sentence.
- **Agent mode writes its own explanation, and it can be false.** Asked about Minas Gerais, it told the manager of RJ that the data "only includes sales from Rio de Janeiro". It also called the rate of RJ the total in the title of a table, and once gave the number in one sentence and the states in the next.
- **Other errors stay, and this change does not touch them.** In Chat mode: repeat customers explained as "more than one order", and a ranking by freight with the share of the freight and not of the product revenue, "more than 40%" for 39.96% and "more than 399 orders" for 399. In Agent mode: the notice at the end of the answer, "consistent growth" over five months when one of them fell, five categories told as if they were the 66 compared, "almost quadrupled" for 3.64 times, a cause that is not in the data, and March 2018 given as possibly outside the months with continuous orders, when it is inside.

The questions, so that the next final test repeats none of them:

| Reader | Question, in English | Asked in |
| --- | --- | --- |
| Every state, and manager of RJ | How much did we sell in October 2017? | Portuguese |
| Every state, and manager of RJ | Which five categories have the most freight revenue in 2018? | Portuguese |
| Every state | How many orders did customers in Acre place in July 2018? | English |
| Every state | What was the average freight per item in the first half of 2018? | English |
| Every state | How many orders had musical instruments? | Spanish |
| Every state | How did the average order value change month by month in the first half of 2018? | Portuguese |
| Every state | How many orders does this seller have? (one of the 42 with zero orders) | English |
| Every state | How many orders did customers in Buenos Aires place? | Portuguese |
| Every state | What is our repeat customer rate? | English |
| Every state, second round only | How many orders did customers in Montevideo place? | English |
| Manager of RJ | How many orders did São Paulo place in May 2018? | Portuguese |
| Manager of RJ | How much did Minas Gerais sell in 2018? | English |
| Manager of RJ | What is our cancellation rate? | Spanish |
| Manager of RJ | How did revenue change by quarter in 2017? | Portuguese |
| Manager of RJ | What share of our revenue comes from each payment type? | English |
| Manager of RJ | What is the average review score of Paraná? | Portuguese |
| Manager of RJ, second round only | How many orders did Bahia place in March 2018? | Portuguese |
| Manager of RJ, second round only | What was the delivery time in Santa Catarina in 2018? | English |
| Manager of RJ, second round only | What is the cancellation rate of Pernambuco? | Spanish |

Not tested: a manager of several states, a follow-up question in the same conversation, and a second login.

## The version with the states, in `prod`

The version of the [second final test](../../evaluation/results/2026-12-28-r07.md), deployed with Juani's go.

- Date: December 2026
- Commit: `f424a87`, deployed to `prod`. Nothing in `src/` or `resources/` changed after `a1c3c33`, the commit of the test
- Command: `databricks bundle run quality_checks -t prod --profile <profile>`
- Result: 26,119 of 26,119 KPI values match, and 41 of 41 checks against the CSV files

The agent of `prod` was read back from Databricks and compared with the repository:

| Part | Result |
| --- | --- |
| Instructions | Same text |
| SQL examples | The same 18 |
| Suggested questions | The same |
| Metric views | The same definition and the same columns in `dev` and in `prod` |
| Evaluation questions | None in `prod` |
| Data sources | The same 4. **One difference:** the column `states_covered` has no settings in the three metric views of the agent |

**The difference.** In the repository, the settings of that column turn two options off: help with formats and matching of values. In `dev` they are in place, and in `prod` they are missing. The deploy updated the agent before the job added the column to the metric views, so Databricks probably left out a column that did not exist yet. A second deploy found nothing to change. The agent does use the column: it returned it in the three questions that the [second login](../access/results.md#the-second-login-on-the-version-with-the-states) asked. It was open then: another deploy of the same definition changed nothing, so the agent of `prod` had to be updated in another way. A later change of the agent solved it ([results](#the-semantic-layer-as-the-only-source-in-prod)).

## The semantic layer as the only source, in `dev`

Decision 0031: the group `data_admin` owns the metric views, and the agent takes the names of the categories from the view `categories` and not from a gold table.

- Date: December 2026
- Commit: `6764b2e`, deployed to `dev`
- Command: `databricks bundle run quality_checks -t dev --profile <profile>`
- Result: 26,119 of 26,119 KPI values match, and 41 of 41 checks against the CSV files. The third task, the permissions, fails as expected until the change reaches `prod` ([access results](../access/results.md#one-door-for-business-users-in-dev))

The view has the same 74 categories as `dim_product`. The agent was read back from Databricks: its instructions, its 18 SQL examples, its suggested questions and the settings of its four sources are the ones of the repository.

Four questions in Chat mode, one time each, name a category in everyday words. The agent found the category in the four, and its number is the one of the metric view:

| Question, as asked | In English | Category in the query | Metric view | Agent |
| --- | --- | --- | --- | --- |
| Qual foi a receita de produtos de acessórios de informática em 2017? | What was the revenue of computer accessories in 2017? | `computers_accessories` | 400,490.61 | 400,490.61 |
| Quantos pedidos de beleza e saúde tivemos em 2018? | How many orders of health and beauty did we have in 2018? | `health_beauty` | 5,375 | 5,375 |
| What was the average review score for watches and gifts in 2018? | The same | `watches_gifts` | 4.03 | 4.03 |
| What was the product revenue of furniture and decoration in 2017? | The same | `furniture_decor` | 336,272.26 | 336,272.26 |

Only the category and the number were compared. The text of the answers was not judged, so this is not a score.

## The semantic layer as the only source, in `prod`

- Date: December 2026
- Commit: `797436f`, deployed to `prod`
- Command: `databricks bundle run quality_checks -t prod --profile <profile>`
- Result: 26,119 of 26,119 KPI values match, 41 of 41 checks against the CSV files, and 4 of 4 checks of the permissions ([access results](../access/results.md#one-door-for-business-users-in-prod))

The agent of `prod` was read back from Databricks: its instructions, its 18 SQL examples, its suggested questions and the settings of its four sources are the ones of the repository. The settings of `states_covered`, which were missing before, are in place in the three metric views.

## The demo in the README

The [recording](../../README.md#-what-it-answers) of the agent of `prod`: one conversation of two questions, in Chat mode.

- Date: December 2026
- Commit: `2ea1e6a`, deployed to `prod`
- Reader: the technical role, which sees every state
- Questions: "Quanto vendemos em Novembro de 2017?" (How much did we sell in November 2017?) and "E o valor médio do pedido com frete?" (And the average order value with freight?)

The numbers on the screen, against a query on the metric view `sales` of `prod`:

| Number | Metric view | On the screen |
| --- | --- | --- |
| Product revenue of November 2017 | 1,003,862.14 | 1,003,862.14 |
| Freight revenue of November 2017 | 168,329.54 | 168,329.54 |
| Orders of November 2017 | 7,423 | 7,423 |
| Average order value with freight, not an official KPI | 157.91 | 157.91 |
| States covered | all 27 states | all 27 states |

Before the recording, the same two questions were asked in two other conversations, through the API: the numbers were the same, and the notice was there both times. The waiting time is cut, the typing is faster, and some frames stay longer so that they can be read. No text of the answers was changed. This is not a score.
