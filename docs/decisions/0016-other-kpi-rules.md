# 0016 — Other KPI rules

## Status

Decided by Juani, December 2026, after the data profile. The section "Details" was drafted by the project manager and is approved when Juani merges it. Three details were added in December 2026, after the metric views were built: the display of delivery time, the group `no items` and the state of a person in repeat customers. Completes decision 0007 and answers G1 questions 1 and 2.

## Context

Five KPIs needed an owner's rule, and an order can belong to several sellers, categories or payment types. The [data profile](../../src/olist_etl/explorations/profile.md) sized each option.

## Decision

"Sale" is defined in decision 0007.

| KPI | Rule | Value | Alternative | Reason |
| --- | --- | --- | --- | --- |
| Cancellation rate | Orders with status `canceled` or `unavailable`, divided by all orders, whatever their status | 1.24% | Only `canceled`: 0.63% | In both cases the customer did not get the product |
| Delivery time | Median days from purchase to delivery | 10.22 days | Mean: 12.56 days | The mean is pulled up by extreme cases, up to 210 days |
| On-time delivery | Delivered on or before the promised day, with no tolerance | 93.23% | 1 day of tolerance: 94.08%; 3 days: 95.17% | The customer plans around the promised day |
| Review score | Mean of one score per order, the latest review | 4.09 | Every review: 4.09 | One order, one score |
| Repeat customers | People with sales on two or more different purchase days, divided by people with at least one sale. No time limit | 2.17% | Two sales, even on the same day: 3.04% | Two orders on the same day are one purchase split in two, not a return |

Dimensions:

| Dimension | Valid for |
| --- | --- |
| Order month | Every KPI except repeat customers, which needs the whole history |
| Customer state | Every KPI |
| Category, seller, seller state | Every KPI except cancellation rate and repeat customers. 62% of canceled and unavailable orders have no items, so no category and no seller |
| Payment type | Every KPI except repeat customers. The order takes the type with the highest amount paid |

An order with two sellers counts once for each of them, and once in the total. The same goes for categories and seller states.

### Details

- The month is always the month of the purchase.
- Delivery time and on-time delivery cover orders with status `delivered` and a delivery date.
- Delivery time is measured from the purchase time to the delivery time, so it can be a fraction of a day. It is shown with two decimals, as a display format only: the value itself is not rounded. On-time delivery compares days, not times.
- The latest review is the one with the latest `review_answer_timestamp`. No order has a tie.
- The review score covers every order with a review, whatever its status: a customer who did not get the product also has an opinion. Canceled and unavailable orders average 1.66; without them the score would be 4.12 instead of 4.09.
- By category, seller or seller state, items per order and average order value use only the items of that group, divided by the orders that have them. An order without items goes to a group called `no items`. In that group, product revenue, freight revenue and average order value are empty, and items per order is 0.
- A person is a `customer_unique_id`. For repeat customers, each person counts once, in the state they are from. Every other KPI uses the state of each order. The files have no home address, only the location given with each order. 94,953 of the 94,990 people have the same state in all their sales. The other 37 count in the state of their latest sale, the most recent one known. If two latest sales ever share a second and have different states, the `order_id` that comes last in alphabetical order wins. Today there is no such case ([data profile](../../src/olist_etl/explorations/profile.md), December 2026).
- When two payment types tie, the first in alphabetical order wins. An order without payment is `unknown`, and so is a product without category.
- Every month stays in the totals. Comparisons over time use January 2017 to August 2018, the months with continuous orders.

## Consequences

- Adding up orders by category, seller or seller state gives slightly more than the total (about 1% of orders belong to several). The agent must take the total from the measure, not from the sum.
- The metric views implement these rules. A change needs Juani's approval at a gate.
