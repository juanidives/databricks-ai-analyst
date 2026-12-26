# 0007 — Revenue and order rules

## Status

Decided by Juani, December 2026, after the data profile. Handover decision D4.

## Context

Revenue and orders feed most KPIs. Two rules were open: which order statuses count, and whether freight counts together with product revenue. The [data profile](../../src/olist_etl/explorations/profile.md) sized each option.

| Orders that count | Product revenue (BRL) | Orders |
| --- | --- | --- |
| Delivered only | 13,221,498.11 | 96,478 |
| **All except canceled and unavailable** | **13,494,400.74** | **98,207** |
| All | 13,591,643.70 | 99,441 |

| Average order value | BRL |
| --- | --- |
| **Without freight** | **137.41** |
| With freight | 160.23 |

## Decision

- **Sale**: every order except those with status `canceled` or `unavailable`. A manager needs to see a sale when it happens, not when it arrives.
- **Product revenue**: sum of item prices in sales.
- **Freight revenue**: sum of item freight values in sales. A separate KPI, never part of product revenue: kept apart, it shows whether a change comes from price or from freight.
- **Orders**: number of distinct sales.
- **Average order value**: product revenue divided by orders.
- **Items per order**: items in sales divided by orders.

## Consequences

- Orders still on their way count as sales. If one is canceled later, revenue goes down.
- 8 sales have no items. They count as orders and add no revenue.
- The metric views implement these rules. A change needs Juani's approval at a gate.
