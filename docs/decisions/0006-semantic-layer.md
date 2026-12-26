# 0006 — Semantic layer

## Status

Decided in planning, December 2026. Handover decision D3.

## Context

Each area computes the same KPI with a different rule. The rules could live in metric views, in plain views or in the agent's prompt.

## Decision

Metric views. Each KPI is defined once and read by the agent, SQL and Power BI.

## Consequences

- The metric view YAML is the KPI dictionary, with a description, a display name and synonyms per measure. There is no second dictionary in Markdown, because it would drift.
- A measure changes only with Juani's approval at a gate.
