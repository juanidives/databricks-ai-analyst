# 0008 — Evaluation method

## Status

Decided in planning, December 2026. Handover decision D5. Decision 0023 replaces the part about judges: the AI judge also reads the text of the answers that have an SQL answer key.

## Context

The agent is released only if its numbers are right. Accuracy could be measured with an answer key in SQL or with automatic judges only.

## Decision

Answer key in SQL: a number is right or wrong. Judges are used only where there is no SQL.

## Consequences

- Each question with a number has a SQL query on top of the metric views. Juani approves the set before the first benchmark round.
- Genie benchmarks compare the agent's result with the answer key's result.
- Out-of-scope questions have no SQL. They are evaluated against a note that describes the expected refusal.
