# 0029 — Each answer says which customer states it covers

## Status

- Decided by Juani, December 2026: the change below, applied in `dev` first, with two test rounds at most.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences, and the exact text of the rules in `src/genie/`.
- Changes decision 0009: the agent that goes to `prod` is no longer the version of the first final test, and there is a second final test.
- Changes decision 0027: for this change only, stage 3 also writes in `src/semantic/` and `src/genie/`, and in `evaluation/` the 20 new questions and their results. The test follows step 5 of the `stage-evaluation` skill.
- The ten KPIs, their rules, the questions and their answer keys stay the same.

## Context

A manager sees only their own states (decision 0017), and nothing in the answer said so. Two cases:

- The manager of Rio de Janeiro asked for the sales of October 2017. The agent gave the number of that state and called it "the total". With every state it is almost seven times as much ([both numbers](../../tests/reconciliation/results.md#the-states-behind-each-number), December 2026). The number is right for that reader, and the sentence is not.
- The manager of Paraná asked about São Paulo. In Chat mode the agent answered that every order there had been canceled or unavailable. In Agent mode it said that there were no sales, and only then that the reader sees Paraná alone ([conversation C4.3](../../evaluation/results/2026-12-27-r06.md), December 2026). São Paulo had sales, and this reader cannot see them.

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
   | Nothing matched | `no match: check the name, the period and your access` |

2. Every query of the agent returns it, except when every row has its customer state in a column. In a ranking or a share of the total it comes from the total, the same in every row.
3. The sentence with the number names those states, and never says "the total" without them. When the value changes from row to row, the table shows it.
4. Zero orders have two meanings, and the column tells them apart. With a state, every order was canceled or unavailable. With `no match`, the name does not exist, it had no orders in that period, or it is outside the states of the reader. The agent then answers with one fixed sentence that gives these three reasons.

## Consequences

- The value counts the states of the orders that the query read, and not the access of the reader. A category sold in 26 states says `26 states`, also to a person who sees every state. In a trend it can change from one month to the next: August 2018 has 26 ([results](../../tests/reconciliation/results.md#the-states-behind-each-number), December 2026).
- Canceled and unavailable orders count for the value. Without them, a seller who lost every order would look like a name that does not exist.
- It is not a guarantee. In the [second test round](../../tests/reconciliation/results.md#two-rounds-of-questions) (December 2026), both readers called the states right in 21 of 21 answers in Chat mode and in 18 of 21 in Agent mode. In Agent mode a manager of RJ can still read that the data only includes sales from Rio de Janeiro.
- The column itself was in the 75 answers of the two rounds that ran a query. When the sentence is wrong, the table next to it says which states the number covers.
- Rankings have one more column, and the agent already got some of their columns wrong. In the second round one ranking by freight showed the share of the freight, and not of the product revenue.
- Two rules of the prompt can still give a wrong sentence, and the two rounds covered neither case. A list that is truly empty, such as a ranking with a minimum that nobody reaches, also gets the fixed sentence, and its three reasons do not fit. And when an unofficial calculation finds nothing, one rule asks for the notice and another one for the fixed sentence alone. Juani decided in December 2026 to leave them as known limits, because a change now would take an untried version to the final test.
- The published score, 15 of 20 in Chat mode ([final test](../../evaluation/results/2026-12-27-r04.md), December 2026, version `8ee5c88`), belongs to the version before this change. The new version needs a final test with 20 new questions, approved by Juani (decision 0009). Some of them are asked as the manager of one state. Until then `prod` keeps the version before. **Done in December 2026: 15 of 20 again, with other questions, and this version is in `prod` (decision 0030).**
- The final test runs before the end of January 2027, when the free use of Genie ends (risk R9).
