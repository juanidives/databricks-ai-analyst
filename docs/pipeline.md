# Pipeline

Where the project stands. The project manager keeps this file current.

- Current stage: none. The three stages are finished. People ask in Genie, without an app of our own (decision 0009). The five conversations are done, and `dev` and `prod` run with one catalog per environment and layer (decision 0028), with `prod` tested again with a second login. The old schemas are deleted. The agent is told to say which customer states each answer covers, and in Chat mode no answer of the test was wrong about them (decision 0029). The second final test measured that version: 15 of 20 in Chat mode, with two of the four targets not met. It is in `prod` with its limits (decision 0030). Business users enter `prod_semantic` only, with one group per project and the same rule for all of them (decision 0031), tested in `prod` with the second login. Two checks run in GitHub on each pull request, and `main` requires both. The README describes the version in `prod`, with a short demo and a page about the [structure in Databricks](databricks-structure.md). From the first business user on, the data team reviews the questions people ask (decision 0022).
- Gates: G1, G2 and G3 closed in December 2026. G2 closed with two of the four targets not met (decision 0026), and G3 released the agent with its limits ([record](gates.md#g3--agent-release)).
- Git guards: Installed (December 2026). Agents work on branches; Juani merges.

## Stages and gates

| Stage | Weeks (estimate) | Deliverables | Gate | Criterion |
| --- | --- | --- | --- | --- |
| 1. Data and KPIs | 1 and 2 | Repository and bundle; bronze to gold pipeline; KPI metric views; Genie Agent configured | G1: KPIs approved | Every KPI matches a manual SQL query |
| 2. Evaluation | 3 and 4 | 50 questions with answer key; benchmark rounds; score and error log | G2: agent accepted | Accuracy targets met on the final test, or the limits accepted by Juani (decision 0023) |
| 3. Agent release | 5 and 6 | Five conversations with the agent; `prod` with a second login; checks of each pull request in GitHub; README with a short demo | G3: release | Access proven with a second login, or no business user has permission; README and demo ready; security audit with no critical finding |

The estimate assumes 8 to 10 hours per week. Stage 3 keeps its two weeks: the orchestrator, the app and the automated deployment left the plan, and `prod` with a second login came in (decisions 0009 and 0017).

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
- [x] Test Agent Bricks CLI on Free Edition: a sample agent, run on a local machine, answers with a model of the account, without memory or sessions (December 2026). The deploy, the first step of stage 3, works too, and the project does not use it (decision 0009)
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
| Orchestrator, with Agent Bricks | One source and no actions today. It comes in with a second source, such as supplier contracts, or an action, such as opening a claim (decision 0009) |
| App of our own | Genie already has conversation, charts and history. It comes in when readers need something that Genie does not give (decision 0009) |
| Automated deployment from GitHub | Free Edition would need a stored credential (G3 question 4). Juani starts each deploy on his computer |
| Classic dashboard | The agent is the interface of version 1; a dashboard comes in only if time allows |
