---
name: stage-agent
description: Runs stage 3 (Agent release) of the Databricks AI Analyst project, from the five conversations with the agent to the version in prod that business users can ask in Genie, published with its README and demo. Use for any work on the conversations, the prod target, the permissions of the business users, the second login, the GitHub checks, the README or the demo video before gate G3.
---

# Stage 3: Agent release

Goal: business users can ask the agent in Genie, in `prod`, each with their own access, and a visitor understands the project from its README. Gate G3 closes when the access is proven with a second login (or no business user has permission), the README and the demo are ready, and the security audit has no critical finding.

There is no app and no orchestrator (decision 0009). The agent changes once in this stage, so that each answer says which customer states it covers (decision 0029). That version goes to `prod` only after a second final test. Until then the published score belongs to the version of the first one.

Writes only in `.github/workflows/`, `README.md`, `docs/images/`, `evaluation/`, `databricks.yml`, `resources/` and the results in `tests/` (decisions 0009, 0021 and 0027). In `src/semantic/` and `src/genie/` it writes only what decisions 0029 and 0031 say, and in `src/platform/`, `scripts/prebuild.py` and `tests/access/` only what 0031 says. The project manager writes the decision records and the gate record.

## Before you start

- Load `databricks-core` and the skill of each step (table below). They hold the technical know-how; this file holds the order and the rules.
- Use the CLI profile Juani chose, always with `--profile`. If he has not chosen one in this session, ask.
- Read decisions 0009, 0010, 0017 to 0024 and 0026 to 0031, risks R2, R9 and R10, and the open questions of G3 in `docs/gates.md`.
- The free use of Genie ends at the end of January 2027 (risk R9). Steps 1 to 3 and the video finish before that date. If they cannot, tell Juani as soon as you know, with the cost.

## Steps

A step waits for the merge of the one before, except step 4, which waits for none. `[quick]` and `[read]` follow decision 0003.

| # | Step | Branch | Label | Stops for Juani | Databricks skill |
| - | ---- | ------ | ----- | --------------- | ---------------- |
| 1 | Five conversations | `g3/conversations`, then `g3/conversations-results` | `[read]` | Approves the questions by merging, before they are asked | `databricks-genie-agents` |
| 2 | `prod` and the second login | `g3/prod`, then `g3/prod-results` | `[read]` | Go for the deploy and for each permission | `databricks-dabs`, `databricks-unity-catalog` |
| 3 | The states in the answers and the second final test | `g3/states-covered`, `g3/new-questions`, `g3/second-final`, then `g3/prod-states` | `[read]` | Approves the new questions by merging, before the test. Go for the change of role and for the deploy to `prod` | `databricks-genie-agents`, `databricks-metric-views` |
| 4 | Checks in GitHub | `g3/workflows` | `[read]` | Reads the workflow | `databricks-dabs` |
| 5 | README, images and demo | `g3/readme` | `[read]` | Records the video, and merges | none |
| 6 | Security audit and gate record | `g3/gate` | `[quick]` | Decides G3 | none |

Run the `security-auditor` after the merge of steps 2 and 4, before the next step starts.

### 1. Five conversations

The final test asked single questions, and people have conversations. This step shows how the agent follows one. It is not a score, it has no target, and nothing is adjusted after it (decision 0009).

- Write five conversations of three questions in `evaluation/conversations.yaml`. The second and the third question depend on the one before, in the short words people use, such as "e em 2017?".
- Each conversation also covers one behavior that stage 2 did not measure (G3 question 3): the advice, a tie, a table that is not one of the sources, a reader who sees only some states, and the refusal of a profit margin.
- Each question has its language, its English translation, what a right answer says and, when it has a number, an SQL answer key. Run each key. None repeats an SQL example or a question of the set with the same filter.
- Bring Juani how many conversations go in each language. The proposal is three in Portuguese, one in English and one in Spanish.
- After his merge, check that the agent in Databricks is the one of the repository, and that nothing in `src/genie/` changed since the final test (`8ee5c88`). Then ask each conversation once in Chat mode and once in Agent mode, each time as a new conversation. Try the tool first with a question of `evaluation/trial.yaml` and a second one after it, in both modes. If Agent mode does not take a second question through the API, tell Juani before you go on.
- For the reader who sees only some states, give your login the role of manager of one state in `dev`, as `access_checks` does, and ask nothing else meanwhile. Put the technical role back at once, also when something fails, and check it.
- Two readers, as in decision 0024. Save your reading before you launch the `verifier`. No script compares the numbers here, so tell it: both readers compare each number with its answer key, by "What counts as correct" in decision 0023. Each question has an ID, such as `C1.2` for the second question of the first conversation, and the `verifier` answers with it.
- The results go in a new file of `evaluation/results/`, named like a round. It follows "The results file" of `stage-evaluation`, by conversation and by mode, with the count of right answers, the sentence "not a score", and the commit of `conversations.yaml`. Its merge comes before the first question. What failed is a known limit, and it goes in the README in step 5.

### 2. `prod` and the second login

- `prod` is deployed from `main` only (decision 0027). So this step has two pull requests: `g3/prod` with the permissions, merged before the deploy, and `g3/prod-results` with the evidence.
- Deploy to `prod` for the first time by following the steps of the README, in their order, without a shortcut. It is also the test of the rebuild (G3 question 2). Write each step and its result in the pull request, and fix the README where one failed. It does not test the upload of the files or an empty workspace: say so.
- Never run the pipelines of `dev` and `prod` at the same time: Free Edition allows one active pipeline per type.
- Juani writes the access list of `prod` himself. No e-mail goes into a file, a pull request or a screenshot.
- Run `quality_checks` in `prod`, and add its result to `tests/reconciliation/results.md`.
- The permissions follow the table of decision 0017 and live in `resources/`, in the `prod` target only: read the schema of the project in `prod_semantic`, and use the agent. The entry to that catalog is in `src/platform/catalogs.sql`. Nothing on any other catalog (decision 0031). `tests/access/permissions.py` checks the catalogs, with `quality_checks`. It does not read the agent: read back who can use the agent of `prod`, and write it in `tests/access/results.md`, without names of people.
- They go to the group `business_<project>`, because an e-mail cannot be in a file. Check first that Free Edition lets you create one that Unity Catalog accepts. If it does not, no business user gets permission: bring Juani the options, and write it in the draft of the gate record. Check also that the bundle can give the group the use of the agent and of a SQL warehouse, which the reader needs to ask.
- Juani creates the second login and puts it in the group, alone. Its permission is part of the test, and no business user enters the group until the test passes (decision 0017). It reads the metric views and the other views of `prod_semantic`, is refused on every other catalog, and asks the agent, first as a manager of one state, then as the Board and then outside the list. Compare it with `tests/access/results.md`, and add the result there.
- A run of the second login proves something only when Databricks computes the answers. After a change of permissions, ask with new queries, and check in the query history that the answers did not come from the cache. Report also the runs that failed at the first try (decision 0028).
- Start each test of the second login with the SQL warehouse stopped, and let it ask first. The technical role asks nothing until the second login has finished: one query of the technical role can make the next ones of the second login pass, and the test then hides a refusal ([access results](../../../tests/access/results.md#the-second-login-on-the-version-with-the-states)).
- Done in December 2026: decision 0031 went to `dev` first, and the old group `business_users` is deleted. To repeat it in another workspace: run `src/semantic/categories.view.sql` by hand, with the names of the two schemas written in, deploy, run `metric_views`, and then `quality_checks` and `access_checks`. Ask the agent a few questions that name a category in the words people use, in Portuguese and in English, and write in `tests/reconciliation/results.md` whether it recognized them. Only then `prod`, in the same order, without `access_checks`. Before that deploy, and with Juani's go for each step: create `business_olist`, move the second login into it, give the group the entry to `prod_semantic`, and take away every permission of any older group of business users. Until those are gone, the permissions task of `quality_checks` fails in `dev` too, because it reads every catalog.
- If Free Edition does not allow a second login, no business user gets permission. Bring Juani the options, and write in the draft of the gate record what is not proven.
- Write the query that counts the questions by mode in `evaluation/mode_usage.sql`, on `system.access.audit`, and run it. It returns the month, the mode and the count, and names nobody. Put its result in the pull request.
- Check that the agent of `prod` is the one of the final test: the same instructions, SQL examples and metric views, read back from Databricks. Write it in `tests/reconciliation/results.md`.
- Bring Juani how the readers learn what the data team recommends (decision 0009), and that the data team can read the conversations of the agent ([documentation](https://docs.databricks.com/aws/en/genie-agents/monitor)). It is a message to each reader, and not a rule of the prompt.
- From the first business permission on, the data team reviews the questions people ask (decision 0022) and the mode they use (decision 0009). The questions and the answers of the readers can hold personal data: they stay in Databricks, and nobody copies them into a file, a log or a pull request.

### 3. The states in the answers and the second final test

- The change of decision 0029 is in `dev`, with its two test rounds in `tests/reconciliation/results.md`. There is no third round: what still fails is a known limit.
- Write 20 new questions with their answer keys, by step 1 of `stage-evaluation` and the table of decision 0023. None repeats a question of "Two rounds of questions" in the results, or of `evaluation/conversations.yaml`.
- Some questions are asked as the manager of one state. Bring Juani which ones, the state, and how the test gives that role and takes it back. The answer key of such a question names the state, so it gives the same number with any role that sees that state. With the login in that role, do the three passes together: Chat mode, the benchmark and Agent mode. When the benchmark run has finished, put its own role back and check it. Ask for the go once, for the whole test, with its end. The results file says that the login has its own role again.
- After his merge, run the final test once by `stage-evaluation`: "Before each round", "Final test (step 5)" and "After each round". Chat mode gives the score, and Agent mode is for information.
- Bring Juani the score before the reasons. With his go, deploy to `prod` from `main`, in the order of the README, and run `quality_checks`. A deploy updates the agent before the job adds a new column to the metric views. So after the job, read back the `column_configs` of the agent and compare them with the ones of `scripts/prebuild.py`. In December 2026 the ones of the new column were missing, and a second deploy found nothing to change. If they differ, tell Juani before you update the agent in another way. Check that the agent of `prod` is the one of this test, and that the second login, as the manager of one state, still sees only that state and reads it in the answer, tested as step 2 says. Write both in the results of `tests/`.

### 4. Checks in GitHub

- `pr.yml` runs what needs no Databricks: it assembles the agent with `scripts/prebuild.py`, which reads the YAML files and the SQL examples, and runs the tests of the guards. No new script or dependency. It holds no credential (decision 0009). Juani starts each deploy on his computer.
- `permissions` is minimal, each outside action is pinned to a commit, and `pull_request_target` is not used.
- The logs of a public repository are public. Read the log of the first run before you call it done.

### 5. README, images and demo

- The README tells the final design: each decision with its reason and its effect. It does not tell the order in which the ideas came. It never says that something was decided earlier than it was: the decision records keep the dates.
- It is a business case for people who hire or lead data teams. It shows how Juani leads: the decisions, the governance of the KPIs, the measured quality, the cost and the risks.
- Add a table with the roles of a data team that would build this (data engineer, BI developer, data scientist), what each one delivers and what Juani decides. It says that in this project AI agents did that work.
- Show the score in both modes, each with its count, month, version and link, the errors next to it, and what the five conversations showed.
- Update the status of the stages, the list of skills, the structure and the steps to reproduce.
- Write the script of the video for Juani: a real conversation in Genie, in `prod`, with a follow-up question, an unofficial calculation with its notice, a question that the data cannot answer, and one known limit with what the data team does about it. The script also says what can never be on the screen: the address bar, an e-mail, the workspace name, the code of an order or a customer.
- Juani records it, watches it in full and chooses where to publish it. Take still images from it with `ffmpeg` for the `verifier`, and keep them out of the repository.

### 6. Close the stage

- Check that each question of G3 has its answer in `docs/gates.md`.
- Run the `security-auditor` on both repositories, and give it the list of apps in Databricks. Its report stays in `private/`. A critical finding stops the gate.
- Write the draft of the gate record before the review: the known limits, what is not proven, who reviews the questions of the readers, where and from when (decision 0022), and what Juani confirmed, such as that he watched the video, accepted a finding, or that only the second login is in the group.
- Give the `verifier` that draft and what it cannot see: the text and the label of the pull requests, their merge dates, the `git log -p` of `src/`, `evaluation/`, `tests/`, `scripts/`, `resources/`, `databricks.yml`, `.claude/settings.json` and `.github/workflows/`, the log of the last run of each workflow, the list of apps in Databricks, the still images of the video, and the date and the verdict of the audit.
- Follow "Stages" in `CLAUDE.md`: verifier with `check-release`, fixes, gate record, then Juani's decision.

## Rules

- `databricks bundle validate` before every deploy. Deploy to `dev`, and to `prod` only from step 2 on, with Juani's go.
- Ask Juani before you change `databricks.yml`, `resources/`, `scripts/`, `evaluation/score.py`, `pyproject.toml` or `uv.lock`, with a tool or a command (decision 0002).
- An approved question, key, note or target changes only as `stage-evaluation` says.
- No order number, customer code or row about a single order goes into a file, also when it comes in an answer of the agent.
- Every published number carries its count, its month, its version and a link.
- A new idea goes to "Later" in `docs/pipeline.md`, unless Juani decides otherwise (risk R6).
- When a step can be simpler and give the reader the same answer, choose the simpler one.
