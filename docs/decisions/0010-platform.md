# 0010 — Platform

## Status

Decided in planning, December 2026. Handover decision D7. The demo changed with decision 0009: it shows Genie, because there is no app. Changed by Juani in December 2026: the demo is a short screen recording in the README, without voice, and not a video.

## Context

The project could run on Databricks Free Edition or on a paid trial.

## Decision

Free Edition: zero cost, and anyone can reproduce the project.

## Consequences

- The [Free Edition limits](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations) apply: up to 3 apps per account, each stopping 24 hours after it starts; one AI Search endpoint; one active pipeline per type; no Knowledge Assistant.
- A visitor cannot open the workspace, so the demo is a short screen recording, a GIF in the README.
- Inactive accounts can be deleted (risk R2), so the repository rebuilds everything.
