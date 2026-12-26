# 0003 — Branches and pull requests

## Status

Decided, December 2026. Agents start using git once `docs/pipeline.md` marks the git guards as installed.

## Context

Agents write most of the files in a public repository. Approval must stay with Juani, and the history must stay intact.

## Decision

- Until the git guards are installed, Juani runs every git command.
- After that, agents commit freely on a branch, one per group of changes: `g1/<slug>` to `g3/<slug>` for stage work, `sys/<slug>` for system work.
- Agents never commit on `main`, push to it, force push, rewrite history, delete branches or tags, or merge, close or approve pull requests.
- Work goes out in small pull requests, one per group of related changes, as soon as the group is ready. A group never waits for the end of the stage.
- A pull request never mixes approval effort: quick approvals (docs, skills, gate records, logs) and work Juani must read with care (KPI rules, answer keys, README, guards and permissions) go in separate ones. The title says which: `[quick]` or `[read]`.
- Before every push to the public repository, the `verifier` checks the outgoing diff: a pushed branch is public at once.
- Juani reads everything before he approves, and approves by merging.
- A branch with 20 commits or 48 hours without a pull request stops, and Juani is told.

## Consequences

- No pull request waits because a heavy change sits next to a light one.
- A new branch starts from `main`, so a group that builds on another waits for its merge.
- Each gate leaves a pull request that shows what changed, what the verifier found and what Juani decided.
- The full rules are in `docs/conventions.md`, under "Branches, commits and pull requests".
