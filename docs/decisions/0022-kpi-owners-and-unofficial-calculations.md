# 0022 — KPI owners and unofficial calculations

## Status

- Decided by Juani, December 2026: the ten KPIs are the strategic ones, each belongs to an area and to its Director, Juani is the technical data steward, a calculation that is not an official KPI carries a notice, and the questions that repeat most are reviewed.
- Drafted by the project manager, approved when Juani merges: the wording, the context, the consequences, what still counts as official, and who does the review, when and where.

## Context

The ten KPIs had one definition each, but no area, and the documents said that Juani owned them. In a company, the business owns a KPI, and the data team documents it, builds it and checks it.

People will also ask for numbers that are not among the ten. The agent can often calculate them from the KPIs, for example how much freight adds to product revenue. No rule told it to say that the number is not official, so two people could take two calculations to the same meeting.

## Decision

### Areas and owners

The ten KPIs are the strategic KPIs of the company. Each one belongs to an area, and the Director of the area owns its rule.

| Area | Question of the area | KPIs | Owner |
| --- | --- | --- | --- |
| Finance | How much money comes in? | Product revenue, freight revenue | Finance Director |
| Sales | Do we sell more, and better? | Orders, average order value, items per order | Sales Director |
| Operations and supply chain | Do we deliver what we promise? | Cancellation rate, delivery time, on-time delivery | Operations Director |
| Marketing and customers | Are customers satisfied, and do they come back? | Average review score, repeat customers | Marketing Director |

- Juani is the technical data steward: he documents each rule, builds it, checks it and proposes changes. He does not own the KPI.
- The Directors are roles. Nobody holds them in this project, so Juani took the decisions on the KPIs in their place, and still approves every change at a gate.

### Unofficial calculations

- When the reader asks for a metric that is not one of the ten and the agent can calculate it from them, the agent answers. The answer starts with a fixed notice, in the language of the question: "Not an official company KPI. How it was calculated:", and then the formula in business words.
- An official KPI stays official with any filter or period, and in a ranking, a comparison, a share of the total or a change over time. These answers carry no notice. A number that combines two KPIs and is not one of the ten, such as freight divided by product revenue, is not official.
- From stage 3 on, the data steward reviews the questions people ask, in the Monitor tab of the agent, and takes the unofficial ones that repeat most to the Director of the area. The Director decides whether one becomes a KPI. It then gets a rule and a manual SQL check like the others.

## Consequences

- Technology has no KPI here: none of the ten measures it. The accuracy score of the agent, in stage 2, is the closest one.
- These are KPIs by area, not OKRs. An OKR needs a target and a date, and the project has neither.
- The rules of decisions 0007 and 0016 do not change, and neither does any number.
- An instruction alone was not enough: in the first test the agent gave the right numbers without the notice. The query of an unofficial calculation now returns two more columns, `official_kpi` and `how_it_was_calculated`. An extra column counts as wrong in the benchmark (decision 0018), and the agent writes the formula in its own words, so stage 2 must decide how to compare these two.
- The notice is an instruction, not a lock: the agent can forget it, or show it when it is not needed. Stage 2 measures it, so the question set needs questions of this type. The current plan of 40 has none (decision 0012).
- The questions of the readers can hold personal data. They stay in Databricks and never go into the repository.
