<p align="center">
  <img src="docs/images/banner.svg" alt="Databricks AI Analyst: ask about sales in plain language, get the official number. Product revenue in November 2017: R$ 1,003,862.14" width="100%"/>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="License: MIT"/></a>
  <img src="https://img.shields.io/badge/Databricks-Free_Edition-051221?style=flat&logo=databricks&logoColor=FF3621" alt="Databricks Free Edition"/>
  <img src="https://img.shields.io/badge/Genie-AI_agent-051221?style=flat" alt="Genie AI agent"/>
  <img src="https://img.shields.io/badge/KPIs-10_checked-051221?style=flat" alt="10 KPIs checked"/>
  <img src="https://img.shields.io/badge/Claude_Code-agents_%26_skills-051221?style=flat&logo=anthropic" alt="Claude Code agents and skills"/>
</p>

<p align="center">
  <a href="#-what-is-checked">Checks</a> ·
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
| What a manager, the Board and a person without access see, in the tables and through the agent | The customer states each role may see |

Evidence, with dates and versions: [KPIs and tables](tests/reconciliation/results.md) · [access](tests/access/results.md). The access test gives one login each role in turn. A test with a second login comes in stage 3, before any business user gets access.

> [!NOTE]
> The agent has no accuracy score yet. Stage 2 asks it [50 questions](evaluation/questions.yaml). The ones with a number have an SQL answer key, and the others a note that says what the right answer is. The [targets](docs/decisions/0023-evaluation-rules.md) were set before the first round, and 20 of the questions are kept for a final test. The score will be published here with an explanation of each error.

---

## 💬 What it answers

It answers in the language of the question. The first questions were asked in Portuguese and English, with a smaller check in Spanish.

| You ask | It does |
| --- | --- |
| What was the product revenue in November 2017? | Gives the official number: R$ 1,003,862.14 |
| What is the average order value including freight? | Gives R$ 160.23, with a notice that it is not an official KPI and how it was calculated |
| Which ten categories bring the most revenue? | Ranks them, with the orders and the share of revenue of each one |
| Who is the worst seller? | Asks which KPI you mean before it ranks anyone |
| What can I do to improve sales in Rio de Janeiro? | Compares the state with all the data and points to the KPI to look at next. Prices and campaigns stay out: the data says nothing about them |
| How much will we sell in December 2018? | Says that the data cannot answer |

Examples from the [first questions](tests/reconciliation/results.md), December 2026, version [`4dcf349`](https://github.com/juanidives/databricks-ai-analyst/commit/4dcf349), except the one about the worst seller, asked on [`d7da4ae`](https://github.com/juanidives/databricks-ai-analyst/commit/d7da4ae), and the one with freight, asked on [`34a09df`](https://github.com/juanidives/databricks-ai-analyst/commit/34a09df). The same file lists what still fails.

---

## 🧩 How it works

<p align="center">
  <img src="docs/images/architecture.svg" alt="Animated diagram. Olist files go to bronze, silver and gold tables. Gold feeds the metric views with the ten KPIs, tested against manual SQL on silver. The Genie Agent turns a question into a query on the KPIs and writes the answer. Gold, metric views and agent are filtered by customer state, so each role sees its own states. The chat app comes in stage 3" width="100%"/>
</p>

- **One pipeline** takes the files from an exact copy (bronze) to clean data (silver) and a star schema (gold).
- **Metric views** hold the official formula of each KPI. The agent takes every KPI from them, so each one has a single definition.
- **The Genie Agent** turns a question into a query, runs it and writes the answer.
- **The filter by customer state** sits on the tables, so it applies in SQL, in the KPIs and in the agent alike.
- **Everything is code.** The repository deploys the project with a Databricks bundle.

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

## 🤖 How the project is run

The work is done by AI agents in [Claude Code](https://claude.com/claude-code), and I approve every gate by merging a pull request.

| Stage | Delivers | Gate | Status |
| --- | --- | --- | --- |
| 1. Data and KPIs | Pipeline, KPIs, access rules and the first version of the agent | G1: every KPI matches a manual query | Built |
| 2. Evaluation | Questions with an answer key, and a published score | G2: the agent meets its accuracy targets | Next |
| 3. Agent and app | Chat app, automated deployment and demo video | G3: release | Planned |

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
├── resources/            one file per Databricks resource
├── src/
│   ├── olist_etl/        pipeline: bronze, silver and gold, and the data profile
│   ├── semantic/         the ten KPIs, as metric views
│   ├── access/           who sees which customer state
│   └── genie/            instructions and SQL examples of the agent
├── tests/                KPIs against manual SQL, tables against files, access by role
├── evaluation/           the questions of the evaluation, with their answer keys
├── docs/                 decisions, gates, risks and conventions
├── .claude/              agents, skills and permissions
└── data/README.md        how to download Olist
```

---

## 🚀 Reproduce it

You need a [Databricks Free Edition](https://www.databricks.com/learn/free-edition) workspace, the [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/) (1.10 or later) with a profile, and [uv](https://docs.astral.sh/uv/).

1. Clone the repository. Every bundle command also runs [`scripts/prebuild.py`](scripts/prebuild.py) on your machine, to assemble the agent: read it first.
2. Deploy the bundle and upload the Olist files, as [`data/README.md`](data/README.md) explains.
3. Run the steps in this order:

   ```bash
   databricks bundle run access_rules -t dev --profile <profile>     # access list and masks
   databricks bundle run olist_etl -t dev --profile <profile>        # bronze, silver and gold
   databricks bundle run metric_views -t dev --profile <profile>     # the ten KPIs
   databricks bundle run quality_checks -t dev --profile <profile>   # tables and KPIs against the sources
   databricks bundle run access_checks -t dev --profile <profile>    # what each role sees
   ```

4. In Databricks, open **Genie** and ask **Sales Analyst (dev)** a question.

These steps built `dev` one by one. A rebuild on an empty workspace will be tested before the release, in stage 3.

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
