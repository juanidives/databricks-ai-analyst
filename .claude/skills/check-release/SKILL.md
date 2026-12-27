---
name: check-release
description: Checklist for gate G3 (Agent and app) of the Databricks AI Analyst project. Use when verifying the chat app and its checks, the new final test, the prod target, the access of the business users, the GitHub workflows, the README or the demo before Juani decides the release.
---

# G3 checklist: Agent and app

Answer each item with the file that proves it. An item without proof is not passed. Items marked **B** are blockers.

You cannot run SQL, Git or the app, or watch a video. The project manager gives you, with the task: the draft of the gate record, the text and the label of the pull requests, their merge dates, the `git log -p` of `agent/`, `src/genie/`, `src/semantic/`, `evaluation/`, `tests/`, `scripts/`, `resources/`, `databricks.yml` and `.github/workflows/`, the log of the last run of each workflow, the list of apps in Databricks, still images of the video, and the date and the verdict of the security audit. Without them, the items that need them are not passed.

To check only the app, before the tuning round, use items 1 to 9.

## The app

1. **B** Decision 0009 is no longer pending. It names the tool, the model if there is one, how the app is deployed and whether tracing is on, with what the deploy test showed.
2. **B** The app asks Genie in Chat mode with the identity of the person who asks. Without that identity it does not answer, and no path in the code uses the identity of the app in its place (decisions 0017 and 0027).
3. **B** Code that reads the query adds the notice and the formula to an unofficial calculation, and never leaves them on an official KPI (decisions 0022 and 0026).
4. **B** Code compares each sentence about a trend with the table, and a sentence that the table denies does not reach the reader (decision 0026).
5. The two checks and every message of the app work in Portuguese, English and Spanish, and the suggested questions are in Brazilian Portuguese (decision 0019).
6. Each check has tests with answers where it must act and answers where it must not. The pull request counts, for each check, the errors it missed and the right answers it changed.
7. **B** No KPI rule and no second list of KPIs is written in `agent/`. The code changes nothing else in an answer, or a decision record says so.
8. **B** The app never prints, logs or saves a token. It saves no question or answer of a reader, except in traces that a decision record accepts, with who can read them.
9. Dependencies are locked, and each one is used.

## The new final test

10. **B** `evaluation/questions.yaml` has 70 questions: 50 for tuning and 20 new ones for the final test, with the types of decision 0023. After a failed final test, the 70 are for tuning. The new ones pass items 2 to 11 of `check-evaluation`, and decision 0019 records their languages.
11. **B** Juani merged the new questions before the tuning round. No question, key, note or target changed after that without his approval.
12. **B** No new question reached the agent before its final test, and nothing in `src/genie/` or `agent/` comes from one.
13. **B** There was at most one tuning round before the final test, and each run on the tuning or the final set has its own results file, also one that stopped.
14. **B** The final test ran once, through the app. Nothing in `agent/`, `src/genie/` or `src/semantic/` changed between the tuning round and the test, and the results file names the version of the app and of the agent.
15. **B** Every verdict follows items 21 to 25 of `check-evaluation`. Check the 20 answers.
16. The results file says, for each answer, what the code changed.
17. **B** Each target of decision 0023 is compared with the final test, by type, with its count. A target that is not met is written as not met.
18. The five behaviors that stage 2 did not measure (G3 question 3) each have a question, an expected answer written before, and the answer of the app, in the results file of the tuning round. What failed is a known limit.
19. After the final test, `round` is `tuning` again. `access_checks` ran after the last change in `src/genie/`.

## Access and `prod`

20. **B** `tests/access/results.md` shows what a second login gets in `prod` as a manager, as the Board and outside the list: in gold, with the customer codes masked, in the metric views, through the agent and through the app. If the test was not possible, the draft of the gate record says so and no business user has permission.
21. **B** The permissions in `resources/` are the ones of the table in decision 0017, in the `prod` target only. Nothing on the access schema, landing, bronze or silver, and nothing in `dev`.
22. **B** The identity of the app has no permission on the data or on the agent (decision 0027).
23. **B** `quality_checks` passed in `prod`, and the results name the commit.
24. **B** No KPI rule changed in this stage: `src/semantic/` is the same.
25. The version in `prod` is a commit of `main`. The pull request lists the steps of the README, run in their order, with the result of each one. The README says what was not tested, such as an empty workspace.
26. Every resource is in the bundle, or a decision record names the exception. At most three apps exist, and the test app of step 1 is gone or has a use.
27. The draft of the gate record says who reviews the questions of the readers, where and from when (decision 0022).

## Workflows

28. **B** A decision record says whether GitHub holds a credential of Databricks, replaces that part of decision 0021, and matches the workflows.
29. **B** No workflow of a pull request can reach a credential, unless that record accepts it by name. `pull_request_target` is not used, `permissions` is minimal, and each outside action is pinned to a commit. If a job uses a credential, only `main` can start it, and only after Juani approves the run.
30. **B** The logs show no workspace address, e-mail or ID.

## README, images and demo

31. **B** The README shows the score of the agent alone and the one of the app, equal to the results files, each with its count, month, version, mode and link.
32. **B** No sentence says that the app improved the score without saying that the questions are different and few.
33. The README names the known limits of the app, with the two errors that have no planned fix (decision 0026).
34. **B** No file, pull request, image or still of the video shows an e-mail, a workspace name or address, an account ID, the ID of a conversation, or the code of an order or a customer. No image shows the address bar.
35. The video shows real answers of the published version. The draft of the gate record says that Juani watched it in full.
36. Every number and claim, also inside an image, has its evidence in a file.
37. The stages, the list of skills, the structure, the diagram and the steps to reproduce include the app. The README says that the app is not online all the time.

## Closing

38. **B** A security audit of both repositories ran after the last change in `agent/`, `scripts/`, `resources/`, `databricks.yml` and the workflows, with no critical finding. Each high finding is fixed, or the draft of the gate record says that Juani accepted it, without its details.
39. No file in the public repository holds the content of an audit report.
40. Each piece of the app has a reason that a business reader would follow. List any piece more complex than what it gives the reader.
41. The open questions of G3 in `docs/gates.md`, and what decision 0019 left open about category names, are answered or moved with a reason.
