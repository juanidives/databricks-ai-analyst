# Gates

Record of each gate. Juani decides.

| Gate | Closes | Date | Decision |
| --- | --- | --- | --- |
| G1 | Data and KPIs | | Open |
| G2 | Evaluation | | Not started |
| G3 | Agent and app | | Not started |

## G1 — Data and KPIs

### Verifier summary

Not run yet.

### Open questions

1. KPIs by dimension. The plan offers every KPI by category, seller and payment type, but one order can have several of each. Summing orders across categories would then exceed the total, and a canceled order may have no items, so no category. Which dimensions are valid for which KPI? **Answered: decision 0016.**
2. Other KPI rules. Decision 0007 covers revenue and orders. Still open: what counts as canceled, mean or median delivery time, tolerance for delays, orders with two reviews, and the time window for repeat customers. **Answered: decision 0016.**
3. Who writes `pr.yml` and the first README. The plan creates a simple `pr.yml` in phase 1 and says each phase can be published on its own. The conventions let only `stage-agent` write `.github/workflows/` and `README.md`.
4. License. The plan includes a `LICENSE` file; the conventions do not list it, and no license is chosen for the code.
5. Minimum group size. A result about very few customers, such as one state in one month and one category, can point to one person (decision 0017). How many customers must a group have before the agent shows it? **Answered: decision 0018, no minimum.**

### Decision

Open.

## G2 — Evaluation

### Verifier summary

Not run yet.

### Open questions

1. What the targets apply to. The plan measures them on the set of 40 questions in one place and on the final test in another. The final test is 25% of the set, about 10 questions, so one error moves a question type by many points.
2. How the 25% is held back. The 40 questions are 24 different ones, 16 of them with two phrasings. If the two phrasings of a question fall in different sets, the final test is no longer unseen.
3. When the targets are fixed. Decision 0012 reviews them after the first benchmark round. Changing a target after seeing a score can look like moving the goalposts.
4. Who checks the sentence. The benchmark compares the table of the answer with the answer key, not the text the reader sees first. The table can be right and the sentence wrong: in a list of 100 orders, the agent wrote 59.00 as the lowest revenue, and it was 13.99 ([first questions](../tests/reconciliation/results.md), 2026-12-25).

### Decision

Not started.

## G3 — Agent and app

### Verifier summary

Not run yet.

### Open questions

1. Second login. Business users read only `prod`, and the first permission waits for a test with a second login (decision 0017). Does Free Edition allow a second user? If not, how is the filter proven?

### Decision

Not started.
