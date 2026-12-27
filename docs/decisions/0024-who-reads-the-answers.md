# 0024 — Who reads the answers of a round

## Status

Proposed by the project manager in December 2026, after a trial and before any benchmark round. Approved when Juani merges. Replaces rule 4 of decision 0023. The targets stay the same, and what counts as correct gets one example.

## Context

An answer is correct when its number and its text are both right (decision 0023). Rule 4 of that decision gave the reading of the text to the AI judge of the Databricks benchmark, and nobody had run it here yet.

A trial in December 2026 ran 8 questions outside the set twice in that benchmark. One run asked for Chat mode. The other started with a command that ignores the mode, and the API does not say which one it used. Both gave the same verdicts:

- Each result has the query and its table, or a text when there is no query. Never both, so nobody can read the sentence that came with a table.
- One question was a control. Its note asked for the notice of an unofficial calculation on an official KPI, and said that without it the answer is wrong. In our tests in Chat mode the agent has never given that notice on an official KPI, and the judge rated the answer as good, both times.
- For the profit margin, which the data cannot answer, the judge said "needs review" when the agent refused, and also when it calculated a margin without costs.
- The judge found the wrong number of the other control, and accepted the extra columns that the note accepts.

The same 8 questions, asked in conversations, came back with their text. Two readers read them without seeing each other's verdict:

- Both found a wrong sentence in 4 answers. In one, the table was right: the text said that the shortest delivery took 4.07 days, and the table has one of 3.87.
- The `verifier` found one in 3 more answers, which the project manager had passed as right. They said that a number covers all orders, or only the canceled ones. The rules of those KPIs say something else (decisions 0007 and 0016).

One reader was not enough, and the one who missed the errors is the one who tunes the agent.

## Decision

Rule 4 is now:

> For the score, each question is asked once, in a new conversation in Chat mode. A script compares the number with the SQL answer key that Juani approved. The project manager and the `verifier` read every answer, each without seeing the verdict of the other. An answer is right only when both say that it is right. The AI judge of the Databricks benchmark gives a second opinion, and it does not change the score.

- A number that the script called wrong is right only when both readers say so, and both say why. One reader is enough to call a number wrong. An empty reply or a failed query is always wrong.
- The `verifier` reads each round once. Nobody asks for another reading to get another verdict.
- A sentence that says wrongly what a KPI counts is a wrong sentence, also next to a right number. Example: "this value covers all orders", about the product revenue, which leaves out canceled and unavailable orders.

## Consequences

- The project manager tunes the agent and also reads its answers. With this rule it cannot raise a score alone.
- In 4 of the 8 trial answers, the agent wrote that a sales number covers all orders. The first round can show many wrong answers for this one reason, and the tuning has to fix it first.
- The results file shows the verdict of each reader and the text of every answer. Anyone can check them.
- The two readers are AI agents. Juani can open any answer in Databricks and disagree before he merges the results.
- The judge rates another answer to the same question, because the benchmark asks again on its own. A different verdict can mean that the agent did not answer the same twice.
- Agent mode, measured once for information (decision 0023, rule 5), has no comparison by the script. The two readers compare its numbers with the answer keys.
