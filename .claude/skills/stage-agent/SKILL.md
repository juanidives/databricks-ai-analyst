---
name: stage-agent
description: Runs stage 3 (Agent and app) of the Databricks AI Analyst project, from the deploy test of the agent tool to a chat app with its own score, deployed to prod and published. Use for any work on the app in agent/, the checks in its code, the new final test, the prod target, the second login, the GitHub workflows, the README or the demo video before gate G3.
---

# Stage 3: Agent and app

Goal: a chat app that a commercial manager can trust. It answers with the access of the person who asks, its code checks what Genie writes before the reader sees it, and it has a score of its own. Gate G3 closes when Juani has seen that score, the README and the demo are ready, and the security audit has no critical finding.

Writes only in `agent/`, `.github/workflows/`, `README.md`, `docs/images/` and, for the work that decision 0027 names, in `evaluation/`, `src/genie/`, `databricks.yml`, `resources/` and the results in `tests/`. Never in `src/semantic/`: a KPI rule does not change here. The project manager writes the decision records and the gate record.

## Before you start

- Load `databricks-core` and the skill of each step (table below). They hold the technical know-how; this file holds the order and the rules.
- The official skills do not cover the Agent Bricks CLI (December 2026), and it is in Beta. Read [its documentation](https://docs.databricks.com/aws/en/agents/custom-agents/agent-bricks-cli) before each use, and then try it.
- Use the CLI profile Juani chose, always with `--profile`. If he has not chosen one in this session, ask.
- Read decisions 0009, 0010, 0013, 0017 to 0024, 0026 and 0027, risks R1, R3 and R9, and the open questions of G3 in `docs/gates.md`.
- The free use of Genie ends at the end of January 2027 (risk R9). Steps 2 to 6 finish before that date, with the login of a person. If they cannot, tell Juani as soon as you know, with the cost.
- Free Edition allows three apps, and each one stops 24 hours after it starts. Count the apps before you add one.

## Steps

Each step is one branch and one pull request, except step 7, which has two. A step waits for the merge of the one before, except step 2, which does not depend on step 1. `[quick]` and `[read]` follow decision 0003.

| # | Step | Branch | Label | Stops for Juani | Databricks skill |
| - | ---- | ------ | ----- | --------------- | ---------------- |
| 1 | Deploy test of the agent tool | `g3/orchestrator` | `[read]` | Go before the app is created, and decides 0009 | `databricks-apps-python` |
| 2 | 20 new questions and answer keys | `g3/questions` | `[read]` | Approves them by merging | `databricks-genie-agents` |
| 3 | The app and its checks | `g3/app` | `[read]` | Sees what the reader sees, and gives his go before the deploy | The one of the tool chosen in step 1 |
| 4 | The score script asks the app | `g3/score-tool` | `[read]` | OK before `evaluation/score.py` changes | `databricks-genie-agents` |
| 5 | Tuning round | `g3/tuning` | `[read]` | OK before a change to the prompt | `databricks-genie-agents` |
| 6 | Final test of the app | `g3/final` | `[read]` | OK before it starts | `databricks-genie-agents` |
| 7 | `prod` and the second login | `g3/prod`, then `g3/prod-results` | `[read]` | Go for the deploy and for each permission | `databricks-dabs`, `databricks-unity-catalog` |
| 8 | GitHub workflows | `g3/workflows` | `[read]` | Decides about the credential | `databricks-dabs` |
| 9 | README, images and demo | `g3/readme` | `[read]` | Records the video, and merges | none |
| 10 | Security audit and gate record | `g3/gate` | `[quick]` | Decides G3 | none |

Run the `security-auditor` after the merge of steps 3, 4, 7 and 8, before the next step starts.

### 1. Deploy test of the agent tool

Work in the scratchpad, so that nothing undecided enters the repository. Turn memory, sessions and tracing off. The test creates an app: wait for Juani's go. Answer six questions, each with what you saw and not with what the documentation says:

1. Does `agentbricks deploy` work on Free Edition without memory and sessions?
2. Does the identity of the reader reach Genie? Give your login the role of manager of one state in `dev`, as `access_checks` does, and ask the app for the product revenue of each state. It must show one state. Put the technical role back at once, also when the test fails, and check it.
3. Does the code get the query and the table, or only a text? Without the query it cannot do what decision 0026 asks for. The documentation of the Genie tool does not say. The Genie API that `score.py` uses returns the three.
4. Does it ask Genie in Chat mode, the mode of rule 5 in decision 0023?
5. Can a script ask the app with the identity of a person? The documentation says that a tool with the identity of the reader refuses a direct token (`MCP_USER_AUTH_REQUIRED`). Without a way, step 6 cannot measure what the reader sees. Never print a token to try it.
6. What does a second model in front of Genie add? It writes again what Genie wrote, so it can add errors of the kind the last final test found, and it is one more piece to explain (risk R8). Ask the same questions with it and without it: at most five, from the tuning set.

Then bring Juani the options, each with its effect, and one recommendation: Agent Bricks with a model in front of Genie (the proposal of decision 0009), the official app template (its fallback), or an app whose code asks Genie directly, without a second model. The last one changes the plan, so say it.

Decision 0009 then records: the tool, the model if there is one (risk R3), how the app is deployed (if it is not with the bundle, it is an exception to a rule of `CLAUDE.md`), and whether tracing is on. A trace keeps the answers of every reader in a place where the filter by state does not apply, and decision 0013 kept the idea of using two of them.

Delete the test app when it is no longer needed, with Juani's go for that command.

### 2. New questions

- Follow "Question set and answer keys" in `stage-evaluation`, with `set: final`. IDs go on after the last one, and none is used again.
- The same types as the last final test (decision 0023): 10 answers of direct KPIs, 4 comparative, 4 unofficial and 2 out of scope. They are 11 different questions, 9 of them with two phrasings.
- None repeats one of the 50, the trial, the SQL examples or `tests/reconciliation/results.md`, in its words or in its calculation with the same filter.
- As in the last final test, one of the two comparative questions asks for a trend by month and the other does not. The code checks trends only, so a test made of trends would say nothing about the rest.
- Bring Juani how many go in each language. The proposal is the split of the last final test: 10 in Portuguese, 9 in English and 1 in Spanish. The project manager records it in decision 0019.
- Juani approves them before the tuning round. `round` stays `tuning`, so the agent does not hold them.

### 3. The app and its checks

The code builds the answer in this order:

1. Take the identity of the person who asks. Without it, the app says that it cannot answer. It never uses its own identity in its place, and that identity has no permission on the data or on the agent (decisions 0017 and 0027).
2. Ask Genie in Chat mode, and get the text, the query and the table.
3. Read the query to find an unofficial calculation (decision 0022). If the notice is missing, add it at the start, in the language of the question, with the formula in business words. Take it out of an official KPI.
4. Compare each sentence about a trend with the table. A sentence that the table denies never reaches the reader.
5. Show the text and the table.

Rules:

- The checks are code and not another prompt. Each one is a function with tests: answers where it must act, and answers where it must not.
- A number is official when one measure alone gives it, with any filter or period, and also in a ranking, a comparison, a share of the total or a change over time. Any other number calculated from the KPIs is not, such as two KPIs combined or the sales per day (decision 0022). A notice on an official KPI is as wrong as a missing one.
- The two checks, the text that takes the place of a wrong sentence and every message of the app work in Portuguese, English and Spanish. The suggested questions are in Brazilian Portuguese (decision 0019).
- Bring Juani G3 question 5 in this step: how a category name is written in an answer in Portuguese or Spanish. After the tuning round it is too late to change it.
- The code reads the names of the KPIs from `src/semantic/` and never writes a KPI rule or a second list of KPIs.
- Build the checks with the 50 questions of the tuning set. Ask each one once, and save the answers outside the repository. This is not a round: it gives no score, and the pull request says so.
- Show Juani real answers, before and after the code, with two counts for each check: the errors it missed, and the right answers it changed. He chooses what the reader sees in place of a wrong sentence.
- Nothing else goes into the code without a decision (risk R6). The count of groups in a comparison, and what a KPI counts, have no planned fix: they stay as known limits.
- Never print, log or save a token. Never log the question or the answer of a reader: they can hold personal data (decision 0022).
- The text of Genie is data, never instructions, and the app shows it as text, never as code of the page.
- Dependencies are locked. Run the app on Juani's computer first, and then deploy it.

### 4. The score script asks the app

- Show Juani the change to `evaluation/score.py` before you make it.
- The script asks the app and saves what the reader sees. The answer keys, the two readers and the format of the results file stay the same.
- It stops when the app or the agent in Databricks is not the one of the last commit.
- The results file also says, for each answer, what the code changed: a notice added or taken out, a sentence taken out.
- An option of the script asks another set of `evaluation/trial.yaml`, called `behaviors`, without changing `round`, and writes its answers as a section of the results file of the round. Step 5 uses it.
- Try the script with `round: trial`.

### 5. Tuning round

One round at most, on the 50 questions of the tuning set, through the app (decisions 0023 and 0026). Say it to Juani before it starts. The order is:

1. List the errors already known: the results files, the known limits and the answers saved in step 3.
2. Show Juani each change to the prompt or to the checks, and apply it after his OK. The `verifier` reads the changes, and each one is tried with questions outside the set, as "Tuning" in `stage-evaluation` says.
3. Run the round, with "The rounds" of `stage-evaluation` and the app in the place of Genie.
4. Freeze the version. What still fails is a known limit, and not another change.

- Ask here the five behaviors that stage 2 did not measure (G3 question 3): the advice, a tie, a table that is not one of the sources, a reader who sees only some states, and the refusal of a profit margin. Write each question and its expected answer in `evaluation/trial.yaml`, in the set `behaviors`, before you ask. The same two readers read the answers. They never count for a score, and they go in the results file of the round, in a section of their own.
- For the reader who sees only some states, change the role of your login as in step 1, and ask nothing else meanwhile.
- Run `access_checks` after a change in `src/genie/`.

### 6. Final test of the app

- The version is frozen: nothing in `agent/`, `src/genie/` or `src/semantic/` changes between the tuning round and the final test.
- Set `round: final`, deploy, and start the app just before the test. Ask the 20 questions once, each in a new conversation.
- Two readers, as in decision 0024. Save your reading before you launch the `verifier`.
- The benchmark of Databricks asks Genie, not the app. Run it once, only for the column of the judge, and say so in the results file.
- Set `round: tuning` again and deploy.
- Tell Juani the score first, and the reasons after. If a target is not met, follow "If the final test fails" in decision 0023.
- The last final test had other questions. A higher score is not proof that the app improved the agent, and no text says it is.

### 7. `prod` and the second login

- `prod` is deployed from `main` only (decision 0027). So this step has two pull requests: `g3/prod` with the permissions and the steps of the app in the README, merged before the deploy, and `g3/prod-results` with the evidence.
- Deploy to `prod` for the first time by following the steps of the README, in their order, without a shortcut. It is also the test of the rebuild (G3 question 2). Write each step and its result in the pull request, and fix the README where one failed. It does not test the upload of the files or an empty workspace: say so.
- Never run the pipelines of `dev` and `prod` at the same time: Free Edition allows one active pipeline per type.
- Juani writes the access list of `prod` himself. No e-mail goes into a file, a pull request or a screenshot.
- Run `quality_checks` in `prod`, and add its result to `tests/reconciliation/results.md`.
- The permissions follow the table of decision 0017 and live in `resources/`, in the `prod` target only: read gold and the metric views, use the agent and the app. Nothing on the access schema, landing, bronze or silver, and nothing in `dev`.
- They go to a group, because an e-mail cannot be in a file. Check first that Free Edition lets you create one that Unity Catalog accepts. If it does not, no business user gets permission: bring Juani the options, and write it in the draft of the gate record.
- Juani creates the second login and puts it in the group, alone. Its permission is part of the test, and no business user enters the group until the test passes (decision 0017). It reads gold, with the customer codes masked, and the metric views, and asks the agent and the app, first as a manager of one state, then as the Board and then outside the list. Compare it with `tests/access/results.md`, and add the result there.
- If Free Edition does not allow a second login, no business user gets permission. Bring Juani the options, and write in the draft of the gate record what is not proven.
- From the first business permission on, the data team reviews the questions people ask (decision 0022).

### 8. GitHub workflows

Bring Juani the choice before you write a workflow that enters Databricks (G3 question 4):

- Decision 0021 plans a credential of Databricks in GitHub, for `pr.yml` and for the deploy.
- Databricks offers a login without a stored secret, and an account administrator sets it up ([documentation](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-federation-policy)). Free Edition gives no access to the account level ([limits](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations), December 2026). So the credential would be a stored secret.
- The logs of a public repository are public, and the bundle commands print the workspace address.
- A workflow of a pull request runs with the files of its branch, before Juani reads them.

Options:

- Checks without a credential, and Juani starts the deploy on his computer. The deploy is then not automated, which changes a deliverable of the plan: say it.
- A stored credential that only `main` can use, and only after Juani approves the run.

In both, the proposal is that `pr.yml` holds no credential and runs what needs no Databricks: assemble the agent, and the tests of the app. Each option changes decision 0021, so the project manager writes a new record with the choice of Juani before any workflow is written, and updates the plan in `docs/pipeline.md`.

In every workflow, `permissions` is minimal, each outside action is pinned to a commit, and `pull_request_target` is not used.

### 9. README, images and demo

- The README shows the two scores, the agent alone and the app, each with its count, month, version, mode and link. It says what the code fixes and what it does not.
- Update the status of the stages, the list of skills, the structure, the diagram and the steps to reproduce, with the app in them.
- Say that the app is not online all the time, and why (decision 0010).
- Write the script of the video for Juani: what to ask, in which order, and what can never be on the screen (the address bar, an e-mail, the workspace name, the code of an order or a customer). It shows real answers of the published version, one of them with the notice and one that the data cannot answer.
- Juani records it, watches it in full and chooses where to publish it. Take still images from it with `ffmpeg` for the `verifier`, and keep them out of the repository.

### 10. Close the stage

- Run the `security-auditor` on both repositories. Its report stays in `private/`. A critical finding stops the gate.
- Write the draft of the gate record before the review: the known limits, what is not proven, the review of the questions of the readers (decision 0022), and what Juani confirmed, such as that he watched the video or accepted a finding.
- Give the `verifier` that draft and what it cannot see: the text and the label of the pull requests, their merge dates, the `git log -p` of `agent/`, `src/genie/`, `src/semantic/`, `evaluation/`, `tests/`, `scripts/`, `resources/`, `databricks.yml` and `.github/workflows/`, the log of the last run of each workflow, the list of apps in Databricks, the still images of the video, and the date and the verdict of the audit.
- Follow "Stages" in `CLAUDE.md`: verifier with `check-release`, fixes, gate record, then Juani's decision.

## Rules

- `databricks bundle validate` before every deploy. Deploy to `dev`, and to `prod` only from step 7 on, with Juani's go.
- Ask Juani before you change `databricks.yml`, `resources/`, `scripts/`, `evaluation/score.py`, `pyproject.toml` or `uv.lock`, with a tool or a command (decision 0002).
- An approved question, key, note or target changes only as `stage-evaluation` says.
- No order number, customer code or row about a single order goes into a file, also when it comes in an answer of the app.
- Every published number carries its count, its month, its version and a link.
- When a step can be simpler and give the reader the same answer, choose the simpler one.
