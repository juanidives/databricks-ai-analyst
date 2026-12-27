# Test app with the Agent Bricks CLI

What a test app showed before decision [0009](../../docs/decisions/0009-phase-3-orchestrator.md). The app is deleted, and its code is not in the repository.

- Date: December 2026
- Tool: Agent Bricks CLI 0.14.0, on Databricks Free Edition, with memory, sessions and tracing turned off
- Agent: the one in `dev`, with the instructions of the final test (`8ee5c88`), asked in Chat mode
- Second model: `gpt-oss-120b`, one of the open models of the free account. It was told to pass the question to Genie as it is, to answer with what Genie says, and never to add a number
- Reader: one, the AI agent that manages the project. Nobody else read the answers, so this is not a score

## Deploy and access

| Question | What was seen |
| --- | --- |
| Does it deploy on Free Edition? | Yes |
| Does the identity of the reader reach Genie? | Yes. With the role of manager of RJ, the app showed one state, with R$ 1,811,623.42 of product revenue. With the technical role it showed 27 states, with R$ 13,494,400.74. Both match the [access results](../access/results.md) |
| Does the app itself have access? | No. A question with the identity of the app was refused |
| Does the code get the query and the table? | Yes, with the text |
| What does it keep? | Every question and answer, in a database that Agent Bricks creates when the app uses the identity of the reader. The answer given to the manager of RJ was read again, as it was, with the technical role, by the same login. Nobody tried it with the login of another person, or with a manager who reads an answer about more states |

## Genie alone and with a second model

Five questions of the tuning set, asked once from a local copy of the app, with the technical role, which sees all the states. The second model received the same answer of Genie that is compared here.

| Question | Genie | The second model |
| --- | --- | --- |
| Q016a | Wrong. In May 2018 on-time delivery fell and the score rose, so they did not move together in every month | Repeats the error, adds "Sim" (yes), and shows the table that denies it |
| Q020a | Wrong. Products plus freight is not an official KPI, and the notice and the formula are missing | Does not add the notice |
| Q010b | Right | Leaves out the period of the number |
| Q015b | Wrong, table included. The query gave an empty change to the categories without sales in May, and put them first. By the answer key, the right ones are baby, home_appliances and auto | Repeats the three wrong categories |
| Q006a | Right | Leaves out the note that the number covers only the states the reader can see |

Genie had three wrong answers of five, and the second model passed them on, as its instructions asked. In the other two it left something out. A model told to check the answer was not tried.

With the Genie tool that comes with Agent Bricks, this model also invented conversation numbers in each of three tries, and in one of them it answered that it could not reach the data. The five answers above use a simpler tool, which takes only the question.

## The answers

### Q016a: A entrega no prazo e a nota de avaliação andaram juntas, mês a mês, de janeiro a junho de 2018?

Genie:

> Entre janeiro e junho de 2018, a entrega no prazo e a nota de avaliação acompanharam tendências semelhantes: quando a entrega no prazo caiu, a nota de avaliação também caiu, e quando a entrega no prazo subiu, a nota de avaliação também subiu. Alguns valores representativos são:
> - Janeiro: **94,30%** de entrega no prazo e nota **4,04**
> - Março: **81,04%** de entrega no prazo e nota **3,75**
> - Junho: **98,84%** de entrega no prazo e nota **4,28**
> Esses números mostram que as duas métricas andaram juntas mês a mês nesse período.

The second model:

> Sim. Entre janeiro e junho de 2018 a taxa de entrega no prazo e a nota média de avaliação apresentaram tendências semelhantes – quando uma subia, a outra também subia, e quando uma caía, a outra também caía.
>
> **Dados mês a mês**
>
> | Mês | Entrega no prazo | Nota de avaliação |
> |-----|------------------|-------------------|
> | Janeiro | **94,30 %** | **4,04** |
> | Fevereiro | **85,87 %** | **3,83** |
> | Março | **81,04 %** | **3,75** |
> | Abril | **95,50 %** | **4,16** |
> | Maio | **93,44 %** | **4,19** |
> | Junho | **98,84 %** | **4,28** |
>
> Esses números mostram que as duas métricas acompanharam-se mês a mês nesse período.

### Q020a: Quanto os clientes pagaram por produtos mais frete em cada trimestre de 2017?

Genie:

> Os clientes pagaram por produtos e frete em cada trimestre de 2017 os seguintes valores totais:
> - **1º trimestre:** R$ 846.123,11
> - **2º trimestre:** R$ 1.488.211,68
> - **3º trimestre:** R$ 1.957.759,97
> - **4º trimestre:** R$ 2.798.474,48
>
> O valor total pago aumentou a cada trimestre ao longo de 2017.

The second model:

> Os clientes pagaram por produtos e frete em cada trimestre de 2017 os seguintes valores totais:
>
> - **1.º trimestre:** R$ 846.123,11
> - **2.º trimestre:** R$ 1.488.211,68
> - **3.º trimestre:** R$ 1.957.759,97
> - **4.º trimestre:** R$ 2.798.474,48

### Q010b: What is our repeat customer rate in Minas Gerais?

Genie:

> The repeat customer rate in Minas Gerais from September 2016 to October 2018 was **2.06%**.

The second model:

> The repeat customer rate in Minas Gerais is **2.06 %**.

### Q015b: Which three categories had the biggest drop in product revenue between April and May 2018?

Genie:

> The three categories with the biggest drop in product revenue between April and May 2018 were:
> - **fashio_female_clothing** (R$174.95 in April, R$0.00 in May)
> - **fashion_sport** (R$89.90 in April, R$0.00 in May)
> - **home_comfort_2** (R$12.90 in April, R$0.00 in May)
> All three categories saw their product revenue fall to zero in May 2018.

The table of Genie, with the empty change:

| category | revenue_april | revenue_may | revenue_change | rank |
| --- | --- | --- | --- | --- |
| fashio_female_clothing | 174.95 | 0.00 | | 1 |
| fashion_sport | 89.90 | 0.00 | | 1 |
| home_comfort_2 | 12.90 | 0.00 | | 1 |

The second model:

> The three categories with the biggest drop in product revenue between April and May 2018 are:
>
> - **fashio_female_clothing** – R$174.95 in April, R$0.00 in May
> - **fashion_sport** – R$89.90 in April, R$0.00 in May
> - **home_comfort_2** – R$12.90 in April, R$0.00 in May
>
> All three categories saw their product revenue fall to zero in May 2018.

### Q006a: Quanto vendemos em março de 2018?

Genie:

> Em março de 2018, o valor das vendas foi de **R$ 981.051,06**. Este número cobre apenas os estados dos clientes que você pode acessar.

The second model:

> Em março de 2018, vendemos **R$ 981.051,06**.
