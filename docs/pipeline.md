# Pipeline

Where the project stands. The project manager keeps this file current.

- Current stage: 3, Agent and app. Open since December 2026, with Juani's go. Next step: the deploy test of the agent tool (decision 0009).
- Gates: G1 and G2 closed in December 2026. G2 closed with two of the four targets not met (decision 0026).
- Git guards: Installed (December 2026). Agents work on branches; Juani merges.

## Stages and gates

| Stage | Weeks (estimate) | Deliverables | Gate | Criterion |
| --- | --- | --- | --- | --- |
| 1. Data and KPIs | 1 and 2 | Repository and bundle; bronze to gold pipeline; KPI metric views; Genie Agent configured | G1: KPIs approved | Every KPI matches a manual SQL query |
| 2. Evaluation | 3 and 4 | 50 questions with answer key; benchmark rounds; score and error log | G2: agent accepted | Accuracy targets met on the final test, or the limits accepted by Juani (decision 0023) |
| 3. Agent and app | 5 and 6 | Orchestrator agent; chat app; new final test, on the app; `prod` with a second login; automated deployment; README and demo video | G3: release | Score of the app seen by Juani (decision 0026); README and demo ready; security audit with no critical finding |

The estimate assumes 8 to 10 hours per week. The one of stage 3 is older than the new final test, `prod` and the second login (decision 0027): a new one comes after the deploy test.

## Tools

| Tool | Used in | Status |
| --- | --- | --- |
| `CLAUDE.md` and `docs/conventions.md` | All stages | Ready |
| `project-manager` skill | All stages | Ready |
| `verifier` agent | All gates | Ready |
| `security-auditor` agent | First public push, G3, and pull requests that add scripts, hooks, settings, dependencies or workflows | Ready |
| Git guards (`scripts/hooks/`) | All stages | Ready |
| Permissions (`.claude/settings.json`) | All stages | Ready |
| Official Databricks agent skills (Claude Code plugin) | All stages | Ready (plugin 0.2.63) |
| `stage-data` skill | Stage 1 | Ready |
| `check-kpi` checklist | G1 | Ready |
| `stage-evaluation` skill | Stage 2 | Ready |
| `check-evaluation` checklist | G2 | Ready |
| `stage-agent` skill | Stage 3 | Ready |
| `check-release` checklist | G3 | Ready |

The tools of a stage are built after the previous gate closes.

## System build

- [x] Local repositories, `pyproject.toml` and `.venv`
- [x] `CLAUDE.md`, conventions, `project-manager` and `verifier`
- [x] Decision records, risks, pipeline and gates
- [x] `security-auditor`
- [x] Git guards and permissions built
- [x] Security audit: no critical findings (December 2026)
- [x] GitHub repositories, first push and guards installed
- [x] Official Databricks agent skills installed
- [x] `stage-data` and `check-kpi`

## Week 1

- [x] Create the public repository and the bundle structure
- [x] Download Olist and upload the CSV files to a Volume
- [x] Profile the data: period, order status, nulls and duplicates; months with few orders at both ends, orders with more than one review, and split payments
- [x] Check the name of the default catalog: `workspace`
- [x] Test a simple Genie Agent on one table: done directly with the agent on the ten KPIs (December 2026)
- [x] Test Agent Bricks CLI on Free Edition: a sample agent, run on a local machine, answers with a model of the account, without memory or sessions (December 2026). The deploy moves to the first step of stage 3, because it creates an app (risk R1, decision 0009)
- [x] List the models available on the account: 8 chat models and 3 embedding models (December 2026, risk R3)
- [x] Decide the KPI rules (decisions 0007 and 0016)
- [x] Confirm the dataset (decision 0004)

## Later

| Left for later | Reason |
| --- | --- |
| Review comment text | Needs semantic search or sentiment analysis and doubles the evaluation surface (decision 0011) |
| Sales forecasting with machine learning | Moves the focus from an analytics agent to data science |
| Real-time data | The dataset is historical and has no live feed |
| Assistant over documents (Knowledge Assistant) | Not available on Free Edition |
| Classic dashboard | The agent is the interface of version 1; a dashboard comes in only if time allows |
