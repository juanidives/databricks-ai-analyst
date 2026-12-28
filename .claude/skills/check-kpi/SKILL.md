---
name: check-kpi
description: Checklist for gate G1 (Data and KPIs) of the Databricks AI Analyst project. Use when verifying the bundle, the pipeline, the metric views, the KPI reconciliation or the Genie Agent configuration before Juani decides the gate.
---

# G1 checklist: Data and KPIs

Answer each item with the file that proves it. An item without proof is not passed. Items marked **B** are blockers.

## KPI rules

1. **B** Each of the ten KPIs has a measure: product revenue, freight revenue, orders, average order value, items per order, cancellation rate, delivery time (median), on-time delivery, average review score, repeat customers.
2. **B** Each measure follows the rule Juani decided (decisions 0007 and 0016). Compare the expression, not only the description.
3. **B** No rule is still pending in those records.
4. Each measure has a display name, a description that states its rule, and synonyms.
5. No KPI is defined in a second place: not in gold, not in the Genie instructions, not in Markdown. The one exception is `dim_person` (decision 0017).

## Reconciliation

6. **B** `tests/reconciliation/results.md` shows every KPI against its manual query, for the total, one month and one customer state, and every line matches: counts exactly, money to the cent, rates and averages to 4 decimals.
7. **B** Each manual query reads silver, not gold and not the metric view, and follows the decision record.
8. **B** Gold matches the CSV files row by row and in total price and freight. Every difference is explained by a written cleaning rule.
9. The results name a date and a commit, and no file in `src/olist_etl/transformations/` or `src/semantic/` changed after that commit. If you cannot tell, ask the project manager.

## Double counting

10. **B** No join multiplies rows: payments and reviews are not joined to items at item grain before a sum.
11. **B** Each dimension is offered only for KPIs where it is valid, as decided. An order with several categories, sellers or payment types is not counted more times than the decision allows.
12. Repeat customers uses the person (`customer_unique_id`), not the order's customer (`customer_id`).

## Pipeline and bundle

13. Bronze is a faithful copy: no filter, no type change.
14. Each silver cleaning rule has its reason in a comment.
15. Each gold table states its grain, and its columns have comments in business words.
16. **B** No host, user name, e-mail or fixed ID in `databricks.yml`, `resources/` or `src/`. The name of the target starts the name of each catalog, and the schema comes from a variable, except `landing`, a fixed name that both targets read (decision 0028).
17. Every deployed resource is in the bundle, with names as in the conventions.
18. `data/README.md` explains the download and upload, names the license and credits Olist. **B** No data file is committed, and the profile holds only aggregates.

## Genie Agent

19. The configuration is in `src/genie/sales_analyst/`, and its metric views and views exist in the semantic schema (decision 0031).
20. The instructions state the period of the data, the currency and what is out of scope, and tell the agent to say so instead of guessing.
21. No SQL example redefines a KPI: it uses the measure.
22. **B** Nothing in the configuration comes from a question held back for the final test.
23. `tests/reconciliation/results.md` shows the answers of the agent against direct queries, in English and in Brazilian Portuguese, with a smaller check in Spanish. It names the commit and the mode (Chat or Agent) of each round, and says what was not tested. What failed is listed as open for stage 2, wrong sentences included. No file in `src/genie/` changed after the last commit it names. If you cannot tell, ask the project manager.
24. **B** Sample values are off for every metric view, and on only for columns without customer data (decision 0017).

## Access and customer data

25. **B** `tests/access/results.md` shows that a manager gets only their states, that the Board gets the total, that a person outside the list gets nothing, and that only the technical role sees original customer codes. It names a date and a commit, and covers the gold tables, the metric views and the answers of the agent.
26. **B** No postal code, city or review text of a customer goes beyond bronze, and no e-mail of the access list is in the repository.
27. **B** Nobody outside the data team has permission in `dev`, in any layer, gold and metric views included (decision 0017).

## Can it be explained

28. Each choice in the pipeline and the metric views has a reason a business reader would follow. List any piece that is more complex than the number it produces needs.
29. The open questions of G1 in `docs/gates.md` are answered or moved to a later gate with a reason.
