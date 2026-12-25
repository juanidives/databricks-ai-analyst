# 0018 — Order numbers and small groups in the answers of the agent

## Status

Decided by Juani, 2026-12-25. The wording, and the limit of 5 orders for a warning, were drafted by the project manager and are approved when Juani merges them. Answers G1 question 5.

## Context

Two questions were open when the Genie Agent was built.

**Order numbers.** They were hidden from the agent at first. Asked for the order with the highest revenue in 2018, it gave the total of one seller in one month (31,564.81) as if it were one order. With the order number visible, it gave the right one (7,160.00) in 5 of 5 attempts ([first questions](../../tests/reconciliation/results.md), 2026-12-25).

**Small groups.** A seller with one unhappy customer can be first in a list of the worst review scores. Hiding every group with fewer than 5 customers would remove 41.7% of the sellers and 69.2% of the seller and month pairs ([data profile](../../src/olist_etl/explorations/profile.md), 2026-12-25). It would also hide sellers that matter: few customers does not mean few sales. One seller with 4 customers sold 24,075.00 and is number 106 of 3,053 by revenue.

## Decision

- The agent may list order numbers, only for the customer states the reader has access to. It never shows customer codes.
- No group is hidden for being small.
- When the agent ranks or compares sellers, categories or states, it shows three numbers next to the KPI: orders, product revenue, and share of the total product revenue for the same period and filters.
- It says so when a group has fewer than 5 orders.

## Consequences

- The reader judges how much a group weighs, instead of the agent leaving it out. A ranking leaves out only the orders without items, which have no seller and no category, and the groups with no value for the KPI, such as a seller without reviews.
- The total is what the reader has access to. For the manager of one state, the share is over the sales of that state.
- Hiding small groups in the agent would not protect anyone: in `prod`, the same reader sees each order in gold, with the customer code masked and only for their states (decision 0017).
- The rule covers the KPIs of the `sales` metric view. Cancellation rate and repeat customers have no seller and no category, and the smallest state has 44 customers.
- These are instructions and SQL examples, not a lock: the agent can fail to follow them. Stage 2 measures how often it does, and its answer keys for rankings need the same columns, because an extra column counts as wrong.
- The filter by state and the masks do not change.
