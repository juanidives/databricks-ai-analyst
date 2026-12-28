# 0027 — What stage 3 does and where it writes

## Status

Proposed by the project manager, December 2026. Approved when Juani merges. Changes one row of the table "Who writes where" in the conventions. The questions, the targets and the KPI rules stay the same.

Changed by decision 0009 in December 2026: there is no app and no second final test. Of the table below, only the two rows of decision 0017 stay. In their place, stage 3 also writes the five conversations and their results in `evaluation/`. Points 4 and 5 no longer apply. The other points stay.

Changed by decision 0029 in December 2026: for the states in the answers only, stage 3 also writes in `src/semantic/` and `src/genie/`, and the 20 new questions are back.

## Context

The plan gave stage 3 an agent, a chat app, automated deployment, a README and a demo video. So the conventions let the `stage-agent` skill write only in `agent/`, `.github/workflows/`, `README.md` and `docs/images/`.

Later decisions added work to this stage, and that work lives in other folders:

| Added work | Decision | Where it lives |
| --- | --- | --- |
| 20 new questions with their answer keys, and one more tuning round | 0023, 0026 | `evaluation/`, `src/genie/` |
| The score script asks the app, and not Genie | 0026 | `evaluation/score.py` |
| First deploy to `prod`, and the permissions of the business users | 0017 | `databricks.yml`, `resources/` |
| Test with a second login, and the KPIs checked in `prod` | 0017 | `tests/access/results.md`, `tests/reconciliation/results.md` |
| The app as a resource of the bundle, if decision 0009 ends that way | 0009 | `databricks.yml`, `resources/` |

A rule of the project forbids writing outside the folders of the current stage. Without this decision, stage 3 could not do what decisions 0017, 0023 and 0026 ask for.

## Decision

1. In stage 3, the `stage-agent` skill also writes in the folders of the table above, only for the work of that table.
2. It never writes in `src/semantic/`: a KPI rule does not change in this stage.
3. The files that ask Juani first still ask him: `databricks.yml`, `resources/`, `scripts/`, `evaluation/score.py`, `pyproject.toml` and `uv.lock` (decision 0002).
4. The app works only with the identity of the person who asks. Its own identity gets no permission on the data or on the agent. Decision 0017 asks for the first part, and with the second one, code that used the wrong identity by mistake would get nothing.
5. The app is built and measured first. `prod`, the automated deployment, the README and the demo come after the final test.
6. `prod` is deployed from `main` only: a change is merged first, and deployed after.

## Consequences

- The rules for writing questions, running a round and reading the answers stay in the `stage-evaluation` skill. `stage-agent` points to them and does not copy them.
- The order protects the date: the free use of Genie ends at the end of January 2027 (risk R9), and most of the questions of this stage are asked while the app is built and measured.
- The two weeks of the plan do not count the added work. The project manager gives a new estimate after the deploy test, when the tool of the app is known.
- Each phase can be published on its own (risk R6). If time runs out, the app with its score comes before the automated deployment.
