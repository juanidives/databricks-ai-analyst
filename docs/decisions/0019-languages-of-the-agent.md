# 0019 — Languages of the agent

## Status

Decided by Juani, December 2026, wording included. The context and the consequences were drafted by the project manager and are approved when Juani merges. Replaces the part of decision 0014 about the agent's questions and answers. The README also has a translation to Brazilian Portuguese since decision 0032.

## Context

Decision 0014 put the agent's questions and answers in English, so that everyone can read the project. The data comes from a Brazilian marketplace, and the people who use the agent are commercial managers in Brazil, who ask in Portuguese. An agent tested only in English would be tested in a language they do not use.

## Decision

- The agent is tested and evaluated in Brazilian Portuguese and English.
- It must also answer in Spanish, which is checked with a smaller set of questions.
- The agent answers in the language of the question.
- Each test question has an English translation next to it.
- The suggested questions are in Brazilian Portuguese.
- Files, the agent's name and its instructions stay in English.

## Consequences

- Test questions, suggested questions, the synonyms of the metric views and the answers of the agent quoted in the results are the only text in another language inside the files. A reader without Portuguese follows them through the translation, except for the answers, which are quoted as given. Each synonym in Portuguese translates the name or an English synonym of the same KPI or dimension.
- The synonyms in Portuguese were approved by Juani in December 2026, after the first round: only in Portuguese, the agent marked two official KPIs as not official.
- The agent has one list of suggested questions, the same for every reader, so a reader who asks in Spanish or English sees them in Portuguese.
- The answer key does not change with the language: the same question has the same numbers in the three languages.
- Category names stay in English in the data (decision 0014). In an answer in Portuguese or Spanish the tables show them in English too, and a sentence in Portuguese sometimes translates them ([conversations](../../evaluation/results/2026-12-27-r06.md)). Juani decided in December 2026 to leave it like that, because the agent was not going to change in stage 3 (G3 question 5). Decision 0029 changed it later for another reason, and this choice stays.
- The 50 questions of decision 0023 are 25 in Brazilian Portuguese, 21 in English and 4 in Spanish. The final test has 10, 9 and 1 of them. The two phrasings of a question are in different languages, so the same number is asked in two. Approved by Juani with the question set, December 2026.
- The 20 questions of the second final test (decision 0029) are 10 in Brazilian Portuguese, 8 in English and 2 in Spanish. One of the two in Spanish is asked as the manager of one state. Approved when Juani merges them.
