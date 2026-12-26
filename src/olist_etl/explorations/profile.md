# Data profile

Olist files in the Volume, profiled in December 2026 with the queries in this folder. Values in Brazilian reais (BRL). These are facts about the data; the KPI rules are decided in decision 0007 and the record that follows it.

## What matters most

1. The tables fit together: no duplicate keys, no items without an order, no invalid prices or scores. The gaps are small and listed below.
2. Orders are continuous from January 2017 to August 2018. The months outside that range hold 349 orders, 0.35% of the total.
3. 97% of orders are delivered. The choice of statuses moves revenue by at most 2.72%.
4. A customer almost never comes back: about 3% placed a second order, and more than a quarter of those did it only on the same day.
5. Few orders mix sellers, categories or payment types (0.79% to 2.26%), but a careless join would still count them twice.

## Rows (`01_rows.sql`)

Each count equals a count of the downloaded file made outside Databricks with `count_local.py`. So do the total price (13,591,643.70) and the total freight (2,251,909.54) of `03_status.sql`.

| File | Rows |
| --- | --- |
| order_items | 112,650 |
| order_payments | 103,886 |
| orders | 99,441 |
| customers | 99,441 |
| order_reviews | 99,224 |
| products | 32,951 |
| sellers | 3,095 |
| product_category_name_translation | 71 |

## Period (`02_months.sql`)

| Month | Orders | Note |
| --- | --- | --- |
| 2016-09 | 4 | |
| 2016-10 | 324 | Orders from 2 to 22 October only |
| 2016-11 | 0 | Absent from the query result: no orders |
| 2016-12 | 1 | |
| 2017-01 to 2018-08 | 99,092 | 20 months in a row, from 800 to 7,544 orders each |
| 2018-09 | 16 | 15 canceled or unavailable |
| 2018-10 | 4 | All canceled or unavailable |

The peak is November 2017, with 7,544 orders and 1.01 million in product value. The last order of August 2018 is from the 31st at 16:13.

## Order status (`03_status.sql`)

| Status | Orders | Without items | Product value | Freight |
| --- | --- | --- | --- | --- |
| delivered | 96,478 | 0 | 13,221,498.11 | 2,198,275.64 |
| shipped | 1,107 | 1 | 150,727.44 | 26,401.90 |
| canceled | 625 | 164 | 95,235.27 | 10,650.45 |
| unavailable | 609 | 603 | 2,007.69 | 132.80 |
| invoiced | 314 | 2 | 61,526.37 | 7,462.38 |
| processing | 301 | 0 | 60,439.22 | 8,954.89 |
| created | 5 | 5 | 0.00 | 0.00 |
| approved | 2 | 0 | 209.60 | 31.48 |
| **Total** | **99,441** | **775** | **13,591,643.70** | **2,251,909.54** |

Of the 1,234 canceled or unavailable orders, 767 (62%) have no items, so they have no category and no seller.

## Keys and gaps (`04_quality.sql`)

| Check | Result |
| --- | --- |
| Duplicate keys in orders, items, payments, products, sellers | 0 |
| `review_id` repeated | 814; unique together with `order_id` |
| Items without a matching order, product or seller | 0 |
| Price missing, zero or negative | 0 |
| Items with free freight | 383 |
| Products without category | 610, in 1,603 items |
| Categories without an English name | 2 |
| Orders without payment | 1 |
| Orders without review | 768 |
| Orders where the payment differs from items plus freight by more than 1 real | 249 |

## Orders that belong to several groups (`04_quality.sql`)

| An order with more than one | Orders | Share |
| --- | --- | --- |
| Payment type | 2,246 | 2.26% |
| Seller | 1,278 | 1.29% |
| Category | 786 | 0.79% |
| Review | 547 | 0.55%; 202 of them with different scores |

## Delivery (`05_delivery.sql`)

Delivered orders only. 8 of the 96,478 have no delivery date. None was delivered before the purchase.

| Days from purchase to delivery | Value |
| --- | --- |
| Mean | 12.56 |
| Median | 10.22 |
| 90% delivered within | 23.10 |
| Maximum | 209.63 |
| Orders over 60 days | 306 |

| On-time rule | On time |
| --- | --- |
| By exact time. Every promised date is stored as midnight, so a delivery during the promised day counts as late | 91.89% |
| By date: any time on the promised day is on time | 93.23% |
| By date, 1 day of tolerance | 94.08% |
| By date, 3 days of tolerance | 95.17% |

## Customers and reviews (`06_customers_reviews.sql`)

`customer_id` changes with every order (99,441 values). `customer_unique_id` is the person (96,096).

| Repeat customer rule | Repeat | Base | Rate |
| --- | --- | --- | --- |
| Two orders, any status | 2,997 | 96,096 | 3.12% |
| Two orders, without canceled and unavailable | 2,888 | 94,990 | 3.04% |
| Two delivered orders | 2,801 | 93,358 | 3.00% |
| Two orders within 365 days, any status | 2,913 | 96,096 | 3.03% |
| Orders on two different days, without canceled and unavailable | 2,065 | 94,990 | 2.17% |

| Review score rule | Mean |
| --- | --- |
| Every review counts | 4.09 |
| One score per order: the mean of its reviews | 4.09 |
| One score per order: the latest review | 4.09 |

The choice of rule does not change the score at two decimals. With the latest review of each order, the score is 4.12 for sales and 1.66 for the 1,200 canceled or unavailable orders that have a review (`07_review_status.sql`). No order has two reviews with the same answer time.

Added in December 2026: for 260 of the 94,990 people with a sale, the latest sale shares its second with another sale. In all 260 cases the sales have the same customer state (`09_latest_sale_ties.sql`).

Two sales in the same second are most likely one checkout that Olist records as several orders. The files have no cart number to prove it, but the sales of a person less than a minute apart look like one purchase (`10_split_purchases.sql`, December 2026):

| Time since the person's previous sale | Pairs of sales | Same payment type | Approved within a minute of each other | Share a seller |
| --- | --- | --- | --- | --- |
| Same second | 283 | 283 | 226 | 118 |
| 1 to 59 seconds | 475 | 475 | 388 | 136 |
| 1 to 9 minutes | 62 | 61 | 26 | 41 |
| 10 minutes to 24 hours | 145 | 135 | 17 | 81 |
| More than 24 hours | 2,252 | 1,834 | 1 | 556 |

In 504 of the 758 pairs less than a minute apart, the two orders have no seller in common; the other 254 share one, so a split by seller does not explain every case.

The files have no home address, only the location given with each order. 94,953 of the 94,990 people with a sale have the same state in all their sales, and 37 have more than one (`11_person_state.sql`, December 2026). For 36 of the 37, no state has more sales than the others, so "the state with the most sales" would not settle them.

## Customer data (`08_customer_data.sql`)

Added in December 2026, for decision 0017.

| How easily a field points to one person | Total | With one person |
| --- | --- | --- |
| Postal code prefixes | 14,994 | 3,095 |
| Cities | 4,310 | 1,295 |

The 3,095 prefixes match the number of sellers only by coincidence.

Of the 98,666 orders with items, 63,313 (64%) have a seller from a state that is not the customer's.

## Small groups (`12_small_groups.sql`)

Added in December 2026, for G1 question 5. How many answers of the agent would rest on very few customers. Sales only.

| Question by | Groups | With 1 customer | With fewer than 5 | Share with fewer than 5 | Share of orders in them |
| --- | --- | --- | --- | --- | --- |
| Customer state | 27 | 0 | 0 | 0% | 0% |
| Category | 75 | 0 | 1 | 1.33% | 0.00% |
| Customer state and month | 558 | 16 | 61 | 10.93% | 0.15% |
| Customer state and category | 1,399 | 241 | 539 | 38.53% | 1.10% |
| Customer state, month and category | 11,813 | 4,456 | 8,107 | 68.63% | 14.50% |
| Seller | 3,053 | 561 | 1,272 | 41.66% | 2.53% |
| Seller and month | 16,308 | 5,520 | 11,280 | 69.17% | 21.32% |

The smallest state has 44 customers. The orders without items count as one category.

Few customers does not mean few sales (`13_small_sellers.sql`, December 2026). Sales only, all the period:

| Sellers with | Sellers | Product revenue | Share of revenue | Highest revenue of one seller | Its place among 3,053 | Above the median seller |
| --- | --- | --- | --- | --- | --- | --- |
| Fewer than 5 customers | 1,272 | 553,207.50 | 4.10% | 24,075.00 | 106 | 148 |
| 5 customers or more | 1,781 | 12,941,193.24 | 95.90% | 229,237.63 | 1 | 1,378 |

The seller in place 106 has 4 orders from 4 customers. Of the 1,272 sellers with fewer than 5 customers, 1,270 also have fewer than 5 orders; no other seller does.
