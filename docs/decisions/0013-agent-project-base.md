# 0013 — Base for the agent project

## Status

Decided in planning, December 2026. Handover decision D10. The orchestrator tool itself is confirmed in decision 0009.

## Context

The project could start from the [Databricks Agent Foundry](https://github.com/databricks-solutions/databricks-agent-foundry) or from bundles with the Agent Bricks CLI.

## Decision

Bundles with the Agent Bricks CLI. The Foundry standardizes work across many teams and needs resources that Free Edition may lack.

## Consequences

- Two ideas come from the Foundry: the Genie configuration as separate files, and two MLflow experiments (development evaluation and production traces).
- A reviewer reads SQL in a pull request, not one large JSON file. `scripts/prebuild.py` assembles the JSON.
