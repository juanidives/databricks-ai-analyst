# 0031 — One door for business users, the same in every project

## Status

- Decided by Juani, December 2026. The wording is approved when Juani merges it.
- Changes who reads gold (decision 0017) and which catalogs a business user enters (decision 0028).
- Answers question 8 of G3.
- The KPI rules, the instructions of the agent, its SQL examples and the published score stay the same.
- Applied in `dev` and in `prod`, December 2026. The second login passed 100 of 100 checks in `prod`, with the warehouse just started ([access results](../../tests/access/results.md#one-door-for-business-users-in-prod)).

## Context

Business users could read two layers of `prod`: the metric views and gold. Two problems came up:

- After the SQL warehouse stops, Databricks refuses the first queries of a business user on the gold tables with customer data. No KPI and no question to the agent failed in any test ([access results](../../tests/access/results.md#the-second-login-on-the-version-with-the-states)). The cause is not known.
- The rule did not scale. The agent took the names of the categories from a gold table, so closing gold needed an exception for that table. The next project would need its own exceptions, and knowing what business users read would mean looking at each table.

| Option | For | Against |
| --- | --- | --- |
| Business users keep gold, and the limit is accepted | Nothing changes | A person is refused in ordinary use, because the warehouse stops after 10 minutes without questions |
| Gold is closed, except for the tables that an agent needs | Small change | One exception per table and per project |
| Business users read views in `prod_access` | One door | That catalog holds the access list, with e-mails, and the mask key. Readers would enter the place that must stay closed |
| Business users enter `prod_semantic` only, with a view for what is not a KPI | One rule for every project, and nothing to remember | A reader loses the detail that no KPI uses: the day of a purchase, the product, the canceled orders one by one and the masked customer codes |

The last one also follows Databricks: a person needs permission on the metric view only, not on its tables, and the filter still follows the person who asks ([documentation](https://docs.databricks.com/aws/en/uc-semantics/metric-views/manage)).

## Decision

1. Business users enter `prod_semantic` only. Bronze, silver, gold and everything in `dev` belong to the data team. There are no exceptions by table or by project.
2. What a business user or an agent needs goes to `prod_semantic.<project>`: a KPI as a metric view, anything else as a view.
3. `prod_access` is a safe, not a door. It holds the access list and the mask key, and no business user enters it.
4. Each project has its own group, `business_<project>`, which reads only the schema of that project. The first one is `business_olist`.
5. The group `data_admin` owns the metric views and the views, not a person.
6. A view with customer data never shares sample values with Genie.
7. A check fails when a business group has any other permission.

Dimensions shared by several projects will go to a schema `shared`, when a second project needs one.

## Consequences

- The areas explore the data through the KPIs, by every dimension of the metric views, down to one order, and through the agent. A reader can no longer add up gold and get a number that differs from the official KPI.
- If an area needs more detail one day, it comes as a view in `prod_semantic.olist`, with the same filter and masks. That is a new decision.
- The filter and the masks stay on the gold tables. The KPIs read those tables, and the filter gives each person their states.
- The agent takes the names of the categories from the view `categories`, with the same content as before. The description that the agent gets and the comment of the column keep their text, and only the comment of the view is new. Decision 0030 asks for a third final test when the instructions, the SQL examples or the metric views change, and does not name the source of the categories. With this record Juani accepts this change without that test. A short check in `dev` showed that the agent still recognizes the categories ([results](../../tests/reconciliation/results.md#the-semantic-layer-as-the-only-source-in-dev)).
- A view reads its tables with the permission of its owner. The bundle gives `data_admin` permission to read the gold schema of each project, because the documentation does not say that the owner of a schema can read the tables of another owner.
- A new project repeats the same steps: its group, created by hand, and its lines in `src/platform/catalogs.sql`, for the entry of the group and the owner of its schemas. The rest is in the bundle, with the name of the project as a variable.
- `tests/access/permissions.py` compares the permissions of every catalog with this rule. It runs with `quality_checks`, in `dev` and in `prod`, and replaces the check that looked at `dev` and `landing` only. It does not read who can use the agent: that is read back by hand in `prod`.
- A deploy updates the agent at once, and the job that creates the view runs after it. So in a workspace that already has the agent, `src/semantic/categories.view.sql` runs by hand once before the deploy, with the names of the two schemas written in, or the agent would point to a view that does not exist.
- The second login moved to `business_olist`, and `business_users` lost its permissions before the test. Otherwise the test would not show that gold is closed. The old group was deleted in December 2026, with Juani's go.
- This change also writes in `src/platform/`, `src/semantic/`, `src/genie/sales_analyst/tables.yml`, `scripts/prebuild.py` and `tests/access/`, which stage 3 does not write otherwise.
