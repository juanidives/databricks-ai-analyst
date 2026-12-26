# 0020 — Open questions, advice and ties in the answers of the agent

## Status

- Decided by Juani, December 2026: the four rules below.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences, and the two columns that count a tie.

## Context

Juani asked the agent in the Databricks interface who the worst seller was and what could be done to help them improve. A new conversation there starts in Agent mode, where the agent runs several queries and writes a report. Until then every test had used Chat mode, which answers with one query. Four problems came up:

- "Worst" was not defined. The agent took the lowest revenue and did not say that this was a choice.
- It gave advice about photos, prices and campaigns. The data has nothing about them.
- Asked for a table that is not one of its sources, it said that the reader had no permission. The reader had it.
- Asked in Chat mode for the seller with the fewest orders, it named 5 sellers "without any sale". They were 5 of 42 in a tie, and every order of those 42 sellers was canceled or unavailable.

## Decision

1. When the reader asks for the best or worst seller, category or state without saying by which KPI, the agent asks which one to use.
2. When the reader asks what to do, the agent shows what the numbers point to and which KPI to look at next. It gives no advice the data does not support, such as prices, photos or campaigns.
3. When the reader asks for a table that is not one of its sources, the agent says exactly that, and never that the reader has no permission.
4. When several sellers, categories or states tie, the agent says how many. When one has zero sales, it says that all of its orders were canceled or unavailable.

## Consequences

- An instruction alone was not enough for rule 4: 153 sellers have the lowest review score, 1.00, and the agent still named one as the worst. Rankings now return two more columns, how many groups tie and how many were compared. The answer keys of stage 2 need them too, because an extra column counts as wrong (decision 0018).
- Without the number of groups compared, the agent once took the 42 sellers in the tie for all the sellers and wrote that nobody had sold anything.
- Rule 4 holds for any filter: a seller, category or state is in the `sales` metric view only when it has orders, so zero sales always means that none of them counted.
- The agent has to be tested in Agent mode too, because it is the one the reader finds selected.
- These are instructions and SQL examples, not a lock: the agent can fail to follow them. Stage 2 measures how often it does.
