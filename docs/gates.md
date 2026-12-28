# Gates

Record of each gate. Juani decides.

| Gate | Closes | Date | Decision |
| --- | --- | --- | --- |
| G1 | Data and KPIs | December 2026 | Approved. Juani approves by merging this record |
| G2 | Evaluation | December 2026 | Accepted with its limits: two of the four targets are not met. Juani approves by merging this record |
| G3 | Agent release | December 2026 | Released with its limits. Juani approves by merging this record |

## G1 — Data and KPIs

### Verifier summary

December 2026, checklist `check-kpi`: PASS WITH NOTES. No blockers, and all 29 items pass.

- The ten KPIs follow decisions 0007 and 0016. All 26,119 KPI values match manual SQL.
- Silver and gold match the CSV files (41 of 41), and the access rules hold in `dev` (93 of 93).
- Limit: Agent mode is not tested on the final rules. It is the mode a new conversation starts in.
- Limit: the filter is not proven with a second login yet (G3).
- For stage 2: the known faults of the agent, listed in [the results](../tests/reconciliation/results.md).
- Minor, for after G1: the schema and the Volume of the raw files are defined in `databricks.yml` and not in `resources/`.

### Open questions

1. KPIs by dimension. The plan offers every KPI by category, seller and payment type, but one order can have several of each. Summing orders across categories would then exceed the total, and a canceled order may have no items, so no category. Which dimensions are valid for which KPI? **Answered: decision 0016.**
2. Other KPI rules. Decision 0007 covers revenue and orders. Still open: what counts as canceled, mean or median delivery time, tolerance for delays, orders with two reviews, and the time window for repeat customers. **Answered: decision 0016.**
3. Who writes `pr.yml` and the first README. The plan creates a simple `pr.yml` in phase 1 and says each phase can be published on its own. The conventions let only `stage-agent` write `.github/workflows/` and `README.md`. **Answered: decision 0021, a first README now and `pr.yml` in stage 3.**
4. License. The plan includes a `LICENSE` file; the conventions do not list it, and no license is chosen for the code. **Answered: decision 0021, MIT.**
5. Minimum group size. A result about very few customers, such as one state in one month and one category, can point to one person (decision 0017). How many customers must a group have before the agent shows it? **Answered: decision 0018, no minimum.**

### Decision

Approved: the rules of the ten KPIs (decisions 0007 and 0016), the access rules (decision 0017) and the first version of the Genie Agent (decisions 0018 to 0020). The reason: every KPI matches a manual SQL query, in total and by month, state, payment type, category and seller wherever the KPI has that dimension (26,119 of 26,119), and the access checks match (93 of 93).

Accepted with the gate:

- The open points of the agent, listed in [the results](../tests/reconciliation/results.md), are measured in stage 2 and not fixed now.
- The deploy test of Agent Bricks is the first step of stage 3 (decision 0009).
- The filter by state is tested with one login that changes role. The test with a second login comes at G3, before anyone outside the data team gets permission (decision 0017).

## G2 — Evaluation

### Verifier summary

December 2026, checklist `check-evaluation`, 34 items. First review: FAIL, with one blocker and 32 items passed. What it found was fixed before this record.

- The score holds: 15 of 20 on the final test, in Chat mode, version `8ee5c88` ([results](../evaluation/results/2026-12-27-r04.md)). All 20 answers were read again, and no verdict changed.
- Two targets are met, unofficial calculations (3 of 4) and out of scope (2 of 2). Two are not: direct KPIs (9 of 10, and the target is 10) and comparisons (1 of 4, and the target is 3).
- Blocker, closed: the questions of the failed final test had not moved to the tuning set (decision 0026).
- README, fixed before its merge: one error described wrongly, limits of the last tuning round left out, and tuning scores without a link.
- Departure from decision 0024: in the final test, the reading of the `verifier` arrived before the project manager had saved its own. The `verifier` alone gives 15 of 20, so the score cannot be too low because of it, and it could be too high.
- Limit: 11 different questions are a small test. The AI that tunes the agent wrote them and saw them again before the second tuning round. No change was taken from them.

### Open questions

1. What the targets apply to. The plan measures them on the set of 40 questions in one place and on the final test in another. The final test is 25% of the set, about 10 questions, so one error moves a question type by many points. **Answered: decision 0023, on a final test of 20 questions out of 50.**
2. How the 25% is held back. The 40 questions are 24 different ones, 16 of them with two phrasings. If the two phrasings of a question fall in different sets, the final test is no longer unseen. **Answered: decision 0023, always in the same set.**
3. When the targets are fixed. Decision 0012 reviews them after the first benchmark round. Changing a target after seeing a score can look like moving the goalposts. **Answered: decision 0023, before the first round.**
4. Who checks the sentence. The table can be right and the sentence wrong: in a list of 100 orders, the agent wrote 59.00 as the lowest revenue, and it was 13.99 ([first questions](../tests/reconciliation/results.md), December 2026). The plan assumed that the benchmark compares only the table with the answer key. Today a judge with AI rates the whole answer, text included ([documentation](https://docs.databricks.com/aws/en/genie-agents/monitor#benchmarks), December 2026). By default it accepts small rounding differences and other column names, and a note in the question can say that extra columns are acceptable too. Decisions 0018, 0020 and 0022 count an extra column as wrong, so the notes have to settle it. Nobody has checked here whether the judge finds a wrong sentence. **Answered: decisions 0023 and 0024. The SQL answer key checks the number. In a trial the judge did not see a missing sentence, so the project manager and the `verifier` read every text, each on their own.**
5. Which mode is measured. The benchmark of Databricks runs in Chat mode or in Agent mode, and Agent mode is the default there and in a new conversation ([documentation](https://docs.databricks.com/aws/en/genie-agents/monitor#benchmarks), December 2026). The two do not behave the same. In two rounds in Agent mode, the numbers in the tables were right except one, off by one item, some sentences were wrong, and the notice on unofficial calculations was missing in 10 of 21 answers. After three new examples it was missing in 14 of 30, or 8 of the same 21. In Chat mode it appeared in 10 of 10 ([results](../tests/reconciliation/results.md#the-notice-after-three-new-examples), December 2026). Both modes have an API, so the app of stage 3 can use either: the mode it will use is the one to measure. **Answered: decision 0023, Chat mode.**

### Decision

The agent is accepted with its limits, and with two of the four targets not met (decision 0026). Juani approves by merging this record. The reason: the 18 numbers of the final test are right, its 5 errors are in the text, and new rules in the prompt did not remove all the errors of this kind during the three tuning rounds. The code of the app can do part of what the prompt does not guarantee.

The limits, on this version:

- A wrong sentence next to a right table: a trend, how many groups were compared, what a KPI counts, which orders a rate covers, a lower rate read as fewer cancellations.
- The notice can be missing on an unofficial calculation.
- From the [last tuning round](../evaluation/results/2026-12-27-r03.md): columns left out of a ranking, one of two categories with almost the same name missed, and a query that fails. In the tries before that round, the incomplete months at the end of the data read as a drop.
- The same question can get another answer. Asked again by the benchmark of Databricks, 16 of the 18 numbers of the final test were right.
- Agent mode had [12 of 20](../evaluation/results/2026-12-27-r05.md), for information only. No unofficial calculation opened with the notice.

Accepted with the gate:

- In stage 3 the code of the app adds the notice and checks the sentences about trends. Then 20 new questions measure the answer of the app, with the same targets. Two of the five errors have no planned fix: how many groups were compared, and what a KPI counts. **Changed by decision 0009: there is no app and no second test, and the limits stay. Changed again by decision 0029: there is a second test, of the answer in Genie.**
- What stage 2 did not measure moves to G3 (decision 0026).
- Stage 3 has not started. It waits for Juani's go.

## G3 — Agent release

### Verifier summary

December 2026, checklist `check-release`, 28 items: PASS WITH NOTES. No blockers, and 27 items pass.

- Not passed, and not a blocker: the steps of the README, as they are now, were never run in their order from start to end. It is in "Not proven" below.
- The second final test was checked again against its files: the counts, the two readers, the role of the login and the set of the questions hold.
- Fixed before this record: sentences here and in `docs/pipeline.md` that said more than their evidence, and one limit that was missing here.
- For the README, in its own pull request: the limit of the category names (question 5) and the status of this stage.

### Open questions

1. Second login. Business users read only `prod`, and the first permission waits for a test with a second login (decision 0017). Does Free Edition allow a second user? If not, how is the filter proven? **Answered: it does. The test with a second login passed in `prod`, 106 of 106 checks ([access results](../tests/access/results.md#a-second-login-in-prod)), and [again](../tests/access/results.md#the-second-login-after-the-move) after `prod` moved to its own catalogs (decision 0028). It passed a third time, 100 of 100 checks, with business users in `prod_semantic` only ([decision 0031](../tests/access/results.md#one-door-for-business-users-in-prod)).**
2. Rebuild from zero. `dev` was built little by little. Nobody has run the steps of the README on an empty workspace, where the Genie Agent would be deployed before its metric views exist. Proposal: the first deploy to `prod` follows those steps in their order. It does not test the upload of the files or an empty workspace. **Answered: the first deploy to `prod` created everything except the agent, because its metric views did not exist yet. After the data and the KPIs, a second deploy created it. The README now has that order.**
3. What stage 2 did not measure (decision 0026): the advice, a tie, a table that is not one of the sources, a reader who sees only some states, and the refusal of a profit margin. How is each one checked? Proposal: one in each of the five conversations of decision 0009, with the expected answer written before, and outside the score. **Answered that way: [results](../evaluation/results/2026-12-27-r06.md).**
4. Credential for the automated deployment. Decision 0021 plans a Databricks credential in GitHub. Databricks also offers a login that stores no secret, and an account administrator sets it up ([documentation](https://docs.databricks.com/aws/en/dev-tools/auth/oauth-federation-policy)). Free Edition gives no access to the account level ([limits](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations), December 2026). Is a credential stored in GitHub, or does Juani start the deploy on his computer while GitHub only runs checks without a credential? **Answered by decision 0009, which plans simple checks: no credential in GitHub, and Juani starts each deploy.**
5. Category names. They are in English in the data. How does the agent write them in an answer in Portuguese or Spanish (decision 0019)? **Answered: in English, as they are in the data. The only change of the agent in this stage is the one of decision 0029, and it does not touch the names. The tables show `bed_bath_table`. A sentence in Portuguese sometimes says "cama, mesa e banho" next to it or in its place. It is a known limit ([conversations](../evaluation/results/2026-12-27-r06.md)).**
6. What the readers are told. The data team recommends and does not control (decision 0009). How does a reader learn what it recommends? **Answered: each person gets this message when they enter the group:**
   - Ask in Chat mode. It was right more often in our tests.
   - If the text and the table disagree, trust the table.
   - Before you decide something important with a comparison, a ranking or a share of the total, ask the data team to check it.
   - The data team can read your questions.
7. The schema `default`. Databricks lets every user of the workspace create tables there, so a business user could save a copy of what they already see. Is that permission taken out? **Answered: yes. In December 2026 the permission to create tables, materialized views and volumes there was taken from every user ([access results](../tests/access/results.md#the-schema-default)).**
8. Gold after the warehouse stops. A business user is refused on the filtered tables of `prod_gold` until a KPI is asked, and on the customer codes until the technical role reads them ([access results](../tests/access/results.md#the-second-login-on-the-version-with-the-states), December 2026). The warehouse stops after 10 minutes without questions, so it can happen in ordinary use. No KPI and no question to the agent failed in any test, and no data was shown to anyone who may not see it. Three ways out: business users read gold through views, which read the list and the key with the permission of their owner ([documentation](https://docs.databricks.com/aws/en/views/)), as the metric views do; business users keep the KPIs and the agent, and gold is closed to them; or the limit is accepted. **Answered: decision 0031. Business users enter `prod_semantic` only, in every project, and gold belongs to the data team. The second login tested it in `prod` with the warehouse just started: every KPI and every question to the agent was answered, and gold was refused ([access results](../tests/access/results.md#one-door-for-business-users-in-prod)).**

### Decision

The agent of `prod` is released with its limits. Juani approves by merging this record. The criterion of the gate is met:

| Criterion | Evidence |
| --- | --- |
| Access proven with a second login | [100 of 100 checks](../tests/access/results.md#one-door-for-business-users-in-prod) in `prod`: as a manager of one state, as the Board and outside the list. The [wider permission check](../tests/access/results.md#the-permission-check-also-reads-owners-filters-and-masks) then passed, 5 of 5 |
| README and demo ready | The [README](../README.md) describes the version in `prod`. Juani recorded the demo and watched it in full before merging it. [Its numbers](../tests/reconciliation/results.md#the-demo-in-the-readme) match the metric view of `prod` |
| Security audit with no critical finding | December 2026, the public repository on `fa66c7d` and the private one: no critical, high or medium finding. The report is private (decision 0001) |

What is released: the agent in Genie, version `2ea1e6a`. The [second final test](../evaluation/results/2026-12-28-r07.md) measured it on `a1c3c33`. After the test only the source of the category names changed, to a view with the same content (decision 0031).

The limits:

- 15 of 20 answers right in Chat mode, with two of the four targets not met, and 6 of 20 in Agent mode (decision 0030). The README explains each error of Chat mode.
- In Agent mode, a manager can still read the number of their state as the one of the company.
- Two rules of the prompt can give a wrong sentence: when a list is truly empty, and when an unofficial calculation finds nothing (decision 0029).
- The same question can get another answer.

Not proven:

- The steps of the README as they are now, run in their order from start to end. The first deploy to `prod` followed the steps of that moment (question 2), and decisions 0028 and 0031 changed them later. An empty workspace and the upload of the files as part of the steps were never tested.
- What the agent writes to a manager of several states. The access checks compared the numbers and the states of its answer, in `dev`, and no test judged its sentences.
- How business users work with the agent. Only the second login of the test is in the group, so nobody from the business has used it yet.
- Why Databricks refuses gold after the warehouse stops (question 8). It does not reach business users.

After the gate:

- Each person gets the message of question 6 when they enter the group.
- From the first business user on, the data team, today Juani, reviews the questions in the Monitor tab of the agent (decision 0022) and counts them by mode with [`mode_usage.sql`](../evaluation/mode_usage.sql) (decision 0009).
- A change in the instructions, the SQL examples or the metric views needs a third final test, with 20 new questions (decision 0030).

What Juani accepted during the stage, which started with his go in December 2026:

Accepted before the first permission in `prod`: in Chat mode, a manager of one state who asks about another state can be told that every order there was canceled or unavailable, which is false (C4.3 of the [five conversations](../evaluation/results/2026-12-27-r06.md)). The access works: the answer shows no number of the other state. The agent does not change, and this limit goes first in the list of the README. Later in December 2026 Juani chose to change the agent for it (decision 0029). In `dev`, the 7 answers in Chat mode where nothing matched no longer say it ([results](../tests/reconciliation/results.md#two-rounds-of-questions)). In the [second final test](../evaluation/results/2026-12-28-r07.md) no answer in Chat mode was wrong about the states, and that version is now in `prod` (decision 0030).

Accepted after the second final test, in December 2026: the version that says which states each answer covers is in `prod`, with 15 right answers of 20 and two of the four targets not met (decision 0030). Four of its five errors are in the table, one of them also in the text, and one is only in the text. Agent mode had [6 of 20](../evaluation/results/2026-12-28-r08.md), for information only.

Accepted after `prod` moved to its own catalogs, in December 2026: right after a change in the access list, Databricks can refuse a query on `prod_gold` that the same person had already asked. In the tests the next try worked, and no answer showed data that the person may not see (decision 0028). A later test showed that the limit is wider (question 8). Decision 0031 closed gold to business users, so the limit does not reach them.
