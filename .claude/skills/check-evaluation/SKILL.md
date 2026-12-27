---
name: check-evaluation
description: Checklist for gate G2 (Evaluation) of the Databricks AI Analyst project. Use when verifying the question set, the SQL answer keys, the benchmark rounds, the tuning of the Genie Agent or the published score before Juani decides the gate.
---

# G2 checklist: Evaluation

Answer each item with the file that proves it. An item without proof is not passed. Items marked **B** are blockers.

You cannot run SQL or Git. When an item needs the history of a file, ask the project manager for it.

To check only the question set, before the first round, use items 1 to 12.

## Question set

1. **B** `evaluation/questions.yaml` has the questions of decision 0023, by type and by set. Count them.
2. **B** The two phrasings of each question are in the same set.
3. **B** No question repeats one of `space.yml`, `sql_examples/` or `tests/reconciliation/results.md`, in its words or in its calculation with the same filter.
4. No two questions of the set ask for the same number, apart from the two phrasings of one question.
5. The two phrasings differ in the words, and not only in the language.
6. The languages follow decision 0019 and the split Juani approved. Each question in Portuguese or Spanish has its English translation.
7. The out of scope questions cover different reasons, and the data really cannot answer them.

## Answer keys

8. **B** Every question with a number has an SQL answer key that uses the measures of the metric views and rewrites no KPI.
9. **B** Each key answers its question: the same period, filter, split and number of rows as both phrasings.
10. Each key was run, and compared with a second query on gold. The file or the pull request says so.
11. Each note says what the text must hold and which extra columns are acceptable. No note is easier than "What counts as correct" in decision 0023.
12. **B** The pull request of the set is separate, marked `[read]`, and was merged before the first round. Before the first round, check only that it is separate and marked.

## Rounds

13. **B** Each run has its own file in `evaluation/results/`, with date, commit, mode, set and one line per question. No file changed after its merge.
14. **B** No approved key changed without a gate approval, and no target changed without a decision record.
15. **B** The final test ran once, in Chat mode, on a version that did not change after the last tuning round. If a run was started again, the file says why.
16. **B** Nothing in `src/genie/` comes from a final question: not an example, an instruction, a synonym or a suggested question.
17. **B** Every failed final test is in `evaluation/results/`, its questions moved to the tuning set, and the new ones were approved before the next final test.
18. There were at most two rounds on the tuning set, or the file says why there were more.
19. After the final test, `round` in `questions.yaml` is `tuning` again.

## Verdicts

20. **B** For each question, the value of the agent and the value of the key agree with the final verdict. Check all the final ones and a sample of the others.
21. **B** Every disagreement between the number, the judge and the project manager shows both verdicts and the reason. In doubt, the answer is wrong.
22. **B** An unofficial calculation without the notice, or an official KPI with it, is a wrong answer.
23. The file says what the judge cannot do, as the trial showed, and who read the answers in its place.
24. The totals by type are the sum of the lines.

## Score

25. **B** Each target of decision 0023 is compared with the final test only, by type, with its count.
26. **B** The README shows the same score as the results file, with the count, the month, the version, the mode and a link. It explains each error.
27. The score in Agent mode is marked as information, and does not count for the gate.
28. No sentence is stronger than the evidence: 20 questions are a small test, and two phrasings are not two independent proofs.
29. **B** No file holds a workspace address, an ID of a conversation or a run, an e-mail, or a customer code.

## Agent and access

30. `access_checks` ran after the last change in `src/genie/`, and `tests/access/results.md` or the results file names that commit.
31. No KPI rule changed in this stage. If one did, Juani approved it and `quality_checks` ran again.
32. What the agent still does wrong is written as a known limit, in the results file or in the README.
33. The open questions of G2 in `docs/gates.md` are answered or moved to a later gate with a reason.
