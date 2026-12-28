# 0029 — Each answer says which customer states it covers

## Status

- Decided by Juani, December 2026: the change below, applied in `dev` first, with two test rounds at most.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences, and the exact text of the rules in `src/genie/`.
- Changes decision 0009 in one point: the agent that goes to `prod` is no longer the version of the first final test. Changes decision 0027 in another: stage 3 also writes in `src/semantic/` and `src/genie/`, for this change only.
- The ten KPIs, their rules, the questions and their answer keys stay the same.

## Context

A manager sees only their own states (decision 0017), and nothing in the answer said so. Two cases:

- The manager of Rio de Janeiro asked for the sales of October 2017. The agent answered R$ 96,958.51 and called it "the total". With every state it is R$ 660,179.62. The number is right for that reader, and the sentence is not.
- The manager of Paraná asked about São Paulo. The agent answered that every order there had been canceled or unavailable ([conversation C4.3](../../evaluation/results/2026-12-27-r06.md), December 2026). São Paulo had sales, and this reader cannot see them.

The prompt already said never to call a number the total of Brazil, and it was not enough. In this project the agent follows the columns of a query better than an instruction: the ties and the notice on unofficial calculations needed a column too (decisions 0020 and 0022).

| Option | For | Against |
| --- | --- | --- |
| Leave the agent, and write the limit in the README | The published score stays valid | A manager can take a part for the total, and nothing in the answer warns them |
| One more warning for the readers | Nothing to build | It asks the reader to remember what the answer could say by itself |
| A column with the states behind each number | The reader sees it next to the number, and the agent can repeat it in the sentence | The agent changes, so its score has to be measured again |

## Decision

1. The three metric views have one more measure, `states_covered`. It is not a KPI and changes no formula. It gives the customer states behind the numbers of a query:

   | States | Value |
   | --- | --- |
   | Up to five | Their codes: `RJ, SP` |
   | More than five | The count: `8 states` |
   | Every state | `all 27 states` |
   | Nothing matched | `none` |

2. Every query of the agent returns it, except when each row is already one customer state. In a ranking or a share of the total it comes from the total, the same in every row.
3. The sentence with the number names those states, and never says "the total" without them.
4. Zero orders have two meanings, and the column tells them apart. With a state, every order was canceled or unavailable. With `none`, nothing matched: the name does not exist, or it is outside the states of the reader.

## Consequences

- The value counts the states of the orders that the query read, and not the access of the reader. A category sold in 26 states says `26 states`, also to a person who sees every state. In a trend it can change from one month to the next: August 2018 has 26.
- Canceled and unavailable orders count for the value. Without them, a seller who lost every order would look like a name that does not exist.
- It is not a guarantee. The notice on unofficial calculations works in the same way, and it appeared in 10 of 10 answers in Chat mode and in 16 of 30 in Agent mode ([results](../../tests/reconciliation/results.md#the-notice-after-three-new-examples), December 2026).
- Rankings have one more column, and the agent already leaves columns out of some of them.
- The published score, 15 of 20, belongs to the version before this change. The new version needs a final test with 20 new questions, approved by Juani, some of them asked as the manager of one state (decision 0009). Until then `prod` keeps the version before.
- The final test runs before the end of January 2027, when the free use of Genie ends (risk R9).
