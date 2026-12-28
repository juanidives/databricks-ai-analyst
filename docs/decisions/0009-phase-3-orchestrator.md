# 0009 — People ask in Genie, without an orchestrator or an app of our own

## Status

- Decided by Juani, December 2026, after a test app on Free Edition, wording of the decision included. Closes handover decision D6, which proposed an orchestrator made with the Agent Bricks CLI.
- Drafted by the project manager, approved when Juani merges: what the test app showed, and the last five consequences.
- Changed by decision 0029 in December 2026: the agent changes once more, so there is a second final test, in Genie and with 20 new questions.
- Changed after the second final test, in December 2026 (decision 0030): the check with the data team also covers rankings and shares of the total. In that test Chat mode had 15 right answers of 20, and Agent mode 6.
- Changes decision 0010 (what the demo shows), decision 0013 (there is no agent project), points 2 and 3 of decision 0026 (no checks in the code of an app, and no second final test), rule 5 of decision 0023 (the reader chooses the mode), decision 0027 (what stage 3 does) and the part of decision 0021 about the automated deployment.

## Context

Business users need a place to ask. There were three options:

| Option | For | Against |
| --- | --- | --- |
| Genie, in Databricks | It has conversation, charts and history, with the same KPIs and the same filter by state. Nothing to build or maintain | A wrong sentence can reach the reader |
| An app of our own | Its code can stop some wrong sentences | It covers 3 of the 5 known errors (decision 0026), and its first version has no conversation, charts or history |
| An orchestrator: a second model in front of Genie | It can choose between sources, join answers and take actions | This project has one source and no actions. In a test of five questions, a second model told to answer with what Genie says passed on the three wrong answers |

What the [test app](../../tests/agent-bricks/results.md) showed, with the Agent Bricks CLI (version 0.14.0, December 2026):

- It can be deployed on Free Edition, and the identity of the reader reaches Genie: a manager of one state saw one state.
- Genie already understands the question, writes the query and writes the answer. In the other two of the five questions, the second model left out the note about the states or the period of the number. This was one model (`gpt-oss-120b`) and one AI reader, so it is not a score.
- To use the identity of the reader, Agent Bricks creates a database that keeps every question and answer. An answer is kept as it was written: the one given to a manager was read again with another role of the same login, and it had not changed. Nobody tried it with a manager who reads the answer of someone with more states.

## Decision

1. Business users ask in Genie, in Databricks, in the mode they prefer. The data team recommends Chat mode and explains why: on the same 20 questions it had [15 right answers](../../evaluation/results/2026-12-27-r04.md), against [12 in Agent mode](../../evaluation/results/2026-12-27-r05.md).
2. The project controls the KPI rules, the access and the quality of the agent. It does not control how people use an answer, so the data team recommends and watches:
   - It recommends the table when the text and the table disagree, and a check with the data team before a comparison, a ranking or a share of the total supports a decision.
   - It counts which mode people use, with the audit log of Databricks.
   - It reviews the questions and takes the ones that repeat to the Director of the area (decision 0022).

   What people do decides the next improvement. If most of them use Agent mode, that is the mode to improve and measure next.
3. The score of the final test does not change. Five conversations of three questions, asked once in each mode, show how the agent follows a conversation. Juani approves the questions first, and nothing is adjusted after them.
4. An orchestrator comes in with a second source or an action, such as supplier contracts or opening a claim. An app comes in when readers need something that Genie does not give.

## Consequences

- Stage 3 delivers `prod` with a second login, simple checks in GitHub, the README with a short demo (decision 0010), and the security audit.
- Errors in the text can still reach the reader. The README shows them next to the score.
- Risks R1 and R3 close.
- Two readers read the five conversations, as in decision 0024, and by what counts as correct in decision 0023.
- The checks in GitHub hold no Databricks credential, and Juani starts each deploy on his computer. On Free Edition, an automated deployment would need a stored credential (G3 question 4).
- The agent that goes to `prod` is the version of the final test, because the published score belongs to it. This record adds a rule: a change in its instructions needs a new final test, with 20 new questions.
- A new conversation in Genie starts in Agent mode (decision 0023), so a reader can use it without choosing it. The README shows the score of both modes.
- The [audit log](https://docs.databricks.com/aws/en/admin/account-settings/audit-logs) gives a different name to a question in each mode, and it works on Free Edition (December 2026). So a SQL query on `system.access.audit` can count them without naming anyone. Stage 3 adds that query.
