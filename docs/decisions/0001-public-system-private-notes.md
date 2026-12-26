# 0001 — Public system, private notes

## Status

Decided, December 2026.

## Context

The repository is a public portfolio. It shows how the project is led, so the agent system (`CLAUDE.md`, `.claude/`, `docs/`, `scripts/`) is part of the showcase. Some working notes are not for publication.

## Decision

- The Databricks project and the agent system live in the public repository.
- The handover, the retrospectives and the security reports live only in `private/`, a separate private repository that the public one ignores.
- Public files never name hosts, workspace addresses, account IDs, e-mails or where secrets are kept. Exception (Juani, December 2026): the rules that block agents from reading credentials may name the tools' default files, such as `.databrickscfg`.
- Olist data files are never committed.
- The author e-mail in commit metadata is accepted: it is already public in Juani's other repositories (Juani, December 2026).

## Consequences

- Anyone can read how the work is decided and checked, and rebuild the project.
- The `verifier` checks every public diff against this decision. The `security-auditor` runs before the first public push and before G3.
- A file deleted from the public repository stays in its history, so the check happens before the push.
