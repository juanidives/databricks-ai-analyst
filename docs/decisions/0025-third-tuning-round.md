# 0025 — A third and last tuning round

## Status

Decided by Juani, December 2026, after the second round and before the final test: a third round, with the eight rules and the two SQL examples listed below, which he saw before they were applied, and which version goes to the final test. Drafted by the project manager, approved when Juani merges: the wording. The targets, the questions and the answer keys stay the same.

## Context

The plan was two rounds on the tuning set and then the final test. What still failed after them was a known limit.

- The first round had 15 right answers of 30, and the second one 20.
- Each of the 10 wrong answers of the second round has a cause that a rule in the prompt of the agent may correct. One of them may come from the second tuning itself: it changed the warning about groups with fewer than 5 orders, and then the agent wrote that more than 5 orders make a number reliable.
- The agent does not answer the same question in the same way each time. In the second round, the number of 5 of 24 questions was right in one run and wrong in the other, on the same version.
- The 20 final questions are new to the agent only once.

## Decision

There is a third round on the tuning set, and it is the last one before the final test.

Juani's reason: the agent answers differently each time, so a third round does not promise 10 of 10 in the direct KPIs. The errors found in the test rounds are known, and the project shows that it tried to correct them. The three rounds stay on record, with their scores.

What changes in the prompt:

| # | Rule | Before | Now |
| --- | --- | --- | --- |
| 1 | One number for a period | No rule | A question about a period gets one number for all of it, or one for each group in a ranking or a comparison. The period is split only when the reader asks for each month, quarter or year, for a trend, or to compare periods |
| 2 | Units are not orders | Only in the SQL examples | Units are the orders multiplied by the items per order |
| 3 | Categories with two names | Only in an SQL example | Home comfort and home appliances have two names each in the data. The answer has both |
| 4 | A rate is not a count | "Canceled or unavailable" always together | The same, every time, and a lower rate is never called fewer cancellations |
| 5 | Review score | No rule | The text never says that the score rests on the orders sold |
| 6 | Share of revenue | It did not say over which total | Always product revenue, over the total of the same period and filters, as in decision 0018 |
| 7 | Period in the text | Without a period in the question, always "from September 2016 to October 2018" | The period that the query uses. The months are the ones of the purchase |
| 8 | Few orders | A warning under 5 orders: the numbers rest on very few orders | The same limit, and the warning says that the group has very few orders. The text never says that more orders make a number reliable |

Two SQL examples change with them. The one that counts the sellers with sales gives one number for a period, and not one for each month (rule 1). The ranking with a minimum of orders also returns the column that marks the groups with few orders (rule 8).

How the round runs:

- The `verifier` reads the changes before the round, and not only before the push.
- Each change is tried three times with questions outside the set, because one right answer proves nothing.
- After the round the version is frozen. What still fails is a known limit.
- The version with the higher score goes to the final test. In a tie, it is the third one. If the second one wins, the agent goes back to commit `31c67a3`, and that is the only change allowed after the third round. This is fixed now, so nobody chooses after seeing the score.

## Consequences

- The same 30 questions have guided two changes to the agent, so its score on them is optimistic. Only the final test says how good the agent is.
- A new rule can break an answer that was right. In the second round it happened, or the agent varied, in 2 of 30.
- The target for direct KPIs, 10 of 10, may not be met. Decision 0023 says how to go on: Juani decides at the gate.
- The `stage-evaluation` skill and the `check-evaluation` checklist say three rounds for the first attempt. After a failed final test, each new attempt still has one.
