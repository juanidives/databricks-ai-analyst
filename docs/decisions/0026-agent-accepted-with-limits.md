# 0026 — The agent is accepted with its limits

## Status

- Decided by Juani, December 2026, after the final test: the agent passes gate G2 with its limits written down, the score is published as it is, the code of the app takes over what the prompt did not solve, and 20 new questions measure the agent again in stage 3.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences, and the details of the new test.
- Changes two rules for the next final test only: what is measured is the answer of the app, and not the one of Genie in Chat mode (rule 5 of decision 0023 and rule 4 as decision 0024 wrote it). Who reads the answers and what counts as correct stay the same.
- Points 2 and 3 changed by decision 0009 in December 2026: there is no app, so its code checks nothing and there is no second final test. The agent stays accepted, with the same limits and the same score.
- Changed again by decision 0029 in December 2026: the agent says which customer states each answer covers, and a second final test measures that version, in Genie and with 20 new questions.

## Context

The final test had 15 right answers of 20 ([results](../../evaluation/results/2026-12-27-r04.md), December 2026, Chat mode, version `8ee5c88`). Two of the four targets of decision 0023 are not met:

| Type | Right | Target | |
| --- | --- | --- | --- |
| Direct KPI | 9 of 10 | 10 of 10 | not met |
| Comparative | 1 of 4 | at least 3 of 4 | not met |
| Unofficial calculation | 3 of 4 | at least 3 of 4 | met |
| Out of scope | 2 of 2 | 2 of 2 | met |

- The number is right in the 18 answers that have one. The 5 errors are in the text: 4 wrong sentences and 1 missing notice.
- The comparisons had 4, 5 and 5 right answers of 8 in the three tuning rounds. New rules in the prompt did not solve them.
- Decision 0023 leaves the next step to Juani. The other option was another attempt now, with 20 new questions and one tuning round at most.

## Decision

1. The agent is accepted for stage 3 with its limits written in the README and in the gate record. The targets do not change, and the two that are not met stay on record as not met.
2. In stage 3, the code of the app does two things that the prompt does not guarantee: it adds the notice to every unofficial calculation, and it checks the sentences about trends against the table before the reader sees them. The code finds an unofficial calculation by reading the query, because the agent can leave out the column that marks it.
3. Then there is a new final test, on the answer that the app shows and not on the one of Genie alone. It has 20 new questions, with the same types and the same targets. Juani approves the questions and their answer keys before the test. There is one tuning round at most before it (decision 0023).
4. The 20 questions of this final test have been seen, so they move to the tuning set with this record. The code of the app can be built and tried with them.

## Consequences

- Stage 3 starts with an agent that got every number right in the final test and can write a wrong sentence next to it. A number can fail too: asked again by the benchmark of Databricks, 16 of the 18 were right. The README says both.
- The score of 15 of 20 belongs to this version, without the app. The app gets its own score, and Juani sees it before G3.
- Code can check a trend against a table. It does not catch every wrong sentence: two of the five errors, about what a KPI counts and how many categories were compared, can come back.
- The new test should run before the end of January 2027, when the free use of Genie ends (risk R9). If the app is not ready by then, Juani decides with the cost on the table.
- The set grows from 50 to 70 questions: 50 for tuning, all of them seen, and 20 new ones for the final test.
- The notice comes with the formula in business words (decision 0022), so the app has to write both when the agent leaves them out.
- `evaluation/score.py` asks Genie and not the app, so it needs a change in stage 3. Juani gives his OK first.
- Stage 2 did not measure five behaviors that the rules ask for: the advice, a tie, a table that is not one of the sources (decision 0020), a reader who sees only some states, and the refusal of a profit margin. They move to G3.
