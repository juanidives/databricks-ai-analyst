# Risk register

Ordered from most to least severe. The biggest risk is scope creep that keeps the project from closing. The answer is that each phase can be published on its own.

| # | Risk | Probability | Impact | Planned response |
| --- | --- | --- | --- | --- |
| R6 | Scope grows and the project never closes | High | High | Each phase can be published on its own; new ideas go to "Later" |
| R8 | The solution becomes harder to explain than the problem it solves | Medium | High | Nothing goes in without a reason the owner can explain to the business |
| R5 | The agent is tuned to its own test questions and the score inflates | Medium | High | 20 of the 50 questions held back for the final test, with the two phrasings of a question always in the same set (decision 0023). They have been seen, so the test of stage 3 needs 20 new ones (decision 0026) |
| R2 | The Free Edition account is deleted for inactivity | Low | High | Everything can be rebuilt from GitHub through the bundle; use the account every week |
| R4 | Ambiguous questions pull accuracy down | High | Medium | Instructions, SQL examples and synonyms in the metric views |
| R9 | The free use of Genie Agents ends at the end of January 2027, and then each user has a monthly allowance. A service principal has no free use ([documentation](https://docs.databricks.com/aws/en/genie/monitor-cost), December 2026) | High | Medium | The rounds of stage 2 ran in December 2026. The new final test of stage 3 should run before that date too, with the login of a person (decision 0026). The chat app asks with the identity of the person, not with a shared one (decision 0017). Before stage 3, check what applies on Free Edition |
| R1 | Agent Bricks CLI does not deploy on Free Edition | Medium | Medium | Version 1 with no memory or sessions. The local run works (December 2026). The deploy and the service principal access are the first test of stage 3; fallback is the official app template |
| R3 | The model the agent uses is not available on the free account | Low | Medium | 8 chat models are listed (December 2026), all with open weights. `databricks-gpt-oss-120b` answered in the test. Stage 3 records the choice |
| R7 | Olist is seen as a bootcamp project | Medium | Medium | The README opens with the business problem and the acceptance criterion |
