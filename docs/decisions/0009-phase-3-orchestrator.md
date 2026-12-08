# 0009 — Phase 3 orchestrator

## Status

Pending. Confirmed or changed by the week 1 test. Handover decision D6.

## Context

Phase 3 adds an orchestrator agent that queries Genie. It could be built with the Agent Bricks CLI or with the official app template. The Agent Bricks CLI may need Lakebase, which could stop it from running on Free Edition (risk R1).

## Decision

Proposal: Agent Bricks CLI, with no memory or sessions in version 1. The fallback is the official app template.

## Consequences

- The week 1 test also covers service principal access.
- With the Agent Bricks CLI, `agent/` stays exactly as `agentbricks init` creates it, because moving its files would break the deployment.
