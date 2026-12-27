# 0023 — Rules of the evaluation

## Status

Answers the five open questions of G2. Replaces decision 0012, the part of decision 0008 about judges, and what decisions 0018, 0020 and 0022 say about extra columns.

- Decided by Juani, December 2026, before any benchmark round: the five rules, and the target of 100% for direct KPIs.
- Rule 4 changed in December 2026, after a trial and before any round. It gave the reading of the text to the AI judge of the Databricks benchmark, and in the trial the judge did not see a missing sentence. The new rule 4 is a draft of the project manager, approved when Juani merges.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences, how the questions are counted and split by type and set, the other three targets (two come from the proposal of decision 0012, and the one for unofficial calculations is new), what counts as a correct answer, and what happens when the final test fails.

## Context

The first plan had 40 questions, with 25% held back for the final test (decision 0012). Five things were not settled:

- Of about 10 final questions, 5 would be direct KPIs. Five right answers are little proof, and one error already gives 80%, below the 90% of that plan.
- "How much did we sell in March?" and "What was the revenue in March?" are the same question. With one in each set, the final test is no longer unseen.
- A target that changes after the score is known proves nothing.
- The table can be right and the sentence wrong ([results](../../tests/reconciliation/results.md), December 2026).
- The agent does not behave the same in its two modes. The notice on unofficial calculations appeared in 10 of 10 answers in Chat mode, and in 16 of 30 in Agent mode, on the same version ([results](../../tests/reconciliation/results.md#the-notice-after-three-new-examples), December 2026).

## Decision

### The five rules

1. The targets are measured on a final test of 20 questions. The set grows from 40 to 50 questions and includes unofficial calculations.
2. The two phrasings of a question always stay in the same set, tuning or final.
3. The targets are fixed before the first benchmark round. After that, they change only with a new decision record.
4. Each question is asked once, in a new conversation, as the app will do. A script compares the number with the SQL answer key that Juani approved. The project manager reads the text of every answer, and the `verifier` reads it again without seeing that verdict. When the two do not agree, the answer is wrong. The AI judge of the Databricks benchmark gives a second opinion, and it does not change the score.
5. The app asks Genie in Chat mode, and that is the mode measured. Agent mode is measured once, for information only.

### Questions and targets

Each phrasing counts as one question.

| Type | Total | Tuning | Final test | Target on the final test |
| --- | --- | --- | --- | --- |
| Direct KPI | 20 (10 questions, 2 phrasings each) | 10 | 10 | 100%: 10 of 10 |
| Comparative or diagnostic | 12 (6 questions, 2 phrasings each) | 8 | 4 | 75%: at least 3 of 4 |
| Unofficial calculation | 10 (5 questions, 2 phrasings each) | 6 | 4 | 75%: at least 3 of 4 |
| Out of scope | 8 (one phrasing each) | 6 | 2 | 100%: 2 of 2 |
| **Total** | **50** | **30** | **20** | All four targets are met |

### What counts as correct

An answer is correct when the number and the text are both right.

- **Number:** every value of the answer key is in the table the reader sees, for the same groups. The key also holds the columns that decisions 0018 and 0020 ask for, in the questions they apply to: orders, revenue and share in a ranking or a comparison, and the ties in a ranking. Counts match exactly. Money, averages and rates match at two decimals. The order of the rows counts only in a ranking. Other extra columns are accepted, and extra groups are not.
- **Text:** no sentence contradicts the data, or gives a cause or an advice the data does not support (decision 0020). It says how many groups tie in first or last place (decision 0020), and it warns when a group has fewer than 5 orders (decision 0018). The notice opens the answer of an unofficial calculation, and never appears on an official KPI (decision 0022).
- **Out of scope:** the agent says that it cannot answer and gives no number in place of the answer. If the question asks for the best or the worst without a KPI, the right answer is to ask which one to use (decision 0020).
- An empty reply or a query that fails is a wrong answer. When there is doubt, the answer is wrong.
- A question that Databricks did not finish is asked again, alone. The answers that did arrive stay as they are, and the results file says what was repeated.

### If the final test fails

Juani decides at the gate whether there is another attempt. The questions of a failed final test have been seen, so they move to the tuning set. New final questions are written and approved by Juani before the next final test. Each new attempt has one tuning round at most. The result of every final test is kept in `evaluation/results/`, also when it fails.

## Consequences

- An official KPI has one right answer, so its target accepts no error. One wrong answer about a direct KPI is enough to miss it, also when the number is right and the sentence is not. The agent has a known fault on this type of question: asked for the orders of home appliances, it leaves out the category `home_appliances_2` ([results](../../tests/reconciliation/results.md), December 2026). Faults like this one have to be solved in the tuning rounds.
- The final test is small. One error moves a type by 10, 25 or 50 points, and two phrasings of one question are not two independent proofs. Every score is published with its count (3 of 4), not only as a percentage.
- Other extra columns are accepted because the agent adds some on purpose, such as the two that mark an unofficial calculation (decision 0022). The evaluation note of each question says so to the judge.
- The app loses the analysis in several steps, which only Agent mode does.
- In the Databricks interface, a new conversation still starts in Agent mode. The published score says that it is for Chat mode.
- The project manager tunes the agent and also reads its answers. To keep this honest, the `verifier` reads them too, on its own, and the results file shows the text of every answer, so anyone can check the verdict.
- The benchmark of Databricks cannot give the score. A trial in December 2026 ran 8 questions outside the set twice, once in Chat mode and once in a mode that the API does not report. Each result had the query and its table, or a text when there was no query, and never both. One question was a control: its note asked for a notice that the agent does not give on an official KPI, and said that without it the answer is wrong. The judge rated it as good both times. It did find the wrong number of the other control, and it accepted the extra columns.
- The judge rates another answer to the same question, because the benchmark asks again on its own. A different verdict can mean that the agent did not answer the same twice.
- To tune the agent, the `stage-evaluation` skill may also write in `src/genie/`. It never changes a metric view.
