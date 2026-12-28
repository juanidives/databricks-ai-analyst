<p align="center">
  <img src="docs/images/banner.svg" alt="Databricks AI Analyst: ask about sales in plain language, get the official number. A chat with three suggested questions, and the SQL query on the official KPI that answers the one about revenue by month" width="100%"/>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"/></a>
  <img src="https://img.shields.io/badge/Databricks-Free_Edition-051221?style=flat&logo=databricks&logoColor=FF3621" alt="Databricks Free Edition"/>
  <img src="https://img.shields.io/badge/Genie-AI_agent-051221?style=flat" alt="Genie AI agent"/>
  <img src="https://img.shields.io/badge/KPIs-10_checked-051221?style=flat" alt="10 KPIs checked"/>
  <img src="https://img.shields.io/badge/Claude_Code-agents_%26_skills-051221?style=flat&logo=anthropic" alt="Claude Code agents and skills"/>
  <img src="https://img.shields.io/badge/README-EN_%7C_PT-051221?style=flat" alt="README in English and Portuguese"/>
</p>

<p align="center">
  <b>English</b> · <a href="README.pt-BR.md">Português</a>
</p>

<p align="center">
  <a href="#-what-is-checked">Checks</a> ·
  <a href="#-how-often-it-is-right">Score</a> ·
  <a href="#-what-it-answers">Demo</a> ·
  <a href="#-how-it-works">How it works</a> ·
  <a href="#-decisions-that-shape-the-numbers">Decisions</a> ·
  <a href="#-how-the-project-is-run">How it is run</a> ·
  <a href="#-reproduce-it">Reproduce it</a>
</p>

---

## 👋 The problem

Two people walk into a sales meeting with the same KPI and two different numbers. One says the average order is worth R$ 137.41. The other says R$ 160.23.

Both used the same orders, and both did the math right. One of them [included freight](docs/decisions/0007-revenue-and-order-rules.md).

An AI assistant connected straight to the tables inherits the problem: it has to choose a formula, and the next time you ask, it may choose the other one.

**The solution in one sentence:** an AI analyst on Databricks that answers sales questions in plain language with ten strategic KPIs, each with a single definition, decided before the agent was built and checked against manual SQL.

So the meeting has one answer: R$ 137.41, because freight is a KPI of its own. For any other calculation, the agent is instructed to say that it is not an official KPI and to show the method.

Every KPI rule serves a strategic area of the business and has an owner, every decision is written down, access depends on the role, and nothing moves forward without passing a gate.

The data is real: nearly 100,000 anonymized orders from Olist, a Brazilian marketplace, placed between 2016 and 2018.

---

## 📊 What is checked

| What | Against |
| --- | --- |
| Every KPI, in total and by month, state, payment type, category and seller wherever the KPI has that dimension | A manual SQL query |
| Clean tables and star schema | The original files |
| What a manager, the Board and a person without access see, in the KPIs, in the tables behind them and through the agent | The customer states each role may see |

Evidence, with dates and versions: [KPIs and tables](tests/reconciliation/results.md) · [access](tests/access/results.md). The access was tested twice: in `dev`, with one login that takes each role in turn, and in `prod`, with a second login in the group of the business users ([100 of 100 checks](tests/access/results.md#one-door-for-business-users-in-prod), December 2026, version [`797436f`](https://github.com/juanidives/databricks-ai-analyst/commit/797436f)). A business user reads the KPIs and asks the agent, each one with their own states. The tables behind the KPIs are closed to them, by one rule that is the same for every project ([0031](docs/decisions/0031-one-door-for-business-users.md)).

---

## 🎯 How often it is right

**15 of 20 answers were right in the final test.** An answer counts as right only when the number and every sentence around it are right. The test ran in `dev`, and that version is the one in `prod`.

| Type of question | Example | Right | Target | |
| --- | --- | --- | --- | --- |
| One KPI | How many orders came in during August 2017? | 8 of 10 | 10 of 10 | ❌ Not met |
| A comparison | Compare product revenue and the cancellation rate in the first half of 2018 with the first half of 2017. | 2 of 4 | at least 3 of 4 | ❌ Not met |
| A calculation that is not an official KPI | On average, how many orders did we get per month from July to December 2017? | 3 of 4 | at least 3 of 4 | ✅ Met |
| A question the data cannot answer | Did we meet our sales target for the first half of 2018? | 2 of 2 | 2 of 2 | ✅ Met |

This is the score in Chat mode. Genie also has an Agent mode, which writes longer reports, and each person chooses. On the same questions and the same version, in December 2026, asked once in each mode, **Agent mode had [6 of 20](evaluation/results/2026-12-28-r08.md)**: none of its four comparisons was right, and none of its four unofficial calculations had the notice. So the data team recommends Chat mode.

**In Chat mode, 4 of the 5 errors are in the table, and one is only in the text:**

| The question | What the agent answered | What is true |
| --- | --- | --- |
| Which three categories had the longest delivery time in 2017, among the ones with 100 orders or more? (asked as the manager of Rio de Janeiro; 2 errors, one in each language) | The right three, in the right order, without every column that a ranking has to show | In Portuguese it left out the revenue and its share of the total. In English, how many categories tie |
| Which three categories sold the most units from April to June 2018? | The right three, with health and beauty at 43.75% of the revenue | It is 10.37%: the agent divided by the revenue of the three, and not of every category. It also counted 72 categories, and there are 71 |
| How many units per order are sold in furniture and decor? | Five furniture categories, four of them as if they were parts of it | Furniture and decor is one category, with 1.29 |
| Of the purchases from January to March 2018, what percentage arrived on time? (asked as the manager of Rio de Janeiro) | The right rate, for purchases "delivered on time between January and March" | Those are the months of the purchase, not of the delivery |

**The decision:** I accepted the agent with two of the four targets not met and these limits written down ([0030](docs/decisions/0030-states-version-in-prod.md)). I accepted it for three reasons:

1. **It solves the most serious risk.** Before, a manager could read the number of their own state as the one of the whole company ([example](tests/reconciliation/results.md#the-states-behind-each-number)), or be told that every order of another state had been canceled or was unavailable ([test conversation](evaluation/results/2026-12-27-r06.md)). Now the agent is told to say which customer states each answer covers ([0029](docs/decisions/0029-states-in-the-answers.md)), and in Chat mode no answer of the test was wrong about them.
2. **More adjustments do not promise zero errors.** The agent went through three rounds of adjustments before its first final test, and new rules in its prompt did not remove all the errors.
3. **This is a case study, made to learn and to show the method, so I decided not to run more rounds.** In a company I would keep going until, at least, every question about the main KPIs is right.

A company does not control how each person uses an answer, so from the first business user on, the data team ([0009](docs/decisions/0009-phase-3-orchestrator.md)):

- **Recommends** Chat mode, the table when the text and the table disagree, and a check with the data team before a comparison, a ranking or a share of the total supports a decision.
- **Watches** which mode people use and which questions repeat.
- **Improves** first the mode that people use most, and takes a KPI that is missing to the Director of the area.

**In a conversation:** people do not ask single questions. So the agent also answered [five conversations of three questions](evaluation/results/2026-12-27-r06.md), on the version before this one (December 2026, [`8ee5c88`](https://github.com/juanidives/databricks-ai-analyst/commit/8ee5c88)). Across the two modes, it kept the period and the filters in the 16 answers that needed them from the question before. It had 10 of 15 answers right in Chat mode and 7 of 15 in Agent mode. This is not a score: the questions are few and had no target. The most serious error was to tell a manager that every order of another state had been canceled or was unavailable. Because of errors like that one, the agent is now told to say which states each answer covers.

**Other limits:** in Agent mode a manager can still misread what a number covers. It told the manager of Rio de Janeiro that 698 orders a month was the average "across all 27 states". That was Rio de Janeiro alone, and with every state it is 5,005.83 ([Agent mode round](evaluation/results/2026-12-28-r08.md)). In the [last round of adjustments](evaluation/results/2026-12-27-r03.md) of the version before, the agent also missed one of two categories with almost the same name, wrote a query that failed, read a lower rate as fewer cancellations and said wrongly which orders a rate covers. In the tries before that round, it read the incomplete months at the end of the data as a sudden drop. The names of the categories are in English in the data and in the tables, and a sentence in Portuguese sometimes translates the name ([conversations](evaluation/results/2026-12-27-r06.md)).

**How to read this score**

- The [targets](docs/decisions/0023-evaluation-rules.md) were set before the first round and did not change after it.
- The agent had never seen the 20 questions. They are 11 different ones, 9 of them asked in two ways, so this is a small test. Its two questions in Spanish were wrong, and the same two in Portuguese were right.
- 9 of the 20 were asked as the manager of Rio de Janeiro, with the login of the data team in that role.
- The AI that adjusts the agent wrote the questions after the version was frozen, and I approved them before the test.
- [Two AI readers](docs/decisions/0024-who-reads-the-answers.md) judge every answer: the one that adjusts the agent and an independent one. Both have to say that it is right. In this test they agreed on the 20 answers.
- The agent does not always answer in the same way. Asked again by the benchmark of Databricks, three of the four wrong tables came right.

Final test of December 2026, in Chat mode, version [`a1c3c33`](https://github.com/juanidives/databricks-ai-analyst/commit/a1c3c33): [every question, answer and verdict](evaluation/results/2026-12-28-r07.md). After it, the instructions, the SQL examples and the KPIs did not change, and the names of the categories come from a view with the same content ([0031](docs/decisions/0031-one-door-for-business-users.md)). The version before the states, [`8ee5c88`](https://github.com/juanidives/databricks-ai-analyst/commit/8ee5c88), had [15 of 20](evaluation/results/2026-12-27-r04.md) too, and [12 of 20](evaluation/results/2026-12-27-r05.md) in Agent mode. Its questions were others, so the equal score does not say that the two versions are equally good. Before it, the three rounds of adjustments, on [30 other questions](evaluation/questions.yaml), had [15](evaluation/results/2026-12-27-r01.md) ([`ec78b1c`](https://github.com/juanidives/databricks-ai-analyst/commit/ec78b1c)), [20](evaluation/results/2026-12-27-r02.md) ([`31c67a3`](https://github.com/juanidives/databricks-ai-analyst/commit/31c67a3)) and [23](evaluation/results/2026-12-27-r03.md) ([`9885b52`](https://github.com/juanidives/databricks-ai-analyst/commit/9885b52)) right answers of 30, also in December 2026.

---

## 💬 What it answers

<p align="center">
  <img src="docs/images/genie-demo.gif" alt="Recording of a conversation in Genie, in Portuguese. First question: how much did we sell in November 2017? The answer is R$ 1,003,862.14 in all 27 states, with the query on the KPI. Second question: and the average order value with freight? The answer starts by saying that it is not an official KPI, explains how it was calculated and gives R$ 157.91 for the same month" width="90%"/>
</p>

A real conversation in Genie, in Chat mode. The first question asks how much we sold in November 2017, and gets the official number. The second one asks for the average order value with freight: the agent keeps the month, says that it is not an official KPI and shows how it was calculated.

The waiting time is cut and the typing is faster. The answers can change each time you ask: see [how often it is right](#-how-often-it-is-right). Recorded in `prod`, December 2026, version [`2ea1e6a`](https://github.com/juanidives/databricks-ai-analyst/commit/2ea1e6a), with [its numbers checked](tests/reconciliation/results.md#the-demo-in-the-readme).

It answers in the language of the question. The first questions were asked in Portuguese and English, with a smaller check in Spanish.

| You ask | It does |
| --- | --- |
| What was the product revenue in November 2017? | Gives the official number: R$ 1,003,862.14 |
| What is the average order value including freight? | Gives R$ 160.23, with a notice that it is not an official KPI and how it was calculated |
| Which ten categories bring the most revenue? | Ranks them, with the orders and the share of revenue of each one |
| Who is the worst seller? | Asks which KPI you mean before it ranks anyone |
| What can I do to improve sales in Rio de Janeiro? | Compares the state with all the data and points to the KPI to look at next. Prices and campaigns stay out: the data says nothing about them |
| How much will we sell in December 2018? | Says that the data cannot answer |

Examples from the [first questions](tests/reconciliation/results.md), December 2026, version [`4dcf349`](https://github.com/juanidives/databricks-ai-analyst/commit/4dcf349), except the one about the worst seller, asked on [`d7da4ae`](https://github.com/juanidives/databricks-ai-analyst/commit/d7da4ae), and the one with freight, asked on [`34a09df`](https://github.com/juanidives/databricks-ai-analyst/commit/34a09df). The same file lists what failed in those questions.

---

## 🧩 How it works

<p align="center">
  <img src="docs/images/architecture.svg" alt="Animated diagram. Olist files go to bronze, silver and gold tables. Gold feeds the metric views with the ten KPIs, tested against manual SQL on silver. The Genie Agent turns a question into a query on the KPIs and writes the answer. Files and tables are for the data team only, and business users enter by the metric views and the agent. Gold, metric views and agent are filtered by customer state, so each role sees its own states" width="100%"/>
</p>

- **One pipeline** takes the files from an exact copy (bronze) to clean data (silver) and a star schema (gold).
- **Metric views** hold the official formula of each KPI. The agent takes every KPI from them, so each one has a single definition.
- **The Genie Agent** turns a question into a query, runs it and writes the answer.
- **The filter by customer state** sits on the tables, so it applies in SQL, in the KPIs and in the agent alike.
- **Everything is code.** The repository deploys the project with a Databricks bundle.

🏗️ **[How the data is organized in Databricks](docs/databricks-structure.md):** the catalogs, who enters each one, the decisions behind them and the steps to add the next project.

---

## 📏 The ten KPIs

| Area | KPI | The question behind it | All the data |
| --- | --- | --- | --- |
| **Finance** | Product revenue | How much did we sell? | R$ 13,494,400.74 |
| | Freight revenue | How much did customers pay for delivery? | R$ 2,241,126.29 |
| **Sales** | Orders | How many sales did we make? | 98,207 |
| | Average order value | How much is a typical sale worth? | R$ 137.41 |
| | Items per order | How full is the basket? | 1.14 |
| **Operations and supply chain** | Cancellation rate | How many orders were canceled or unavailable? | 1.24% |
| | Delivery time | How long does a customer wait? | 10.22 days |
| | On-time delivery | Do we keep the date we promise? | 93.23% |
| **Marketing and customers** | Average review score | Are customers satisfied? | 4.09 of 5 |
| | Repeat customers | Do they come back? | 2.17% |

**Governance:** the business defines a KPI, and the data team documents it, builds it and checks it. The Director of each area owns its KPIs ([0022](docs/decisions/0022-kpi-owners-and-unofficial-calculations.md)).

Values of December 2026, version [`a54cea5`](https://github.com/juanidives/databricks-ai-analyst/commit/a54cea5). The definition of each KPI lives in one place only: [`src/semantic/`](src/semantic/).

---

## 🧭 Decisions that shape the numbers

A KPI is a business decision before it is a formula. These are some of the decisions behind the numbers:

| Decision | Reason | Effect |
| --- | --- | --- |
| Two orders on the same day are one purchase, not a customer who came back ([0016](docs/decisions/0016-other-kpi-rules.md)) | A split checkout is not loyalty | Repeat customers: 2.17%, not 3.04% |
| Delivery time is the median, not the mean ([0016](docs/decisions/0016-other-kpi-rules.md)) | A few orders took up to 210 days and pull the mean up | 10.22 days, not 12.56 |
| Each manager sees their states, and the Board sees the total ([0017](docs/decisions/0017-access-and-customer-data.md)) | People should explore the data on their own, within their market | The same question gives each role its own answer |
| The agent shows small sellers, with their weight in the total ([0018](docs/decisions/0018-order-numbers-and-small-groups.md)) | Few customers does not mean few sales | A seller with 4 customers is number 106 of 3,053 by revenue |

Figures from the decision records and the [data profile](src/olist_etl/explorations/profile.md), December 2026. Every decision, with its context and consequences, is in [`docs/decisions/`](docs/decisions/).

---

## 🧱 Decisions that shape the solution

| Decision | Reason | Effect |
| --- | --- | --- |
| People ask in Genie, not in an app of ours ([0009](docs/decisions/0009-phase-3-orchestrator.md)) | Genie already has conversation, charts and history | Nothing extra to build or maintain. The effort goes to the KPIs and their quality |
| One agent, without an orchestrator ([0009](docs/decisions/0009-phase-3-orchestrator.md)) | There is one source, and no action to take | It comes in with a second source, such as supplier contracts |
| Business users enter one catalog only, in every project ([0031](docs/decisions/0031-one-door-for-business-users.md)) | A rule with exceptions by table or by project does not scale | To know what the business reads, look in one place |
| The agent is published with its errors ([0030](docs/decisions/0030-states-version-in-prod.md)) | This is a case study. In a company, the rounds would go on until the main KPIs are right | Readers see what can be wrong, and why the work stopped here |

### 🏢 What would change in a large company

The access model would stay the same with many countries: permissions go to a group, business users only read, and a filter decides which rows each person sees. These parts would change:

| Topic | In a large company | In this project |
| --- | --- | --- |
| Users and groups | They come from the company directory, with single sign-on ([source](https://docs.databricks.com/aws/en/admin/users-groups/best-practices)) | By hand: Free Edition has [no single sign-on or directory sync](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations) |
| Deploy to production | A service account does it, not a person ([source](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes)) | I start each deploy on my computer |
| Development and production | Often in separate catalogs ([source](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices)) | The same, with one catalog per layer in each. Both share one workspace, the only one that Free Edition gives |
| Owner of the production data | A group ([source](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices)) | The same: the group `data_admin` |
| Filters and masks | Central policies, when one rule covers many tables ([source](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/)) | Set on each table: only four gold tables hold customer data |

---

## 🤖 How the project is run

The work is done by AI agents in [Claude Code](https://claude.com/claude-code), and I approve every gate by merging a pull request.

| Stage | Delivers | Gate | Status |
| --- | --- | --- | --- |
| 1. Data and KPIs | Pipeline, KPIs, access rules and the first version of the agent | G1: every KPI matches a manual query | Built |
| 2. Evaluation | Questions with an answer key, and a published score | G2: I decide with the score of the final test, against targets set before it | Built. Accepted with two of the four targets not met |
| 3. Agent release | Five conversations with the agent, the `prod` version, a test with a second login, checks of each pull request, a short demo and a security audit | G3: release | Built. Released with its limits |

Current status: [`docs/pipeline.md`](docs/pipeline.md) · Gate records: [`docs/gates.md`](docs/gates.md) · Risks: [`docs/risks.md`](docs/risks.md)

### 📘 Skills: how the work is done

A skill is a file of written instructions that the agent loads when it starts a job: the steps, the rules and the lessons of earlier sessions.

**Why:** the work follows the same method every time, and does not depend on what the agent remembers from a conversation.

| Skill | What it is for |
| --- | --- |
| [`project-manager`](.claude/skills/project-manager/SKILL.md) | Reports status, drives each stage and brings me the decisions with their effect in numbers |
| [`stage-data`](.claude/skills/stage-data/SKILL.md) | The steps of stage 1, from the files to the agent |
| [`check-kpi`](.claude/skills/check-kpi/SKILL.md) | The checklist of gate G1: an item without proof is not passed |
| [`stage-evaluation`](.claude/skills/stage-evaluation/SKILL.md) | The steps of stage 2, from the questions to the published score |
| [`check-evaluation`](.claude/skills/check-evaluation/SKILL.md) | The checklist of gate G2: the questions, the answer keys, the rounds and the score |
| [`stage-agent`](.claude/skills/stage-agent/SKILL.md) | The steps of stage 3, from the conversations with the agent to the version in `prod` |
| [`check-release`](.claude/skills/check-release/SKILL.md) | The checklist of gate G3: the access, the checks in GitHub, this README and the demo |

### 🔎 Independent agents: who reviews the work

An independent agent starts with a clean context. It does not get the conversation where the work was done: it gets its task, the rules of the project and the files. It reports problems and never edits a file.

**Why:** the one who builds something is not the one who reviews it.

| Agent | What it looks for |
| --- | --- |
| [`verifier`](.claude/agents/verifier.md) | Errors and claims without proof, before each gate and before anything is published |
| [`security-auditor`](.claude/agents/security-auditor.md) | Secrets, leaks of private data and weak controls |

### 🔒 Guards: what no agent should do

A guard is a script that reads a command before it runs and stops it if it is forbidden: pushing to `main`, rewriting history or merging.

**Why:** an agent can miss an instruction. The [guards](scripts/hooks/README.md) check every command an agent types in the terminal, and the merge stays with me.

---

## 🗂️ Structure

```text
databricks-ai-analyst/
├── databricks.yml        bundle: variables and the dev and prod targets
├── resources/            one file per Databricks resource, and one for the permissions in prod
├── src/
│   ├── platform/         the catalogs, their owner and who enters prod
│   ├── olist_etl/        pipeline: bronze, silver and gold, and the data profile
│   ├── semantic/         the ten KPIs, as metric views
│   ├── access/           who sees which customer state
│   └── genie/            instructions and SQL examples of the agent
├── tests/                KPIs against manual SQL, tables against files, access by role
├── evaluation/           the questions, their answer keys and the results of each round
├── docs/                 decisions, gates, risks, conventions and the structure in Databricks
├── scripts/              assembles the agent, and the guards of the AI agents
├── .claude/              agents, skills and permissions
├── .github/workflows/    the checks of each pull request
└── data/README.md        how to download Olist
```

---

## 🚀 Reproduce it

You need a [Databricks Free Edition](https://www.databricks.com/learn/free-edition) workspace, the [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/) (1.10 or later) with a profile, and [uv](https://docs.astral.sh/uv/).

1. Clone the repository. Every bundle command also runs [`scripts/prebuild.py`](scripts/prebuild.py) on your machine, to assemble the agent: read it first.
2. In Databricks, create the groups `data_admin`, with yourself in it, and `business_olist`, for the business users, with access to SQL only. Then run parts 1 and 2 of [`src/platform/catalogs.sql`](src/platform/catalogs.sql) in the SQL editor. They create one catalog per environment and layer, such as `dev_gold` and `prod_gold`, and `landing` for the raw files, and give them to `data_admin`.
3. Deploy the bundle and upload the Olist files, as [`data/README.md`](data/README.md) explains. Expect an error at the end of the first deploy, and go on: Databricks cannot create the agent before its KPIs exist. The rest is created, and step 4 deploys again.
4. Run the steps in this order:

   ```bash
   databricks bundle run access_rules -t dev --profile <profile>     # access list and masks
   databricks bundle run olist_etl -t dev --profile <profile>        # bronze, silver and gold
   databricks bundle run metric_views -t dev --profile <profile>     # the ten KPIs
   databricks bundle deploy -t dev --profile <profile>               # again, to create the agent
   databricks bundle run quality_checks -t dev --profile <profile>   # tables and KPIs against the sources, and who has access
   databricks bundle run access_checks -t dev --profile <profile>    # what each role sees
   ```

   Then run part 3 of `catalogs.sql`, which gives the schemas of `dev` and the raw files to `data_admin`.

5. In Databricks, open **Genie** and ask **Sales Analyst (dev)** a question. Choose Chat mode, the one that the score measures: a new conversation starts in Agent mode.

6. For `prod`, take from all users the permission to create tables, materialized views and volumes in the schema `default` of the catalog `workspace`. Then deploy with `-t prod` and run step 4 with `-t prod`, without `access_checks`, which runs only in `dev`. Finish with part 4 of `catalogs.sql`, which gives the schemas of `prod` to `data_admin`. The files are the ones you already uploaded. Each reader needs to be in the group and in the access list, `prod_access.olist.user_access`. Test first with a second login, alone in the group, as the [access results](tests/access/results.md#one-door-for-business-users-in-prod) show. The list holds e-mails: add people in Databricks, and never write them in a file.

What was tested, in December 2026: `dev` and `prod` run in their own catalogs, and every table was built there from the files. Both moved from an earlier version of the project, so the access list and the key of the masks were copied, not created. The steps on an empty workspace were not tested.

---

## 🛠️ Stack

[![Databricks](https://img.shields.io/badge/Databricks-051221?style=flat&logo=databricks&logoColor=FF3621)](https://databricks.com)
[![Lakeflow Pipelines](https://img.shields.io/badge/Lakeflow_Pipelines-051221?style=flat)](https://docs.databricks.com/aws/en/ldp/)
[![Unity Catalog](https://img.shields.io/badge/Unity_Catalog-051221?style=flat)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/)
[![Genie](https://img.shields.io/badge/Genie-051221?style=flat)](https://docs.databricks.com/aws/en/genie/)
[![SQL](https://img.shields.io/badge/SQL-051221?style=flat)](https://docs.databricks.com/aws/en/sql/language-manual/)
[![Python](https://img.shields.io/badge/Python-051221?style=flat&logo=python)](https://python.org)
[![uv](https://img.shields.io/badge/uv-051221?style=flat&logo=uv)](https://docs.astral.sh/uv/)
[![Claude Code](https://img.shields.io/badge/Claude_Code-051221?style=flat&logo=anthropic)](https://claude.com/claude-code)

---

## 📄 License and data

The code is under the [MIT](LICENSE) license: use it, adapt it and share it, keeping the copyright notice.

The data is not in this repository. It is the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): non-commercial use, with credit to Olist.

---

## 👤 Author

**Juan Antonio Morales** — Data Project Manager and AI Agent Builder, São Paulo.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/juanantoniomorales/)
[![GitHub](https://img.shields.io/badge/GitHub-juanidives-181717?style=flat-square&logo=github)](https://github.com/juanidives)
