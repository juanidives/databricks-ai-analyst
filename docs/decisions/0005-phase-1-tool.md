# 0005 — Phase 1 tool

## Status

Decided in planning, December 2026. Handover decision D2.

## Context

Managers ask questions in natural language and need a number back. The agent could be a Genie Agent or an agent written in code.

## Decision

Genie Agent. Its configuration can be audited, it has native benchmarks, and there is less code to defend.

## Consequences

- The Genie Agent is a bundle resource. It needs the direct deployment engine and Databricks CLI 1.10 or later.
- Code for an agent comes only in phase 3, after the Genie Agent passes the acceptance criterion.
