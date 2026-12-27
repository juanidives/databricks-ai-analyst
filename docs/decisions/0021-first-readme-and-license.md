# 0021 — First README and license

## Status

- Decided by Juani, December 2026: a first README at G1, the automatic check of pull requests (`pr.yml`) in stage 3, and the MIT license for the code.
- Decided by Juani, December 2026: the README has no table of perfect results, and public documents give month and year instead of the exact day, and numbers with two decimals or none.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences and the README itself.

Answers G1 questions 3 and 4.

- Changed by decision 0009 in December 2026: the checks of pull requests hold no Databricks credential, and there is no automated deployment.

## Context

The repository is public and had no README and no license. A visitor saw folders and no explanation, and without a license nobody may reuse the code.

The plan created a simple `pr.yml` in stage 1, while the conventions let only stage 3 write the README and the workflows.

## Decision

- The project manager writes the first README at G1, with the results of stage 1. From stage 3 on, the `stage-agent` skill keeps it.
- `pr.yml` waits for stage 3, together with the automated deployment. It needs a Databricks credential in GitHub, and that credential is set up once, with the rules of `prod`. This changes the plan.
- The code is under the MIT license. The Olist data keeps its own license, CC BY-NC-SA 4.0, and stays out of the repository.

## Consequences

- Until stage 3, the checks run on Juani's computer: `databricks bundle validate` before each deploy, and the `verifier` before each push.
- The README shows KPI values with their date and version, and links to `src/semantic/` for the definitions. It is not a second KPI dictionary.
- The README lists what is checked and against what. The results, with their date and version, stay in the evidence files it links to: a table where everything matches does not convince a visitor.
- The README and the documents it links to say `December 2026`. The exact day is in the history of Git, and the version of each result leads to it. Dates of the Olist data, file names and the private log keep the day.
- The README says that the agent has no accuracy score yet. Stage 2 adds the score.
- The banner and the diagram are SVG files in `docs/images/`, next to the screenshots of stage 3.
