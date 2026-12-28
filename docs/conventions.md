# Conventions

Rules for every person and agent in this project. To change a rule, write a decision record first (see the last section).

## Principles

1. Each piece of data has one home. No copies "just in case".
2. The repository rebuilds everything in Databricks. Nothing lives only in the workspace (exceptions: the access list, the mask key and the group of the business users, decision 0017; the owner group and the catalog `sandbox`, decision 0028).
3. Anything an agent must read is a real file in the repository (md, yaml, sql, json, csv).
4. Raw data is never edited. The Olist files stay in the Volume exactly as downloaded.
5. Every structural change is written down as a decision record.
6. Public files never name hosts, workspace addresses, account IDs, e-mails or where secrets are kept (exceptions: blocking rules, decision 0001; access tables, decision 0017).
7. The handover, the retrospectives and the security reports live only in `private/`, a private repository (decision 0001).

## Language

- Juani talks to the agents in Spanish or Portuguese. Agents answer in the language he writes in.
- Every file is written in English: system files, code, tables, the README and the agent's name and instructions. So are commit messages and pull requests (decision 0014). The only exception is `README.pt-BR.md`, the translation of the README, with its two images (decision 0032).
- The agent answers in the language of the question. It is tested in Brazilian Portuguese and English, with a smaller check in Spanish. Test questions are written in those languages, each with an English translation next to it. Suggested questions are in Brazilian Portuguese, and the metric views have synonyms in both English and Portuguese (decision 0019).

## Homes

| Home | Holds |
| --- | --- |
| Public repository (root) | The Databricks project (bundle, pipeline, metric views, Genie Agent, evaluation, agent) and the agent system (`CLAUDE.md`, `.claude/`, `docs/`, `scripts/`) |
| Private repository (`private/`) | Handover, retrospectives, security reports |
| Databricks Free Edition workspace | Raw files in a Volume, tables and deployed resources, all rebuilt from the repository |
| `.env` | Local secrets. Agents never read it. |
| Claude Code user folder | The official Databricks agent skills (plugin), installed by Juani |

## Repository layout

```text
databricks-ai-analyst/               public repository
├── CLAUDE.md                        project manager role, paths, stages and rules
├── README.md                        business case, the default page
├── README.pt-BR.md                  its translation to Brazilian Portuguese (decision 0032)
├── LICENSE                          MIT, for the code (decision 0021)
├── pyproject.toml                   dependencies for scripts and tests, managed by uv
├── uv.lock                          locked versions; .venv stays out of Git
├── databricks.yml                   bundle: variables, dev and prod targets, direct engine
├── .claude/
│   ├── settings.json                permissions and hooks
│   ├── agents/
│   │   ├── verifier.md              independent reviewer before each gate
│   │   └── security-auditor.md      audit before anything goes public
│   └── skills/
│       ├── project-manager/         status, next step, gates and retrospective
│       ├── stage-data/              phase 1: pipeline, metric views and Genie
│       ├── stage-evaluation/        phase 2: questions, benchmarks and score
│       ├── stage-agent/             phase 3: prod, README, demo and release
│       ├── check-kpi/               G1 checklist
│       ├── check-evaluation/        G2 checklist
│       └── check-release/           G3 checklist
├── resources/                       one YAML file per Databricks resource, and one for the permissions in prod
├── src/
│   ├── platform/catalogs.sql        the catalogs, their owner and who enters prod; run once (decision 0028)
│   ├── access/                      access list, filter and mask (decision 0017)
│   ├── olist_etl/
│   │   ├── transformations/         pipeline SQL, one file per table
│   │   └── explorations/            data profile, kept out of production
│   ├── semantic/                    metric views, other views and the script that applies them
│   └── genie/sales_analyst/         space.yml, tables.yml, sql_examples/
├── build/                           Genie JSON assembled by prebuild; out of Git
├── evaluation/
│   ├── questions.yaml               questions, phrasings, set and SQL answer key
│   ├── trial.yaml                   questions to try the tools, never scored
│   ├── conversations.yaml           five conversations of stage 3, never scored (decision 0009)
│   ├── mode_usage.sql               how many questions in each mode, naming nobody (decision 0009)
│   ├── score.py                     asks the questions, compares the answers with the keys
│   └── results/                     score of each round
├── tests/
│   ├── access/                      what each role sees, and who has a permission
│   ├── agent-bricks/                what the test app of decision 0009 showed
│   └── reconciliation/              gold against CSV, KPI against manual SQL
├── scripts/
│   ├── prebuild.py                  assembles the Genie JSON with the round's questions
│   └── hooks/                       git guards
├── docs/
│   ├── conventions.md
│   ├── pipeline.md                  stages, gates and tool status
│   ├── gates.md                     record of each gate
│   ├── decisions/
│   ├── risks.md
│   ├── databricks-structure.md      the catalogs, their reasons and how to add a project
│   └── images/                      README banner, the two diagrams and the demo; screenshots without the address bar
├── data/README.md                   how to download Olist and upload it to the Volume
├── .github/workflows/               checks of each pull request
└── private/                         private repository, ignored by the public one
    ├── handover/                    handover.md, kept as sent
    └── logs/
        ├── lessons.md               retrospectives (decision 0002)
        └── security/                security audit reports
```

A folder is created only when its stage needs it. Folders never start with a number.

## Unity Catalog layout

Dev and prod are two bundle targets in the same Free Edition workspace, each with its own catalogs, one per layer. A project is a schema with the same name in all of them (decision 0028). The raw files are uploaded once and serve both. Business users can only enter `prod_semantic`, and only the schema of their project, through the group `business_<project>`. Every other catalog is for the data team alone, in every project and without exceptions (decision 0031).

| Layer | dev | prod | Holds |
| --- | --- | --- | --- |
| Landing | `landing.olist.files` (Volume) | `landing.olist.files` (Volume) | Olist CSV files, as downloaded |
| Bronze | `dev_bronze.olist` | `prod_bronze.olist` | Faithful copy of the CSV files |
| Silver | `dev_silver.olist` | `prod_silver.olist` | Clean, typed data |
| Gold | `dev_gold.olist` | `prod_gold.olist` | Star schema |
| Semantic | `dev_semantic.olist` | `prod_semantic.olist` | Metric views, and any other view that business users or an agent need |
| Access | `dev_access.olist` | `prod_access.olist` | Who sees which customer state. Holds e-mails: never shared, never copied to the repository |

A new project adds its own schema to the same catalogs. Courses and trials go in the catalog `sandbox`, and the project uses nothing from `workspace`, the default catalog of Free Edition.

## Names and identifiers

| What | Format | Example |
| --- | --- | --- |
| Catalog | Environment + layer, or `landing` | `dev_gold`, `prod_semantic` |
| Schema | Project | `olist` |
| Bronze and silver table | Source name without the `olist_` prefix and `_dataset` suffix | `order_items` |
| Gold table | `fct_` or `dim_` + subject | `fct_order_items`, `dim_seller` |
| Metric view, or view | Subject | `sales`, `categories` |
| Group of business users | `business_` + project | `business_olist` |
| Bundle resource file | `name.type.yml` | `olist_etl.pipeline.yml` |
| Question | `Qnnn`, and a letter for each phrasing | `Q007`, `Q007b` |
| Evaluation round | `YYYY-MM-DD-rnn` | `results/2026-12-20-r01.md` |
| Gate | `G1` to `G3` | `G2` |
| Decision record | `nnnn-slug` | `0004-dataset.md` |
| Branch | `gN/slug` or `sys/slug` | `g1/bronze` |

- Slugs and file names are lowercase, with hyphens for files and underscores for Databricks objects. No spaces, no accents.
- Numbers keep their leading zeros so files sort correctly.
- Names never carry a status or a version: no `final`, `v2`, `approved`.
- A question number is never reused.

## Stages and gates

The current stage and the status of each tool live in `docs/pipeline.md`. Gate decisions live in `docs/gates.md`, with date and reason.

| Gate | Closes | Juani decides |
| --- | --- | --- |
| G1 | Data and KPIs | The KPI rules, after every KPI matches a manual SQL query |
| G2 | Evaluation | Whether the agent meets the accuracy targets on the final test, and what to do if it does not. The question set and its answer keys are approved earlier, before the first benchmark round |
| G3 | Agent release | The README, the demo and whether to publish |

## Who writes where

| Writer | Writes only in |
| --- | --- |
| `stage-data` skill | `databricks.yml`, `resources/` (pipeline, metric views, Genie Agent, quality checks), `src/`, `tests/`, `data/README.md` |
| `stage-evaluation` skill | `evaluation/`, `scripts/prebuild.py`, `resources/benchmark.job.yml`, and `src/genie/` to tune the agent (decision 0023) |
| `stage-agent` skill | `.github/workflows/`, `README.md`, `README.pt-BR.md` (decision 0032) and `docs/images/` from stage 3 on (decision 0021). For the five conversations and the count of questions by mode: `evaluation/` (decision 0009). For `prod` and the second login: `databricks.yml`, `resources/`, and the results in `tests/` (decision 0027). For the states in the answers only: `src/semantic/`, `src/genie/`, and in `evaluation/` the 20 new questions and their results (decision 0029). For the only door of the business users: `src/platform/`, `src/semantic/`, `src/genie/sales_analyst/tables.yml`, `scripts/prebuild.py`, `tests/access/`, `databricks.yml` and `resources/` (decision 0031) |
| Project manager | System files (skills, agents, checklists, scripts, docs) under decision 0002; `docs/pipeline.md`, `docs/gates.md`, `docs/risks.md`, `docs/decisions/`, `docs/databricks-structure.md`; `tests/agent-bricks/` (decision 0009); until stage 3, `README.md`, `LICENSE` and `docs/images/` (decision 0021); `private/` |
| `verifier` agent | Nothing. Its summary goes to `docs/gates.md` |
| `security-auditor` agent | Nothing. The project manager saves its report to `private/logs/security/`, never in the public repository |
| Juani | Every gate approval, every KPI rule and every approved answer key |

A KPI rule or an approved answer key changes only after Juani approves the change at a gate. The commit message names the gate.

## Versions and freezing

- Code and text are versioned by Git. A gate closes when Juani merges the pull request with its gate record.
- A score file in `evaluation/results/` is never edited. A new round is a new file.
- Questions held back for the final test (`set: final`) are never used to tune the Genie Agent, and never shown to it before the final round.
- The handover is never edited.

## Publication

- The README is a business case: the problem, a one-line solution, the architecture, the result with a number, and how to reproduce it. Affirmative wording.
- `README.md` is the source of `README.pt-BR.md`: a change to one goes in the same pull request as the same change in the other (decision 0032).
- Every published number carries a date, a version and a link to its benchmark round or trace.
- Public documents write the dates of the project as month and year (`December 2026`), because an exact day looks old soon. The version gives the exact moment (decision 0021).
- Numbers in public documents have two decimals or none, as in the metric views: money and averages with two, rates as percentages with two, counts with none. A test can compare more decimals than it shows (decision 0021).
- Screenshots never show the address bar: it holds the e-mail, the workspace address and the account ID.
- Resources refer to each other through bundle variables. No fixed IDs in the code, so anyone can rebuild the project.
- The Olist files are never committed. `data/README.md` explains the download and credits Olist.

## Branches, commits and pull requests

Decision 0003.

- Until `docs/pipeline.md` marks the git guards as installed, Juani runs every git command. Agents give him the commands at the end of each block.
- After that, work happens on a branch, never on `main`: one branch per group of changes, `gN/<slug>` for stage work (`g1/bronze`), `sys/<slug>` for system work. Same branch name in the root and in `private/` when both change.
- Agents commit freely on their branch. Before every push to the public repository, the `verifier` checks the outgoing diff. Forbidden: committing on or pushing to `main`, force push, rewriting history, deleting branches or tags, merging, closing or approving pull requests, and showing the GitHub token.
- A branch with 20 commits or 48 hours without a pull request stops, and Juani is told.
- Work goes out in small pull requests, one per group of related changes, as soon as the group is ready. A group never waits for the end of the stage.
- A pull request never mixes approval effort: quick approvals (docs, skills, gate records, logs) and work Juani must read with care (KPI rules, answer keys, README, guards and permissions) go in separate ones. A commit holds one kind of change.
- Title: `G1 · [quick] <what>` or `G1 · [read] <what>` (system work: `SYS · ...`); body with what changed, the verifier report and the decision Juani must take.
- Juani approves by merging. Only his comments are read and acted on.
- Message format: `<scope>: <what>`. Scopes in the root: `data`, `semantic`, `genie`, `evaluation`, `agent`, `ci`, `docs`, `scripts`, `chore`. In `private/`: `handover`, `logs`.

## Decision records

One file per decision in `docs/decisions/`, named `nnnn-slug.md`, with five sections: Title, Status, Context, Decision, Consequences.

| Numbers | Source |
| --- | --- |
| 0001 to 0003 | System decisions: public system and private notes (0001), autonomy and learning loop (0002), branches and pull requests (0003) |
| 0004 to 0014 | Handover decisions D1 to D11, in order (D1 = 0004, D11 = 0014) |
| 0015 onward | New decisions, in the order they are taken |
