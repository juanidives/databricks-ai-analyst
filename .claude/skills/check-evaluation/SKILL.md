---
name: check-evaluation
description: Checklist for gate G2 (Evaluation) of the Databricks AI Analyst project. Use when verifying the question set, the SQL answer keys, the benchmark rounds, the tuning of the Genie Agent or the published score before Juani decides the gate.
---

# G2 checklist: Evaluation

Answer each item with the file that proves it. An item without proof is not passed. Items marked **B** are blockers.

You cannot run SQL or Git. The project manager gives you, with the task: the text and the label of the pull requests, their merge dates, and the `git log -p` of `evaluation/`, `src/genie/`, `src/semantic/` and `scripts/prebuild.py`. Without them, items 10, 12 to 18 and 31 to 33 are not passed.

To check only the question set, before the first round, use items 1 to 12.

## Question set

1. **B** `evaluation/questions.yaml` has the questions of decision 0023, by type and by set. Count them. After a failed final test, its questions are in the tuning set (item 18), and the final set is empty until Juani approves 20 new ones. For the second final test (decision 0029) the file had 70 questions, 50 of them for tuning. Since that test the 70 are for tuning (decision 0030).
2. **B** The two phrasings of each question are in the same set.
3. **B** No question repeats one of `space.yml`, `sql_examples/`, `evaluation/conversations.yaml` or `tests/reconciliation/results.md`, in its words or in its calculation with the same filter.
4. No two questions of the set ask for the same number, apart from the two phrasings of one question.
5. The two phrasings differ in the words, and not only in the language.
6. The languages follow the split recorded in decision 0019. Each question in Portuguese or Spanish has its English translation.
7. The out of scope questions cover different reasons, and the data really cannot answer them.

## Answer keys

8. **B** Every question with a number has an SQL answer key that uses the measures of the metric views and rewrites no KPI. It holds the columns that decisions 0018 and 0020 ask for.
9. **B** Each key answers its question: the same period, filter, split and number of rows as both phrasings.
10. Each key was run, and compared with a second query on gold. The file or the pull request says so.
11. Each note says what the text must hold and which extra columns are acceptable. No note is easier than "What counts as correct" in decision 0023.
12. **B** The pull request of the set is separate, marked `[read]`, and was merged before the first round, or before the test when the set is for the second final test. Before the first round, check only that it is separate and marked.

## Rounds

13. **B** Each run on the tuning or the final set has its own file in `evaluation/results/`, also one that stopped, with date, commit, mode, value of `round`, one line per question and the answers. No file changed after its merge.
14. **B** After the set was approved, no question, phrasing, set, key or note changed without the approval of Juani. An approved key changed only at a gate, named in the commit. No target changed without a decision record.
15. **B** The final test ran once, in Chat mode, on a version that did not change after the last tuning round, or on the version of the second round if decision 0025 sent the agent back to it. The second final test ran on the version of decision 0029, with no change in `src/genie/` or `src/semantic/` after `53b5ebf`. Only questions that Databricks did not finish were asked again, and the file names them.
16. **B** Nothing in `src/genie/` comes from a final question: not an example, an instruction or a suggested question.
17. **B** No final question reached the agent early: `scripts/prebuild.py` adds only the questions of the set named in `round`, and no commit put a final question in the agent before its own final test.
18. **B** Every failed final test is in `evaluation/results/`, its questions moved to the tuning set, and the new ones were approved before the next final test. A final question used for tuning was replaced in the same way.
19. There were at most three rounds on the tuning set (decision 0025), and one more for each new attempt.
20. After the final test, `round` in `questions.yaml` is `tuning` again.

## Verdicts

21. **B** For each question, the final verdict follows from the values, the text and the notice in the answers block, by "What counts as correct" in decision 0023. Check every answer of a final test, and at least 10 of each tuning round. From the second final test on, the file says which rules make an answer wrong and which ones are only style.
22. **B** The file shows the verdict of the project manager and the one of the `verifier` for every answer (decision 0024). An answer is right only when both say so, and a number that the script called wrong is right only when both changed it and said why. Every disagreement is explained.
23. **B** An unofficial calculation whose answer does not open with the notice, or an official KPI with it, is a wrong answer.
24. The file says that the judge does not change the score and that it rates another answer.
25. The totals by type are the sum of the lines.

## Score

26. **B** Each target of decision 0023 is compared with the final test only, by type, with its count.
27. **B** The README shows the same score as the results file, with the count, the month, the version, the mode and a link. It explains each error.
28. The score in Agent mode is marked as information, and does not count for the gate.
29. No sentence is stronger than the evidence: 20 questions are a small test, and two phrasings are not two independent proofs.
30. **B** No file holds a workspace address, an ID of a conversation or a run, an e-mail, an order number or a customer code, or rows about single orders or customers.

## Agent and access

31. `access_checks` ran after the last change in `src/genie/`, and the results file names that commit.
32. No KPI rule changed in this stage. If one did, Juani approved it and `quality_checks` ran again.
33. What the agent still does wrong is written as a known limit, in the results file or in the README.
34. The open questions of G2 in `docs/gates.md` are answered or moved to a later gate with a reason.
