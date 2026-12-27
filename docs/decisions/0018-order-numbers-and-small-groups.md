# 0018 — Order numbers and small groups in the answers of the agent

## Status

Answers G1 question 5.

- Decided by Juani, December 2026: the agent may list order numbers. Small groups are shown, with their number of orders, their revenue and their share of the total sales.
- Drafted by the project manager, approved when Juani merges: the wording; the three numbers in every ranking and comparison and not only for small groups; the questions they apply to; the warning, with its limit of 5 orders; and what a ranking leaves out.

## Context

Two questions were open when the Genie Agent was built.

**Order numbers.** They were hidden from the agent at first. Asked for the order with the highest revenue in 2018, it gave the total of one seller in one month (31,564.81) as if it were one order. With the order number visible, it gave the right one (7,160.00) in 6 of 6 attempts ([first questions](../../tests/reconciliation/results.md), December 2026).

**Small groups.** A seller with one unhappy customer can be first in a list of the worst review scores. Hiding every group with fewer than 5 customers would remove 41.66% of the sellers and 69.17% of the seller and month pairs ([data profile](../../src/olist_etl/explorations/profile.md), December 2026). It would also hide sellers that matter: few customers does not mean few sales. One seller with 4 customers sold 24,075.00 and is number 106 of 3,053 by revenue.

## Decision

- The agent may list order numbers. As decision 0017 sets, only for the customer states the reader has access to, and never with the customer code.
- No group is hidden for being small.
- When the agent ranks or compares sellers, categories or states by a KPI of the `sales` metric view in one period, it shows three numbers next to the KPI: orders, product revenue, and share of the total product revenue.
- The total has the same period and filters as the question. It still counts the groups that the question leaves out, by name or by a minimum number of orders.
- The agent says so when a group has fewer than 5 orders.
- A ranking leaves out only the orders without items, which have no seller and no category, and the groups with no value for the KPI, such as a seller without reviews.

## Consequences

- The reader judges how much a group weighs, instead of the agent leaving it out.
- The total is what the reader has access to. For the manager of one state, the share is over the sales of that state.
- Hiding small groups in the agent would not protect anyone: in `prod`, the same reader sees each order in gold, with the customer code masked and only for their states (decision 0017).
- Other questions keep their own columns: a change between two periods, a share of orders, or a table that joins several metric views. Cancellation rate and repeat customers exist by state but not by seller or category, and the smallest state has 44 customers.
- These are instructions and SQL examples, not a lock: the agent can fail to follow them. Stage 2 measures how often it does, and its answer keys for rankings hold the same columns: without them an answer is wrong (decision 0023).
- The filter by state and the masks do not change.
