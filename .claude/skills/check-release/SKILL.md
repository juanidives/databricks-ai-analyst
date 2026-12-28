---
name: check-release
description: Checklist for gate G3 (Agent release) of the Databricks AI Analyst project. Use when verifying the five conversations, the prod target, the access of the business users, the GitHub checks, the README or the demo before Juani decides the release.
---

# G3 checklist: Agent release

Answer each item with the file that proves it. An item without proof is not passed. Items marked **B** are blockers.

You cannot run SQL or Git, open Genie or watch a recording. The project manager gives you, with the task: the draft of the gate record, the text and the label of the pull requests, their merge dates, the `git log -p` of `src/`, `evaluation/`, `tests/`, `scripts/`, `resources/`, `databricks.yml`, `.claude/settings.json` and `.github/workflows/`, the log of the last run of each workflow, the list of apps in Databricks, still images of the demo, and the date and the verdict of the security audit. Without them, the items that need them are not passed.

## The agent and the conversations

1. **B** After the first final test (`8ee5c88`), `src/genie/` changed only for decision 0029, and a second final test with 20 new questions measured that version before it went to `prod` (decisions 0009, 0023 and 0029). After the second test only the source of the category names changed, from a gold table to the view `categories` with the same content (decision 0031), and `tests/reconciliation/results.md` shows that the agent recognized the categories in `dev` before it went to `prod`. That test passes items 1 to 25 of `check-evaluation`, and its results file says that the login has its own role again.
2. **B** `evaluation/conversations.yaml` has five conversations of three questions, and Juani merged them before they were asked: the results file names the commit, and the merge dates you were given show the order.
3. Each question says what a right answer holds, and each number has an SQL answer key. The five behaviors of G3 question 3 are covered.
4. **B** Each conversation was asked once in each mode, on the version of the first final test. The results file has the answers, the two readings (decision 0024) and every error in business words.
5. **B** The file and the README give the count and say that it is not a score. After the conversations the agent changed only for decision 0029, and what still fails is a known limit.

## Access and `prod`

6. **B** `tests/access/results.md` shows what a second login gets in `prod`, on the catalogs of decision 0028, as a manager, as the Board and outside the list, in the metric views, in the view `categories` and through the agent, and that it is refused on every other catalog (decision 0031). If the test was not possible, the draft of the gate record says so, and that Juani confirmed that no business user has permission.
7. **B** The permissions of the business group in `resources/` are the ones of the table in decision 0017, in the `prod` target only. The data team has one permission there, to read gold, in both targets (decision 0031). The entry to the catalog `prod_semantic` is in `src/platform/catalogs.sql`. Nothing on any other catalog (decision 0031). Read back from Databricks: `tests/access/permissions.py` passed in `prod` after the last change of permissions, and it covers every catalog. The permissions of the agent in `prod` give its use to the business group, and nothing to anyone else than its owner and the administrators.
8. **B** `quality_checks` passed in `prod` on the version of the second final test, and again after decision 0031 was applied, and the results name each commit.
9. **B** No KPI rule changed in this stage: `src/semantic/` has one new measure in each metric view, `states_covered`, which is not a KPI (decision 0029), and one view without KPIs, `categories` (decision 0031). Nothing else is different in the YAML files.
10. The version in `prod` is a commit of `main`. The pull request lists the steps of the README, run in their order, with the result of each one. The README says what was not tested, such as an empty workspace.
11. Every resource is in the bundle, or a decision record names the exception. No app is left in Databricks. `tests/reconciliation/results.md` says that the agent of `prod` is the one of the second final test, with `categories` as the source of the category names (decision 0031).
12. `evaluation/mode_usage.sql` counts the questions by mode and names nobody. The pull request shows its result.
13. The draft of the gate record says who reviews the questions of the readers, where and from when (decision 0022), and how the readers learn what the data team recommends (decision 0009).

## Checks in GitHub

14. **B** No workflow holds a credential of Databricks (decision 0009).
15. **B** `pull_request_target` is not used, `permissions` is minimal, and each outside action is pinned to a commit.
16. **B** The logs show no workspace address, e-mail or ID.

## README, images and demo

17. **B** The README shows the score in Chat mode and in Agent mode, equal to the results files, each with its count, month, version and link. It explains each error of Chat mode, the mode of the published score. The score is the one of the second final test, and the first one is shown as the score of the version before.
18. **B** The README and the decision records agree. The README tells the final design and never says that something was decided earlier than its record shows.
19. **B** The README says that AI agents did the work. No sentence or table presents it as the work of a human team.
20. The README names the known limits, and what the data team recommends and watches (decision 0009).
21. **B** No file, pull request, image or still of the demo shows an e-mail, a workspace name or address, an account ID, the ID of a conversation, or the code of an order or a customer. No file or pull request holds a question or an answer of a reader (decision 0022). No image shows the address bar.
22. The demo in the README shows real answers of the published version, in a conversation (decision 0010). The text next to it says what was cut and that the answers can change. The draft of the gate record says that Juani watched it in full.
23. Every number and claim, also inside an image, has its evidence in a file.
24. The stages, the list of skills, the structure, the diagram and the steps to reproduce are the ones of the final version.

## Closing

25. **B** A security audit of both repositories ran after the last change in `src/`, `scripts/`, `resources/`, `databricks.yml`, the workflows, `.claude/settings.json`, `tests/access/` and `evaluation/score.py`, with no critical finding. A short audit of the later changes counts. Each high finding is fixed, or the draft of the gate record says that Juani accepted it, without its details.
26. No file in the public repository holds the content of an audit report.
27. Each piece of the project has a reason that a business reader would follow. List any piece more complex than what it gives the reader.
28. The open questions of G3 in `docs/gates.md`, and what decision 0019 left open about category names, are answered or moved with a reason.
