# 0017 — Access by state and customer data

## Status

Decided by Juani, 2026-12-24. The wording was drafted by the project manager and is approved when Juani merges it. Applied in `dev`.

## Context

Two needs came up before the KPIs were published:

- A manager should see only their own market, and the Management Board needs the total. The rule in mind was by country, but Olist sells only in Brazil, so the customer state takes that place.
- Customer data must follow the [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), the Brazilian data protection law.

The files have no column for a name, a tax number or a street, and the dataset description says they were anonymized. Even so, the same customer code follows a person across orders, and 3,095 of the 14,994 postal code prefixes belong to a single customer ([data profile](../../src/olist_etl/explorations/profile.md), 2026-12-24). Article 12 of the law treats data as anonymous only when the process cannot be reversed with reasonable effort, so the project handles these fields as personal data. This is a design choice, not legal advice.

## Decision

### Who sees what

| Role | States | Customer codes |
| --- | --- | --- |
| Manager | One or more, listed by name | Masked |
| Board | Every state | Masked |
| Technical | Every state | Original |
| Not in the list | None | None |

- Access follows the state of the **customer**, not of the seller: 64% of the orders with items have a seller from another state.
- Business users read the metric views, with totals and rates. They get no permission on landing, bronze, silver or gold.
- The access list lives only in Databricks, because it holds e-mails. The widest role of a person wins, so the old rows are deleted before a new role is added.
- Nobody gets permission on the access schema or its functions. Databricks applies the filter and the mask without it, and with it anyone could mask the public codes and match them.

### Customer data

| Data | Where it stays | Reason |
| --- | --- | --- |
| Customer codes | Every layer, masked in gold outside the technical role | People still need to be counted |
| Postal code and city | Bronze only | No KPI uses them, and they can point to one person |
| Review text | Bronze only (decision 0011) | People can write anything in it |
| State | Every layer | The KPIs and the access rule need it |

- The mask gives another code, always the same for the same person. Asterisks would turn every customer into one.
- The mask uses a secret key kept in Databricks. The Olist files are public, so without the key anyone could rebuild the masked codes.

### Repeat customers

The purchases of a person are counted in the whole country before the filter. The manager of a state and the Board then see the same number for that state. The rule of decision 0016 does not change.

## Consequences

- The filter and the masks sit on the gold tables, so they are meant to apply to every question, whatever the tool: SQL, metric view or Genie Agent. So far only SQL is tested ([access results](../../tests/access/results.md), 2026-12-24), by changing the role of the person who runs the test. No one gets permission on a metric view before a second login proves that the filter follows the reader, not the owner.
- `customer_state` is repeated in `fct_orders` and `fct_order_items`, because the filter needs it there.
- `dim_person` holds one row per person who bought. It is the one place where gold applies KPI definitions: what a sale is (decision 0007) and the state of the latest sale (decision 0016). After the filter it would be too late to apply them.
- Gold tables read silver, never gold. A refresh saves only what the person who runs the pipeline may see, so a table built on a filtered one could lose rows.
- The `access_rules` job runs before the first pipeline update, because the gold tables need its functions.
- The access list and the mask key are the exception to "nothing lives only in the workspace": the repository creates them empty and cannot restore them. The bundle refuses to destroy their schema. Without the list nobody sees customer data; with a new key every masked code changes.
- Public files name the tables of the access list and of the mask key, because the code that creates them is public. This is an exception to "public files never name where secrets are kept" (decision 0001). Their content is never published.
- The chat app must query with the identity of the person who asks. With a shared identity the filter would have no effect.
- Order numbers and the exact purchase time are not masked. Someone who reads them could find the order in the public files, so the mask is a second barrier and the first one is gold closed to business users. The metric views never offer an order number, an exact time or a customer code.
- A very small group, such as one state in one month and one category, can still point to one person. The minimum group size is an open question of G1.
