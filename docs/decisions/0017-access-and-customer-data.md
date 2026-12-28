# 0017 — Access by state and customer data

## Status

Decided by Juani, December 2026. The wording was drafted by the project manager and is approved when Juani merges it. Applied in `dev` and in `prod`.

Decision 0028 adds, in December 2026: `dev` and `prod` have separate catalogs, one per layer, and business users can enter `prod_gold` and `prod_semantic` only.

Decision 0031 changes, in December 2026: business users enter `prod_semantic` only, and gold belongs to the data team.

## Context

Three needs came up before the KPIs were published:

- A manager should see only their own market, and the Management Board needs the total. The rule in mind was by country, but Olist sells only in Brazil, so the customer state takes that place.
- The business areas should be able to explore the data on their own, not only through the KPIs and the agent.
- Customer data must follow the [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), the Brazilian data protection law.

The files have no column for a name, a tax number or a street, and the dataset description says they were anonymized. Even so, the same customer code follows a person across orders, and 3,095 of the 14,994 postal code prefixes belong to a single customer ([data profile](../../src/olist_etl/explorations/profile.md), December 2026). Article 12 of the law treats data as anonymous only when the process cannot be reversed with reasonable effort, so the project handles these fields as personal data. This is a design choice, not legal advice.

## Decision

### Who sees what

| Role | `prod_semantic` | Customer codes | Every other catalog of `prod`, and landing | Anything in `dev` |
| --- | --- | --- | --- | --- |
| Manager | Their states, listed by name | None | No access | No access |
| Board | Every state | None | No access | No access |
| Technical (data team) | Every state | Original | Full access | Full access |
| Not in the list | No customer data | None | No access | No access |

- Business users only ever read `prod`. `dev` belongs to the data team in every layer, gold and metric views included: its numbers can change or break at any moment.
- Access follows the state of the **customer**, not of the seller: 64% of the orders with items have a seller from another state.
- In `prod`, business users can query the metric views and the other views of `prod_semantic`, read only (decision 0031). The state filter applies there too, because the metric views read the gold tables.
- The metric views give the official KPIs, by every dimension where they are valid. Gold is for the data team, and it also holds canceled orders.
- Landing, bronze, silver and gold stay with the data team. The first three hold the original customer codes, and landing and bronze also hold postal code, city and review text.
- Every business user gets the same permission. The access list decides which states each person sees.
- The first permission is given only after a second login proves, in `prod`, that the filter follows the reader.
- The access list lives only in Databricks, because it holds e-mails. The widest role of a person wins, so the old rows are deleted before a new role is added.
- Nobody gets permission on the access schema or its functions. Databricks applies the filter and the mask without it, and with it anyone who knows an original code could find that person in gold. A test of December 2026 showed that this does not always hold for a business user on gold: after the SQL warehouse stops, their queries can be refused ([results](../../tests/access/results.md#the-second-login-on-the-version-with-the-states)). Decision 0031 takes gold from business users for this reason, among others.

### Customer data

| Data | Where it stays | Reason |
| --- | --- | --- |
| Customer codes | Every layer, masked in gold outside the technical role | People still need to be counted |
| Postal code and city | Bronze only | No KPI uses them, and they can point to one person |
| Review text | Bronze only (decision 0011) | People can write anything in it |
| State | Every layer | The KPIs and the access rule need it |

- The mask gives another code, always the same for the same person. Asterisks would turn every customer into one.
- The mask uses a secret key kept in Databricks. Without it, anyone who knows an original code could work out the masked one.

### Repeat customers

The purchases of a person are counted in the whole country before the filter. The manager of a state and the Board then see the same number for that state. The rule of decision 0016 does not change.

## Consequences

- The filter and the masks sit on the gold tables, so they are meant to apply to every question, whatever the tool: SQL, metric view or Genie Agent. SQL, the metric views and the Genie Agent are tested ([access results](../../tests/access/results.md), December 2026), by changing the role of the person who runs the test. The permissions of the business users exist only in production, and they go to a group: the `prod` target of the bundle gives all of them except the entry to the catalog `prod_semantic`, which `src/platform/catalogs.sql` gives (decisions 0028 and 0031). The group stays empty, apart from the second login, until the test with that login passes. It [passed](../../tests/access/results.md#a-second-login-in-prod) in December 2026, when `prod` shared one catalog with `dev`, and [again](../../tests/access/results.md#the-second-login-after-the-move) after `prod` moved to its own catalogs (decision 0028). Both tests had the group `business_users`, which also read gold. A [third test](../../tests/access/results.md#one-door-for-business-users-in-prod) passed with the permissions of decision 0031.
- A number added up in gold can differ from the official KPI: with canceled and unavailable orders, product revenue is 13.59 million instead of 13.49 million ([decision 0007](0007-revenue-and-order-rules.md), December 2026). The descriptions of the gold tables say so.
- `customer_state` is repeated in `fct_orders` and `fct_order_items`, because the filter needs it there.
- `dim_person` holds one row per person who bought. It is the one place where gold applies KPI definitions: what a sale is (decision 0007) and the state of the latest sale (decision 0016). After the filter it would be too late to apply them.
- Gold tables read silver, never gold. A refresh saves only what the person who runs the pipeline may see, so a table built on a filtered one could lose rows.
- The `access_rules` job runs before the first pipeline update, because the gold tables need its functions.
- The access list, the mask key and the group of the business users are the exception to "nothing lives only in the workspace". The repository creates the first two empty and cannot restore them, and the bundle refuses to destroy the schema that holds them. Without the list nobody sees customer data; with a new key every masked code changes.
- Public files name the tables of the access list and of the mask key, because the code that creates them is public. This is an exception to "public files never name where secrets are kept" (decision 0001). Their content is never published.
- The group `business_olist` (decision 0031) and its members are set by hand in Databricks, because a bundle cannot create a group and the members are e-mails.
- Nobody but the administrators can create tables, materialized views or volumes in the schema `default` of the catalog `workspace`. Databricks gives that permission to every user, and with it a reader could save a copy of their data and share it. It is taken out by hand, because the bundle does not manage that schema.
- The Genie Agent keeps no sample values of the metric views. Databricks reads those values with the permissions of the author and shares them with every reader ([documentation](https://docs.databricks.com/aws/en/genie-agents/tune-quality)), which would go around the filter. The agent learns the category names from the view `categories` of the semantic layer, which has no customer data.
- The chat app must query with the identity of the person who asks. With a shared identity the filter would have no effect. Since decision 0009 there is no app: each person asks in Genie, with their own login.
- A very small group, such as one state in one month and one category, can still point to one person. No minimum group size is set: a minimum in the agent would not protect anyone, because the metric view `sales` goes down to one order (decision 0018).
