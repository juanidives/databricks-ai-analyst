# Risk register

Ordered from most to least severe. The biggest risk is scope creep that keeps the project from closing. The answer is that each phase can be published on its own.

| # | Risk | Probability | Impact | Planned response |
| --- | --- | --- | --- | --- |
| R6 | Scope grows and the project never closes | High | High | Each phase can be published on its own; new ideas go to "Later" |
| R8 | The solution becomes harder to explain than the problem it solves | Medium | High | Nothing goes in without a reason the owner can explain to the business |
| R5 | The agent is tuned to its own test questions and the score inflates | Medium | High | 20 of the 50 questions held back for the final test, with the two phrasings of a question always in the same set (decision 0023). They have been seen, and so have the 20 of the second final test (decision 0030), so another one needs 20 new questions (decision 0023) |
| R2 | The Free Edition account is deleted for inactivity | Low | High | Everything can be rebuilt from GitHub through the bundle; use the account every week |
| R10 | A reader takes a wrong sentence to a decision | High | Medium | The score and the errors are published. The data team recommends the table over the text and a check before a comparison, a ranking or a share supports a decision, and reviews the questions people ask (decision 0009) |
| R4 | Ambiguous questions pull accuracy down | High | Medium | Instructions, SQL examples and synonyms in the metric views |
| R9 | The free use of Genie Agents ends at the end of January 2027, and then each user has a monthly allowance. A service principal has no free use ([documentation](https://docs.databricks.com/aws/en/genie/monitor-cost), December 2026) | High | Medium | The rounds of stage 2 ran in December 2026. The five conversations of stage 3 and the demo video come before that date too. Each reader asks with their own login, never with a shared one (decision 0017) |
| R7 | Olist is seen as a bootcamp project | Medium | Medium | The README opens with the business problem and the acceptance criterion |

## Closed

| # | Risk | Why it closed |
| --- | --- | --- |
| R1 | Agent Bricks CLI does not deploy on Free Edition | It deploys, and the project does not use it (decision 0009, December 2026) |
| R3 | The model the agent uses is not available on the free account | The project chooses no model: Genie brings its own (decision 0009, December 2026) |
