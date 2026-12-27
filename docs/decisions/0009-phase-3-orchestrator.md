# 0009 — Phase 3 orchestrator

## Status

Pending. The first half of the week 1 test passed in December 2026: a sample agent made with the CLI (version 0.14.0) runs on a local machine and answers with a model of the Free Edition account, with memory, sessions and tracing turned off. The deploy confirms or changes this decision, as the first step of stage 3. Handover decision D6.

## Context

Phase 3 adds an orchestrator agent that queries Genie. It could be built with the Agent Bricks CLI or with the official app template. The Agent Bricks CLI may need Lakebase, which could stop it from running on Free Edition (risk R1).

## Decision

Proposal: Agent Bricks CLI, with no memory or sessions in version 1. The fallback is the official app template.

## Consequences

- The app asks Genie in Chat mode, the mode that the evaluation measures (decision 0023).
- The deploy test also covers service principal access. It creates an app, one of the three that Free Edition allows (decision 0010), so it waits for Juani's go.
- The sample project comes with a model that Free Edition does not list. The model must be set by hand.
- On Windows, the local run needs Python 3.12: with a newer version the command `agentbricks dev` tried to compile packages and stopped.
- With the Agent Bricks CLI, `agent/` stays exactly as `agentbricks init` creates it, because moving its files would break the deployment.
