# 0030 — The version with the states goes to `prod` with its limits

## Status

- Decided by Juani, December 2026, after the second final test: this version goes to `prod`.
- Added by Juani in December 2026, with the text of the README: point 5, and the wider check in the consequences.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences, and the move of the 20 questions to the tuning set.
- Closes what decision 0029 left open: `prod` no longer keeps the version before it.
- The ten KPIs, their rules, the answer keys and the targets stay the same.

## Context

The second final test measured the version that says which customer states each answer covers (decision 0029), with 20 new questions in Chat mode:

| Type | First final test, version `8ee5c88` | Second final test, version `a1c3c33` | Target | |
| --- | --- | --- | --- | --- |
| Direct KPI | 9 of 10 | 8 of 10 | 10 of 10 | not met |
| Comparative | 1 of 4 | 2 of 4 | at least 3 of 4 | not met |
| Unofficial calculation | 3 of 4 | 3 of 4 | at least 3 of 4 | met |
| Out of scope | 2 of 2 | 2 of 2 | 2 of 2 | met |
| Total | [15 of 20](../../evaluation/results/2026-12-27-r04.md) | [15 of 20](../../evaluation/results/2026-12-28-r07.md) | | |

- The two tests have different questions, so the same score does not say that the two versions are equally good.
- What the change was for works in Chat mode: no answer was wrong about the states, and the manager of RJ who asked about another state was not told that it had no sales.
- The errors are other ones. In the first test the five were in the text. Now four of the five are in the table: columns left out of a ranking (2), a share over the wrong total, and more categories than the question asked for. Three of those four tables came right when the benchmark of Databricks asked again.
- In Agent mode this version had [6 of 20](../../evaluation/results/2026-12-28-r08.md), and the version before had [12 of 20](../../evaluation/results/2026-12-27-r05.md), on other questions.

| Option | For | Against |
| --- | --- | --- |
| This version goes to `prod` | A manager reads which states a number covers | Two targets are not met, and errors in the table are harder to see than errors in the text |
| `prod` keeps the version before | Its errors are known, and its tables were right in the first test | A manager can take the number of one state for the total, or read that another state had no sales |
| Another tuning round | It could remove some of the errors | It needs 20 new questions and a third final test, and new rules did not remove all the errors before (decision 0026) |

## Decision

1. The version of the second final test goes to `prod`, with its limits written in this record and in the gate record. The two targets that are not met stay on record as not met.
2. The README does not change with this record. Juani decides its text separately.
3. The 20 questions of this test have been seen, so they move to the tuning set with this record. The 70 questions are now for tuning.
4. The data team keeps recommending Chat mode (decision 0009).
5. There is no other round of adjustments. This project is a case study, made to learn and to show the method. In a company, the rounds would go on until, at least, every question about the main KPIs is right.

## Consequences

- The advice "if the text and the table disagree, trust the table" protects less than before, because a table can also be wrong. The other advice, to ask the data team to check a comparison before it supports a decision, covers only part of it: two of the four wrong tables were not comparisons. So the data team now recommends that check before a ranking or a share of the total too.
- In Agent mode a manager can still read a number of their state as the one of the company. In the test, 698 orders a month in RJ were called the average "across all 27 states", and with every state it is 5,005.83.
- The two questions in Spanish were wrong in Chat mode, one in the table and one in the text. In Portuguese the same two were right. It is a small sample, and Spanish has the smaller check (decision 0019).
- A new change in the instructions, the SQL examples or the metric views needs a third final test, with 20 new questions (decision 0009).
- The deploy ran before this record was merged, with Juani's go. The evidence is in the [results](../../tests/reconciliation/results.md#the-version-with-the-states-in-prod).
- The settings of one column are missing in the agent of `prod`. The agent uses the column anyway. A deploy that updates the agent has to put them back, with Juani's go. The deploy of decision 0031 did it, in December 2026 ([results](../../tests/reconciliation/results.md#the-semantic-layer-as-the-only-source-in-prod)).
