# 0002 — Autonomy and learning loop

## Status

Decided, December 2026. The third exception was added by Juani later that month, and `evaluation/score.py` joined it when the evaluation started.

## Context

One person owns the project and has limited hours each week. Juani's time goes to decisions, not to approving each file.

## Decision

- Agents work on their own inside a stage. They stop for gate decisions, spending, approval of the question set and its answer keys, changes to a KPI rule or an approved answer key, and anything that cannot be undone.
- Agents build the system files a stage needs without stopping. The `verifier` checks each new skill or checklist before it is used, and Juani reviews system changes in one batch at the next gate.
- Three exceptions:
  - The first build from the handover stops for review at the end of each block.
  - The git guards and permissions (`scripts/hooks/`, `.claude/settings.json`) always need Juani's OK.
  - Agents ask Juani before they change `databricks.yml`, `resources/`, `scripts/`, `evaluation/score.py`, `pyproject.toml` or `uv.lock`, with a tool or a command. What these files say can run on Juani's computer: the bundle can start a script each time the CLI loads it, even only to validate.
- Nobody edits `.venv/` by hand. Its packages change only through `uv.lock`.
- Every work session and every gate ends with a retrospective in `private/logs/lessons.md`. Each lesson changes the file it affects.

## Consequences

- Juani decides at a few known points, with the evidence ready.
- The question appears when an agent uses the file editing tools. Before a terminal command that changes one of those files, such as `uv add`, the agent asks in the conversation.
- A lesson that changed no file is still open and is applied in the next session.
