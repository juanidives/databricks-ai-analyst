# 0028 — One catalog per environment and layer

## Status

Decided by Juani, December 2026. Changes where the raw files live (decision 0015) and how a business user enters the data (decision 0017). The KPI rules, the questions and their answer keys stay the same. Decision 0031 closes `prod_gold` to business users.

A first version, with one catalog per environment, was built in `dev`. Juani changed it before the merge, after comparing the two side by side.

## Context

Every table lived in `workspace`, the default catalog of Free Edition, with the environment as a prefix of the schema: `dev_gold`, `prd_gold`. Three things did not scale:

- Only a prefix separated `dev` from production, and a business user had permission to enter the catalog that also holds `dev`.
- No schema named its project. A second project with a table `customers` would collide with the one of Olist.
- Production had two names: `prod` in the jobs, the pipeline and the agent, and `prd` in the schemas.

Unity Catalog has three levels, catalog, schema and table, and no folders inside a schema. Environment, layer, project and table are four, so two of them share a name. The options:

| Option | Example | For | Against |
| --- | --- | --- | --- |
| Catalog per environment, schema per project and layer | `dev.olist_gold.fct_orders` | The [pattern of Databricks for small organizations](https://docs.databricks.com/aws/en/getting-started/starter-journey/data-governance-strategy/small-organizations). Between `dev` and `prod` only the catalog changes | The project is a prefix, not a level. Business users enter the catalog that also holds bronze and silver |
| Catalog per environment and layer, schema per project | `dev_gold.olist.fct_orders` | A Databricks employee [supports it](https://community.databricks.com/t5/administration-architecture/unity-catalog-design-in-single-workspace-dev-prod-catalogs-and/td-p/143250) for a single workspace | Ten catalogs instead of two, with the KPIs and the access list. The number stays the same when projects are added |
| Catalog per project and environment | `olist_dev.gold.fct_orders` | Each project is closed in itself | [Advised against](https://community.databricks.com/t5/technical-blog/how-to-structure-unity-catalog-like-a-pro-real-world-hierarchy/ba-p/120125): the catalogs multiply |

## Decision

- Each catalog is one environment and one layer: `dev_bronze`, `dev_silver`, `dev_gold`, `dev_semantic`, `dev_access`, and the same five with `prod`.
- Each project is one schema, with the same name in every catalog: `prod_gold.olist.fct_orders`. A new project adds its schema and touches no other.
- The raw files live once, in the catalog `landing`, with one schema per project. Both environments only read them, so production never depends on `dev`.
- `sandbox` holds courses and trials. Nothing in `dev` or `prod` reads from it. It is created by hand and is not part of the project.
- The group `data_admin` owns the catalogs and schemas, not a person. Business users can enter `prod_semantic` only (decision 0031).
- Permissions to read are given per project, on the schema, and never on a whole catalog.
- One word for production everywhere: `prod`.

The [structure page](../databricks-structure.md) shows it in one diagram, with the steps to add a project.

## Consequences

- Free Edition has a single workspace, so permissions separate the environments. A company would also use one workspace for each.
- The metric views keep their own catalog. The pattern of Databricks puts them in gold; here the catalog is what separates the readers of the KPIs from the data team, which works in gold (decision 0031).
- A permission on a whole catalog would open the next project to the same readers, whatever it holds. That is why the permissions stay on the schema.
- The catalogs belong to no project. `src/platform/catalogs.sql` creates them, sets their owner and lets the business users enter one of them. It runs by hand, because in Free Edition a bundle cannot create a catalog: tried in December 2026, the API asks for a storage address and SQL does not. Two parts go before the first deploy, and one after the first deploy to each target, to give its schemas to `data_admin`. Inside `landing`, the target `dev` owns the schema and the Volume of Olist, because two targets cannot own the same resource (decision 0015).
- The group `data_admin` is created by hand, like the group of the business users. An owner can do everything, also delete production and read the original customer codes. When the team grows, the people who only work with the data get another group, `data_ai`.
- The filter and the mask live in `prod_access`, which business users cannot enter. Databricks applied them without a permission on their schema when everything shared one catalog ([access results](../../tests/access/results.md#a-second-login-in-prod)). With separate catalogs it does the same: the second login passed its 106 checks again after `prod` moved, and those of the manager and the Board passed without any permission on `prod_access` ([results](../../tests/access/results.md#the-second-login-after-the-move), December 2026). A later test showed that it does not always hold: after the warehouse stops, queries on gold are refused.
- Known limit, accepted by Juani in December 2026: right after a row is added or changed in the access list, Databricks can refuse a query on `prod_gold` that the same person had already asked, with an error about a permission on `prod_access`. In the tests the next try worked. No answer showed data that the person may not see, and neither the KPIs nor the agent failed. The cause is not known. Giving the group the entry to `prod_access` did not remove the error, so that permission was taken back. The next permissions would open the list, which holds e-mails.
- The limit is wider than the one accepted (December 2026). After the SQL warehouse has stopped, Databricks refuses the first queries of a business user on `prod_gold`, without any change in the list. The tables by state answer after a KPI, and the customer codes only after the technical role has read them. No KPI and no question to the agent failed in any test, and no answer showed data that the person may not see ([results](../../tests/access/results.md#the-second-login-on-the-version-with-the-states)). Entering the schema too did not solve it. Decision 0031 takes `prod_gold` from business users, so the limit does not reach them: with the warehouse just started, the second login got every KPI and every answer of the agent ([results](../../tests/access/results.md#one-door-for-business-users-in-prod)).
- `access_checks` runs only on the catalogs of `dev`. That nobody else can enter them, or `landing`, is checked by `tests/access/permissions.py`, for every catalog (decision 0031).
- The agent reads tables with other names and the same content. The published score belongs to the version before this change, and the next final test measures the new one.
- A deploy over the old names deletes the old schemas before the new ones hold any data. In each target, the old schemas, the Volume and the pipeline are taken out of the bundle first (`databricks bundle deployment unbind`), and `databricks bundle plan` shows no deletion before the deploy. The old pipeline also gets another name, because Databricks refuses two with the same one. They were deleted by hand at the end, in December 2026, together with the catalog `dev` of the first version: with Juani's go, after every check matched and the copies of the files, the access lists and the keys were compared with the old ones.
- The access list and the mask key are copied from the old schema before the first pipeline update. With a new key every masked code would change (decision 0017).
- This change also writes in `scripts/prebuild.py`, `evaluation/score.py` and `tests/access/access_rules.py`, because they build the names of the tables.
