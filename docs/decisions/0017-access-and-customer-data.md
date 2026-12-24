# 0017 — Access by state and customer data

## Status

Decided by Juani, 2026-12-24. The wording was drafted by the project manager and is approved when Juani merges it. Applied in `dev`.

## Context

Two needs came up before the KPIs were published:

- A manager should see only their own market, and the Management Board needs the total. The rule in mind was by country, but Olist sells only in Brazil, so the customer state takes that place.
- Customer data must follow the [LGPD](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), the Brazilian data protection law.

The files have no column for a name, a tax number or a street, and the dataset description says they were anonymized. Even so, the same customer code follows a person across orders, and 3,095 of the 14,994 postal code prefixes belong to a single customer. Article 12 of the law treats data as anonymous only when the process cannot be reversed with reasonable effort, so the project handles these fields as personal data. This is a design choice, not legal advice.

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
- The access list lives only in Databricks, because it holds e-mails.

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

- The filter and the masks sit on the gold tables, so they apply to every question, whatever the tool: SQL, metric view or Genie Agent.
- `customer_state` is repeated in `fct_orders` and `fct_order_items`, because the filter needs it there.
- `dim_person` holds one row per person who bought. It is the one place where gold applies KPI definitions: what a sale is (decision 0007) and the state of the latest sale (decision 0016). After the filter it would be too late to apply them.
- Gold tables read silver, never gold. A refresh saves only what the person who runs the pipeline may see, so a table built on a filtered one could lose rows.
- The access rules are created before the first pipeline update (`access_rules` job), and tested by changing the role of the person who runs the test (`access_checks` job). A test with a second login is still missing.
- The chat app must query with the identity of the person who asks. With a shared identity the filter would have no effect.
- Order numbers are not masked. Someone with an order number could look it up in the public files, which is one more reason to keep gold closed to business users.
- A very small group, such as one state in one month and one category, can still point to one person. The minimum group size is an open question of G1.
