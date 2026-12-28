# How the data is organized in Databricks

One structure for every project: where each table lives, who can enter and why. This project is the first one to use it, and the next ones start from here.

<p align="center">
  <img src="images/databricks-structure.svg" alt="Animated diagram. A table has a name with four parts: environment, layer, project and table. The raw files live once, in landing, and dev and prod read them. Dev and prod have the same five catalogs: bronze, silver, gold, semantic and access, with one schema per project in each. Business users enter prod_semantic only, through the group of their project" width="100%"/>
</p>

---

## 🔤 How to read a name

`prod_gold.olist.fct_orders`

| Part | Here | What it says |
| --- | --- | --- |
| Environment | `prod` | Is it the version that people use, or the one where changes are tested? |
| Layer | `gold` | How ready is the data? |
| Project | `olist` | Whose data is it? |
| Table | `fct_orders` | What is inside? |

The same table of a finance project would be `prod_gold.finance.fct_orders`. The two never collide, and nobody has to learn a second rule.

---

## 🗄️ What each catalog holds

| Catalog | Holds | Who enters |
| --- | --- | --- |
| `landing` | The raw files, exactly as downloaded. Once, for both environments | Data team |
| `dev_bronze`, `prod_bronze` | An exact copy of the files, as tables | Data team |
| `dev_silver`, `prod_silver` | Clean, typed data | Data team |
| `dev_gold`, `prod_gold` | The star schema, with the filter by state and the masks | Data team |
| `dev_semantic` | The KPIs and the views next to them, to test | Data team |
| **`prod_semantic`** | **The official KPIs, and any view that a business user or an agent needs** | **Data team, and the business users of each project** |
| `dev_access`, `prod_access` | The access list, the key of the masks, and the functions that filter and mask | Data team |
| `sandbox` | Courses and trials. Nothing in the projects reads from it | Data team |

---

## 🧭 The decisions, and what they avoid

| Decision | Reason | What it avoids |
| --- | --- | --- |
| One catalog per environment and layer, one schema per project ([0028](decisions/0028-one-catalog-per-layer.md)) | A new project adds a schema and touches no other. The number of catalogs stays the same | One catalog per environment, such as `dev.olist_gold`: the project is only a prefix, and business users enter the catalog that also holds bronze and silver. One catalog per project: the catalogs multiply |
| Raw files once, in `landing` ([0028](decisions/0028-one-catalog-per-layer.md)) | Both environments start from the same files, and nothing is uploaded twice | A copy of the files in each environment, and two versions of the same data |
| Business users enter `prod_semantic` only ([0031](decisions/0031-one-door-for-business-users.md)) | One rule for every project. To know what the business reads, look in one place | Opening gold, or closing it with exceptions by table: the next project would need its own exceptions |
| The access list is a safe, not a door ([0031](decisions/0031-one-door-for-business-users.md)) | It holds e-mails and the key of the masks | Publishing views for the business in the same catalog |
| One group per project, `business_<project>` ([0031](decisions/0031-one-door-for-business-users.md)) | A person sees the projects of their groups, and nothing else | One group for every business user |
| A group owns the catalogs, the schemas and the views, not a person ([0028](decisions/0028-one-catalog-per-layer.md), [0031](decisions/0031-one-door-for-business-users.md)) | The data does not depend on one login | The person who deploys as the owner |
| The filter and the masks sit on the gold tables ([0017](decisions/0017-access-and-customer-data.md)) | They follow the person who asks, in SQL, in the KPIs and in the agent | A filter in each report |

---

## ➕ Add a project

The example is `finance`. The catalogs already exist, so nothing there changes.

1. **Name it.** One word, the same in every catalog. In its bundle, the variable `project` names the schemas of `dev` and `prod`. The landing layer writes it in two more places: the schema in [`landing.schema.yml`](../resources/landing.schema.yml) and `landing_path` in [`databricks.yml`](../databricks.yml).
2. **Create its group** in Databricks, `business_finance`, with access to SQL only and nobody in it.
3. **Add its lines** to [`catalogs.sql`](../src/platform/catalogs.sql): the entry of the group to `prod_semantic`, and `data_admin` as the owner of its schemas. Each part of the file says when it runs.
4. **Build in `dev`,** always first, because `dev` owns the raw files of the project ([0015](decisions/0015-landing-owner.md)): files in `landing.finance.files`, then bronze, silver, gold and the KPIs. What is not a KPI, and a business user or an agent needs, is a view in the semantic layer.
5. **Protect the personal data,** if there is any: the access list and the functions in `dev_access.finance`, and the filter and the masks on the gold tables.
6. **Check it.** [`permissions.py`](../tests/access/permissions.py) reads the permissions of every project against the same rule, without a change. The KPIs are compared with manual SQL.
7. **Deploy to `prod`** from `main`, and run the checks there.
8. **Test with a second login** before anyone else enters the group.

A dimension that several projects share, such as the calendar, will go to a schema `shared` when a second project needs it.

---

## ⚠️ What Databricks Free Edition taught

| What happens | What to do |
| --- | --- |
| A bundle cannot create a catalog | [`catalogs.sql`](../src/platform/catalogs.sql) creates them, by hand, once |
| The first deploy cannot create the agent, because its KPIs do not exist yet | Create the KPIs, and deploy again |
| Every user can create tables in `workspace.default` | Take that permission out before the first business user enters |
| A business user was refused on the filtered gold tables after the SQL warehouse had stopped. The cause is not known | One door: the KPIs and the agent answered in every test ([results](../tests/access/results.md#one-door-for-business-users-in-prod), December 2026) |
| A test with the login of the data team can hide that refusal | The second login asks first, with the warehouse stopped |
| A deploy over a renamed schema deletes the old one | Read `databricks bundle plan` first, and stop if it shows a deletion |
| Only one pipeline of each type can run at a time | Never run the ones of `dev` and `prod` together |

In a company, `dev` and `prod` would also have a workspace each, and the users and the groups would come from its directory ([what would change](../README.md#-what-would-change-in-a-large-company)).
