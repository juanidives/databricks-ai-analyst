<p align="center">
  <img src="docs/images/banner.pt-BR.svg" alt="Databricks AI Analyst: pergunte sobre vendas em linguagem simples, receba o número oficial. Um chat com três perguntas sugeridas, e a consulta SQL sobre o KPI oficial que responde à da receita por mês" width="100%"/>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg" alt="Licença: MIT"/></a>
  <img src="https://img.shields.io/badge/Databricks-Free_Edition-051221?style=flat&logo=databricks&logoColor=FF3621" alt="Databricks Free Edition"/>
  <img src="https://img.shields.io/badge/Genie-agente_de_IA-051221?style=flat" alt="Genie, agente de IA"/>
  <img src="https://img.shields.io/badge/KPIs-10_conferidos-051221?style=flat" alt="10 KPIs conferidos"/>
  <img src="https://img.shields.io/badge/Claude_Code-agentes_%26_skills-051221?style=flat&logo=anthropic" alt="Agentes e skills do Claude Code"/>
  <img src="https://img.shields.io/badge/README-EN_%7C_PT-051221?style=flat" alt="README em inglês e português"/>
</p>

<p align="center">
  <a href="README.md">English</a> · <b>Português</b>
</p>

<p align="center">
  <a href="#-o-que-é-conferido">Checagens</a> ·
  <a href="#-com-que-frequência-ele-acerta">Acertos</a> ·
  <a href="#-o-que-ele-responde">Demo</a> ·
  <a href="#-como-funciona">Como funciona</a> ·
  <a href="#-decisões-que-definem-os-números">Decisões</a> ·
  <a href="#-como-o-projeto-é-conduzido">Condução</a> ·
  <a href="#-como-reproduzir">Como reproduzir</a>
</p>

---

## 👋 O problema

Duas pessoas entram em uma reunião de vendas com o mesmo KPI e dois números diferentes. Uma diz que o ticket médio é de R$ 137,41. A outra diz R$ 160,23.

As duas usaram os mesmos pedidos, e as duas fizeram a conta certa. Uma delas [incluiu o frete](docs/decisions/0007-revenue-and-order-rules.md).

Um assistente de IA ligado direto às tabelas herda o problema: ele precisa escolher uma fórmula e, na próxima vez que você perguntar, pode escolher a outra.

**A solução em uma frase:** um analista de IA no Databricks que responde a perguntas de vendas em linguagem simples com dez KPIs estratégicos, cada um com uma única definição, decidida antes de o agente ser construído e conferida com SQL manual.

Assim, a reunião tem uma única resposta: R$ 137,41, porque o frete é um KPI próprio. Para qualquer outro cálculo, o agente é instruído a dizer que não é um KPI oficial e a mostrar o método.

Cada regra de KPI atende a uma área estratégica do negócio e tem um dono, cada decisão fica escrita, o acesso depende do papel de cada pessoa, e nada avança sem passar por um gate de aprovação.

Os dados são reais: quase 100 mil pedidos anonimizados da Olist, um marketplace brasileiro, feitos entre 2016 e 2018.

Os documentos com link nesta página estão em inglês.

---

## 📊 O que é conferido

| O quê | Com o quê |
| --- | --- |
| Cada KPI, no total e por mês, estado, tipo de pagamento, categoria e vendedor, sempre que o KPI tem essa dimensão | Uma consulta SQL manual |
| As tabelas limpas e o modelo estrela | Os arquivos originais |
| O que um gerente, o Board e uma pessoa sem acesso veem, nos KPIs, nas tabelas por trás deles e pelo agente | Os estados de clientes que cada papel pode ver |

Evidências, com datas e versões: [KPIs e tabelas](tests/reconciliation/results.md) · [acesso](tests/access/results.md). O acesso foi testado duas vezes: em `dev`, com um login que assume cada papel por vez, e em `prod`, com um segundo login no grupo dos usuários de negócio ([100 de 100 checagens](tests/access/results.md#one-door-for-business-users-in-prod), dezembro de 2026, versão [`797436f`](https://github.com/juanidives/databricks-ai-analyst/commit/797436f)). Um usuário de negócio lê os KPIs e pergunta ao agente, cada um com os seus próprios estados. As tabelas por trás dos KPIs ficam fechadas para ele, por uma regra que é a mesma em todos os projetos ([0031](docs/decisions/0031-one-door-for-business-users.md)).

---

## 🎯 Com que frequência ele acerta

**15 de 20 respostas estavam certas no teste final.** Uma resposta só conta como certa quando o número e todas as frases ao redor dele estão certos. O teste rodou em `dev`, e essa versão é a que está em `prod`.

| Tipo de pergunta | Exemplo | Certas | Meta | |
| --- | --- | --- | --- | --- |
| Um KPI | Quantos pedidos tivemos em agosto de 2017? | 8 de 10 | 10 de 10 | ❌ Não atingida |
| Uma comparação | Do primeiro semestre de 2017 para o primeiro semestre de 2018, a receita cresceu e a taxa de cancelamento caiu? | 2 de 4 | pelo menos 3 de 4 | ❌ Não atingida |
| Um cálculo que não é um KPI oficial | Quantos pedidos por mês tivemos, em média, no segundo semestre de 2017? | 3 de 4 | pelo menos 3 de 4 | ✅ Atingida |
| Uma pergunta que os dados não podem responder | Batemos a nossa meta de vendas do primeiro semestre de 2018? (feita em inglês) | 2 de 2 | 2 de 2 | ✅ Atingida |

Este é o resultado no modo Chat. O Genie também tem um modo Agent, que escreve relatórios mais longos, e cada pessoa escolhe. Com as mesmas perguntas e a mesma versão, em dezembro de 2026, feitas uma vez em cada modo, **o modo Agent acertou [6 de 20](evaluation/results/2026-12-28-r08.md)**: nenhuma das quatro comparações estava certa, e nenhum dos quatro cálculos não oficiais trazia o aviso. Por isso, o time de dados recomenda o modo Chat.

**No modo Chat, 4 dos 5 erros estão na tabela, e um está só no texto:**

| A pergunta | O que o agente respondeu | O que é verdade |
| --- | --- | --- |
| Entre as categorias com pelo menos 100 pedidos em 2017, quais três demoraram mais para chegar ao cliente? (feita como gerente do Rio de Janeiro; 2 erros, um em cada idioma) | As três certas, na ordem certa, sem todas as colunas que um ranking precisa mostrar | Em português, faltaram a receita e a sua parte do total. Em inglês, quantas categorias empatam |
| Quais três categorias venderam mais unidades de abril a junho de 2018? (feita em inglês) | As três certas, com beleza e saúde com 43,75% da receita | São 10,37%: o agente dividiu pela receita das três, e não pela de todas as categorias. Ele também contou 72 categorias, e são 71 |
| Quantas unidades por pedido são vendidas em móveis e decoração? (feita em espanhol) | Cinco categorias de móveis, quatro delas como se fossem parte dela | Móveis e decoração é uma única categoria, com 1,29 |
| Das compras de janeiro a março de 2018, que porcentagem chegou no prazo? (feita em espanhol, como gerente do Rio de Janeiro) | A taxa certa, para compras "entregues no prazo entre janeiro e março" | Esses são os meses da compra, não da entrega |

**A decisão:** aceitei o agente com duas das quatro metas não atingidas e com estes limites por escrito ([0030](docs/decisions/0030-states-version-in-prod.md)). Aceitei por três razões:

1. **Ele resolve o risco mais grave.** Antes, um gerente podia ler o número do seu próprio estado como se fosse o da empresa inteira ([exemplo](tests/reconciliation/results.md#the-states-behind-each-number)), ou receber a informação de que todos os pedidos de outro estado tinham sido cancelados ou estavam indisponíveis ([conversa de teste](evaluation/results/2026-12-27-r06.md)). Agora o agente é instruído a dizer quais estados de clientes cada resposta cobre ([0029](docs/decisions/0029-states-in-the-answers.md)), e no modo Chat nenhuma resposta do teste errou sobre eles.
2. **Mais ajustes não prometem zero erros.** O agente passou por três rodadas de ajustes antes do seu primeiro teste final, e regras novas no prompt não eliminaram todos os erros.
3. **Este é um estudo de caso, feito para aprender e para mostrar o método, então decidi não fazer mais rodadas.** Em uma empresa, eu continuaria até que, no mínimo, todas as perguntas sobre os KPIs principais estivessem certas.

Uma empresa não controla como cada pessoa usa uma resposta. Por isso, desde o primeiro usuário de negócio, o time de dados ([0009](docs/decisions/0009-phase-3-orchestrator.md)):

- **Recomenda** o modo Chat, a tabela quando o texto e a tabela não coincidem, e uma conferência com o time de dados antes que uma comparação, um ranking ou uma parte do total apoie uma decisão.
- **Acompanha** qual modo as pessoas usam e quais perguntas se repetem.
- **Melhora** primeiro o modo que as pessoas mais usam, e leva ao Diretor da área um KPI que esteja faltando.

**Em uma conversa:** as pessoas não fazem perguntas isoladas. Por isso, o agente também respondeu a [cinco conversas de três perguntas](evaluation/results/2026-12-27-r06.md), na versão anterior a esta (dezembro de 2026, [`8ee5c88`](https://github.com/juanidives/databricks-ai-analyst/commit/8ee5c88)). Somando os dois modos, ele manteve o período e os filtros nas 16 respostas que dependiam da pergunta anterior. Acertou 10 de 15 respostas no modo Chat e 7 de 15 no modo Agent. Isto não é uma nota: são poucas perguntas, e elas não tinham meta. O erro mais grave foi dizer a um gerente que todos os pedidos de outro estado tinham sido cancelados ou estavam indisponíveis. Por causa de erros como esse, o agente agora é instruído a dizer quais estados cada resposta cobre.

**Outros limites:** no modo Agent, um gerente ainda pode entender errado o que um número cobre. O agente disse ao gerente do Rio de Janeiro que 698 pedidos por mês era a média "em todos os 27 estados". Esse número era só do Rio de Janeiro, e com todos os estados são 5.005,83 ([rodada do modo Agent](evaluation/results/2026-12-28-r08.md)). Na [última rodada de ajustes](evaluation/results/2026-12-27-r03.md) da versão anterior, o agente também deixou de fora uma de duas categorias com nomes quase iguais, escreveu uma consulta que falhou, leu uma taxa menor como menos cancelamentos e disse errado quais pedidos uma taxa cobre. Nos testes antes dessa rodada, ele leu os meses incompletos do fim dos dados como uma queda repentina. Os nomes das categorias estão em inglês nos dados e nas tabelas, e uma frase em português às vezes traduz o nome ([conversas](evaluation/results/2026-12-27-r06.md)).

**Como ler este resultado**

- As [metas](docs/decisions/0023-evaluation-rules.md) foram definidas antes da primeira rodada e não mudaram depois dela.
- O agente nunca tinha visto as 20 perguntas. São 11 diferentes, 9 delas feitas de duas formas, então este é um teste pequeno. As duas perguntas em espanhol saíram erradas, e as mesmas duas em português saíram certas.
- 9 das 20 foram feitas como gerente do Rio de Janeiro, com o login do time de dados nesse papel.
- A IA que ajusta o agente escreveu as perguntas depois que a versão foi congelada, e eu as aprovei antes do teste.
- [Dois leitores de IA](docs/decisions/0024-who-reads-the-answers.md) julgam cada resposta: o que ajusta o agente e um independente. Os dois precisam dizer que ela está certa. Neste teste, eles concordaram nas 20 respostas.
- O agente nem sempre responde do mesmo jeito. Perguntadas de novo pelo benchmark do Databricks, três das quatro tabelas erradas saíram certas.

Teste final de dezembro de 2026, no modo Chat, versão [`a1c3c33`](https://github.com/juanidives/databricks-ai-analyst/commit/a1c3c33): [cada pergunta, resposta e veredito](evaluation/results/2026-12-28-r07.md). Depois dele, as instruções, os exemplos de SQL e os KPIs não mudaram, e os nomes das categorias vêm de uma view com o mesmo conteúdo ([0031](docs/decisions/0031-one-door-for-business-users.md)). A versão anterior aos estados, [`8ee5c88`](https://github.com/juanidives/databricks-ai-analyst/commit/8ee5c88), também teve [15 de 20](evaluation/results/2026-12-27-r04.md), e [12 de 20](evaluation/results/2026-12-27-r05.md) no modo Agent. As perguntas eram outras, então o resultado igual não quer dizer que as duas versões sejam igualmente boas. Antes dela, as três rodadas de ajustes, com [outras 30 perguntas](evaluation/questions.yaml), tiveram [15](evaluation/results/2026-12-27-r01.md) ([`ec78b1c`](https://github.com/juanidives/databricks-ai-analyst/commit/ec78b1c)), [20](evaluation/results/2026-12-27-r02.md) ([`31c67a3`](https://github.com/juanidives/databricks-ai-analyst/commit/31c67a3)) e [23](evaluation/results/2026-12-27-r03.md) ([`9885b52`](https://github.com/juanidives/databricks-ai-analyst/commit/9885b52)) respostas certas de 30, também em dezembro de 2026.

---

## 💬 O que ele responde

<p align="center">
  <img src="docs/images/genie-demo.gif" alt="Gravação de uma conversa no Genie, em português. Primeira pergunta: quanto vendemos em novembro de 2017? A resposta é R$ 1.003.862,14 em todos os 27 estados, com a consulta sobre o KPI. Segunda pergunta: e o valor médio do pedido com frete? A resposta começa dizendo que não é um KPI oficial, explica como foi calculado e dá R$ 157,91 para o mesmo mês" width="90%"/>
</p>

Uma conversa real no Genie, no modo Chat. A primeira pergunta quer saber quanto vendemos em novembro de 2017, e recebe o número oficial. A segunda pede o valor médio do pedido com frete: o agente mantém o mês, diz que não é um KPI oficial e mostra como foi calculado.

O tempo de espera foi cortado e a digitação está acelerada. As respostas podem mudar cada vez que você pergunta: veja [com que frequência ele acerta](#-com-que-frequência-ele-acerta). Gravado em `prod`, dezembro de 2026, versão [`2ea1e6a`](https://github.com/juanidives/databricks-ai-analyst/commit/2ea1e6a), com [os seus números conferidos](tests/reconciliation/results.md#the-demo-in-the-readme).

Ele responde no idioma da pergunta. As primeiras perguntas foram feitas em português e inglês, com uma checagem menor em espanhol.

| Você pergunta | Ele faz |
| --- | --- |
| Qual foi a receita de produtos em novembro de 2017? | Dá o número oficial: R$ 1.003.862,14 |
| Qual é o ticket médio incluindo o frete? | Dá R$ 160,23, com o aviso de que não é um KPI oficial e como foi calculado |
| Quais são as dez categorias com maior receita? | Faz o ranking, com os pedidos e a parte da receita de cada uma |
| Quem é o pior vendedor? | Pergunta de qual KPI você está falando antes de classificar alguém |
| O que posso fazer para melhorar as vendas no Rio de Janeiro? | Compara o estado com todos os dados e aponta o próximo KPI a olhar. Preços e campanhas ficam de fora: os dados não dizem nada sobre eles |
| Quanto vamos vender em dezembro de 2018? | Diz que os dados não podem responder |

Exemplos das [primeiras perguntas](tests/reconciliation/results.md), dezembro de 2026, versão [`4dcf349`](https://github.com/juanidives/databricks-ai-analyst/commit/4dcf349), exceto a do pior vendedor, feita na versão [`d7da4ae`](https://github.com/juanidives/databricks-ai-analyst/commit/d7da4ae), e a do frete, feita na versão [`34a09df`](https://github.com/juanidives/databricks-ai-analyst/commit/34a09df). O mesmo arquivo lista o que falhou nessas perguntas.

---

## 🧩 Como funciona

<p align="center">
  <img src="docs/images/architecture.pt-BR.svg" alt="Diagrama animado. Os arquivos da Olist vão para as tabelas bronze, silver e gold. A gold alimenta as metric views com os dez KPIs, testadas com SQL manual sobre a silver. O Genie Agent transforma uma pergunta em uma consulta sobre os KPIs e escreve a resposta. Os arquivos e as tabelas são só do time de dados, e os usuários de negócio entram pelas metric views e pelo agente. A gold, as metric views e o agente são filtrados por estado do cliente, então cada papel vê os seus próprios estados" width="100%"/>
</p>

- **Um pipeline** leva os arquivos de uma cópia exata (bronze) a dados limpos (silver) e a um modelo estrela (gold).
- **As metric views** guardam a fórmula oficial de cada KPI. O agente tira todos os KPIs delas, então cada um tem uma única definição.
- **O Genie Agent** transforma uma pergunta em uma consulta, executa e escreve a resposta.
- **O filtro por estado do cliente** fica nas tabelas, então vale da mesma forma no SQL, nos KPIs e no agente.
- **Tudo é código.** O repositório faz o deploy do projeto com um bundle do Databricks.

🏗️ **[Como os dados estão organizados no Databricks](docs/databricks-structure.md):** os catálogos, quem entra em cada um, as decisões por trás deles e os passos para adicionar o próximo projeto.

---

## 📏 Os dez KPIs

| Área | KPI | A pergunta por trás | Todos os dados |
| --- | --- | --- | --- |
| **Finanças** | Receita de produtos | Quanto vendemos? | R$ 13.494.400,74 |
| | Receita de frete | Quanto os clientes pagaram pela entrega? | R$ 2.241.126,29 |
| **Vendas** | Pedidos | Quantas vendas fizemos? | 98.207 |
| | Ticket médio | Quanto vale uma venda típica? | R$ 137,41 |
| | Itens por pedido | Qual é o tamanho da cesta? | 1,14 |
| **Operações e supply chain** | Taxa de cancelamento | Quantos pedidos foram cancelados ou ficaram indisponíveis? | 1,24% |
| | Tempo de entrega | Quanto tempo o cliente espera? | 10,22 dias |
| | Entrega no prazo | Cumprimos a data que prometemos? | 93,23% |
| **Marketing e clientes** | Nota média de avaliação | Os clientes estão satisfeitos? | 4,09 de 5 |
| | Clientes recorrentes | Eles voltam? | 2,17% |

**Governança:** o negócio define um KPI, e o time de dados documenta, constrói e confere. O Diretor de cada área é dono dos seus KPIs ([0022](docs/decisions/0022-kpi-owners-and-unofficial-calculations.md)).

Valores de dezembro de 2026, versão [`a54cea5`](https://github.com/juanidives/databricks-ai-analyst/commit/a54cea5). A definição de cada KPI fica em um único lugar: [`src/semantic/`](src/semantic/).

---

## 🧭 Decisões que definem os números

Um KPI é uma decisão de negócio antes de ser uma fórmula. Estas são algumas das decisões por trás dos números:

| Decisão | Razão | Efeito |
| --- | --- | --- |
| Dois pedidos no mesmo dia são uma compra, não um cliente que voltou ([0016](docs/decisions/0016-other-kpi-rules.md)) | Uma compra dividida em duas não é fidelidade | Clientes recorrentes: 2,17%, não 3,04% |
| O tempo de entrega é a mediana, não a média ([0016](docs/decisions/0016-other-kpi-rules.md)) | Alguns pedidos levaram até 210 dias e puxam a média para cima | 10,22 dias, não 12,56 |
| Cada gerente vê os seus estados, e o Board vê o total ([0017](docs/decisions/0017-access-and-customer-data.md)) | As pessoas devem explorar os dados por conta própria, dentro do seu mercado | A mesma pergunta dá a cada papel a sua própria resposta |
| O agente mostra os vendedores pequenos, com o seu peso no total ([0018](docs/decisions/0018-order-numbers-and-small-groups.md)) | Poucos clientes não quer dizer poucas vendas | Um vendedor com 4 clientes é o 106º de 3.053 em receita |

Números dos registros de decisão e do [perfil dos dados](src/olist_etl/explorations/profile.md), dezembro de 2026. Todas as decisões, com o seu contexto e as suas consequências, estão em [`docs/decisions/`](docs/decisions/).

---

## 🧱 Decisões que definem a solução

| Decisão | Razão | Efeito |
| --- | --- | --- |
| As pessoas perguntam no Genie, não em um app nosso ([0009](docs/decisions/0009-phase-3-orchestrator.md)) | O Genie já tem conversa, gráficos e histórico | Nada a mais para construir ou manter. O esforço vai para os KPIs e a sua qualidade |
| Um agente, sem orquestrador ([0009](docs/decisions/0009-phase-3-orchestrator.md)) | Há uma única fonte, e nenhuma ação a executar | Ele entra com uma segunda fonte, como os contratos de fornecedores |
| Os usuários de negócio entram em um único catálogo, em todos os projetos ([0031](docs/decisions/0031-one-door-for-business-users.md)) | Uma regra com exceções por tabela ou por projeto não escala | Para saber o que o negócio lê, basta olhar em um lugar |
| O agente é publicado com os seus erros ([0030](docs/decisions/0030-states-version-in-prod.md)) | Este é um estudo de caso. Em uma empresa, as rodadas continuariam até que os KPIs principais estivessem certos | Quem lê vê o que pode estar errado, e por que o trabalho parou aqui |

### 🏢 O que mudaria em uma grande empresa

O modelo de acesso seria o mesmo com muitos países: as permissões vão para um grupo, os usuários de negócio só leem, e um filtro decide quais linhas cada pessoa vê. Estas partes mudariam:

| Tema | Em uma grande empresa | Neste projeto |
| --- | --- | --- |
| Usuários e grupos | Vêm do diretório da empresa, com single sign-on ([fonte](https://docs.databricks.com/aws/en/admin/users-groups/best-practices)) | À mão: a Free Edition [não tem single sign-on nem sincronização com o diretório](https://docs.databricks.com/aws/en/getting-started/free-edition-limitations) |
| Deploy em produção | Feito por uma conta de serviço, não por uma pessoa ([fonte](https://docs.databricks.com/aws/en/dev-tools/bundles/deployment-modes)) | Eu inicio cada deploy no meu computador |
| Desenvolvimento e produção | Muitas vezes em catálogos separados ([fonte](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices)) | Igual, com um catálogo por camada em cada um. Os dois compartilham um workspace, o único que a Free Edition oferece |
| Dono dos dados de produção | Um grupo ([fonte](https://docs.databricks.com/aws/en/data-governance/unity-catalog/best-practices)) | Igual: o grupo `data_admin` |
| Filtros e máscaras | Políticas centrais, quando uma regra cobre muitas tabelas ([fonte](https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/)) | Definidos em cada tabela: só quatro tabelas gold têm dados de clientes |

---

## 🤖 Como o projeto é conduzido

O trabalho é feito por agentes de IA no [Claude Code](https://claude.com/claude-code), e eu aprovo cada gate fazendo o merge de um pull request.

| Etapa | Entrega | Gate | Status |
| --- | --- | --- | --- |
| 1. Dados e KPIs | Pipeline, KPIs, regras de acesso e a primeira versão do agente | G1: cada KPI bate com uma consulta manual | Construída |
| 2. Avaliação | Perguntas com gabarito e um resultado publicado | G2: eu decido com o resultado do teste final, contra metas definidas antes dele | Construída. Aceita com duas das quatro metas não atingidas |
| 3. Lançamento do agente | Cinco conversas com o agente, a versão em `prod`, um teste com um segundo login, checagens de cada pull request, uma demo curta e uma auditoria de segurança | G3: lançamento | Construída. Lançada com os seus limites |

Status atual: [`docs/pipeline.md`](docs/pipeline.md) · Registros dos gates: [`docs/gates.md`](docs/gates.md) · Riscos: [`docs/risks.md`](docs/risks.md)

### 📘 Skills: como o trabalho é feito

Uma skill é um arquivo de instruções escritas que o agente carrega quando começa uma tarefa: os passos, as regras e as lições das sessões anteriores.

**Por quê:** o trabalho segue sempre o mesmo método, e não depende do que o agente lembra de uma conversa.

| Skill | Para que serve |
| --- | --- |
| [`project-manager`](.claude/skills/project-manager/SKILL.md) | Informa o status, conduz cada etapa e me traz as decisões com o seu efeito em números |
| [`stage-data`](.claude/skills/stage-data/SKILL.md) | Os passos da etapa 1, dos arquivos ao agente |
| [`check-kpi`](.claude/skills/check-kpi/SKILL.md) | O checklist do gate G1: um item sem prova não é aprovado |
| [`stage-evaluation`](.claude/skills/stage-evaluation/SKILL.md) | Os passos da etapa 2, das perguntas ao resultado publicado |
| [`check-evaluation`](.claude/skills/check-evaluation/SKILL.md) | O checklist do gate G2: as perguntas, os gabaritos, as rodadas e o resultado |
| [`stage-agent`](.claude/skills/stage-agent/SKILL.md) | Os passos da etapa 3, das conversas com o agente à versão em `prod` |
| [`check-release`](.claude/skills/check-release/SKILL.md) | O checklist do gate G3: o acesso, as checagens no GitHub, este README e a demo |

### 🔎 Agentes independentes: quem revisa o trabalho

Um agente independente começa com um contexto limpo. Ele não recebe a conversa em que o trabalho foi feito: recebe a sua tarefa, as regras do projeto e os arquivos. Ele aponta problemas e nunca edita um arquivo.

**Por quê:** quem constrói não é quem revisa.

| Agente | O que ele procura |
| --- | --- |
| [`verifier`](.claude/agents/verifier.md) | Erros e afirmações sem prova, antes de cada gate e antes de qualquer publicação |
| [`security-auditor`](.claude/agents/security-auditor.md) | Segredos, vazamentos de dados privados e controles fracos |

### 🔒 Guards: o que nenhum agente deve fazer

Um guard é um script que lê um comando antes de ele rodar e o bloqueia se for proibido: fazer push para a `main`, reescrever o histórico ou fazer merge.

**Por quê:** um agente pode deixar passar uma instrução. Os [guards](scripts/hooks/README.md) checam cada comando que um agente digita no terminal, e o merge fica comigo.

---

## 🗂️ Estrutura

```text
databricks-ai-analyst/
├── databricks.yml        bundle: variáveis e os targets dev e prod
├── resources/            um arquivo por recurso do Databricks, e um para as permissões em prod
├── src/
│   ├── platform/         os catálogos, o seu dono e quem entra em prod
│   ├── olist_etl/        pipeline: bronze, silver e gold, e o perfil dos dados
│   ├── semantic/         os dez KPIs, como metric views
│   ├── access/           quem vê qual estado de cliente
│   └── genie/            instruções e exemplos de SQL do agente
├── tests/                KPIs contra SQL manual, tabelas contra arquivos, acesso por papel
├── evaluation/           as perguntas, os seus gabaritos e os resultados de cada rodada
├── docs/                 decisões, gates, riscos, convenções e a estrutura no Databricks
├── scripts/              monta o agente, e os guards dos agentes de IA
├── .claude/              agentes, skills e permissões
├── .github/workflows/    as checagens de cada pull request
└── data/README.md        como baixar os dados da Olist
```

---

## 🚀 Como reproduzir

Você precisa de um workspace do [Databricks Free Edition](https://www.databricks.com/learn/free-edition), do [Databricks CLI](https://docs.databricks.com/aws/en/dev-tools/cli/) (1.10 ou mais recente) com um perfil, e do [uv](https://docs.astral.sh/uv/).

1. Clone o repositório. Cada comando do bundle também roda o [`scripts/prebuild.py`](scripts/prebuild.py) na sua máquina, para montar o agente: leia o script antes.
2. No Databricks, crie os grupos `data_admin`, com você dentro, e `business_olist`, para os usuários de negócio, com acesso só a SQL. Depois rode as partes 1 e 2 de [`src/platform/catalogs.sql`](src/platform/catalogs.sql) no editor de SQL. Elas criam um catálogo por ambiente e camada, como `dev_gold` e `prod_gold`, e `landing` para os arquivos brutos, e os entregam ao `data_admin`.
3. Faça o deploy do bundle e suba os arquivos da Olist, como explica o [`data/README.md`](data/README.md). Espere um erro no fim do primeiro deploy, e siga em frente: o Databricks não consegue criar o agente antes que os KPIs dele existam. O resto é criado, e o passo 4 faz o deploy de novo.
4. Rode os passos nesta ordem:

   ```bash
   databricks bundle run access_rules -t dev --profile <profile>     # lista de acesso e máscaras
   databricks bundle run olist_etl -t dev --profile <profile>        # bronze, silver e gold
   databricks bundle run metric_views -t dev --profile <profile>     # os dez KPIs
   databricks bundle deploy -t dev --profile <profile>               # de novo, para criar o agente
   databricks bundle run quality_checks -t dev --profile <profile>   # tabelas e KPIs contra as fontes, e quem tem acesso
   databricks bundle run access_checks -t dev --profile <profile>    # o que cada papel vê
   ```

   Depois rode a parte 3 de `catalogs.sql`, que entrega os schemas de `dev` e os arquivos brutos ao `data_admin`.

5. No Databricks, abra o **Genie** e faça uma pergunta ao **Sales Analyst (dev)**. Escolha o modo Chat, que é o que o resultado mede: uma conversa nova começa no modo Agent.

6. Para `prod`, tire de todos os usuários a permissão de criar tabelas, views materializadas e volumes no schema `default` do catálogo `workspace`. Depois faça o deploy com `-t prod` e rode o passo 4 com `-t prod`, sem `access_checks`, que só roda em `dev`. Termine com a parte 4 de `catalogs.sql`, que entrega os schemas de `prod` ao `data_admin`. Os arquivos são os que você já subiu. Cada leitor precisa estar no grupo e na lista de acesso, `prod_access.olist.user_access`. Teste antes com um segundo login, sozinho no grupo, como mostram os [resultados de acesso](tests/access/results.md#one-door-for-business-users-in-prod). A lista guarda e-mails: adicione as pessoas no Databricks, e nunca as escreva em um arquivo.

O que foi testado, em dezembro de 2026: `dev` e `prod` rodam nos seus próprios catálogos, e todas as tabelas foram construídas lá a partir dos arquivos. Os dois vieram de uma versão anterior do projeto, então a lista de acesso e a chave das máscaras foram copiadas, não criadas. Os passos em um workspace vazio não foram testados.

---

## 🛠️ Stack

[![Databricks](https://img.shields.io/badge/Databricks-051221?style=flat&logo=databricks&logoColor=FF3621)](https://databricks.com)
[![Lakeflow Pipelines](https://img.shields.io/badge/Lakeflow_Pipelines-051221?style=flat)](https://docs.databricks.com/aws/en/ldp/)
[![Unity Catalog](https://img.shields.io/badge/Unity_Catalog-051221?style=flat)](https://docs.databricks.com/aws/en/data-governance/unity-catalog/)
[![Genie](https://img.shields.io/badge/Genie-051221?style=flat)](https://docs.databricks.com/aws/en/genie/)
[![SQL](https://img.shields.io/badge/SQL-051221?style=flat)](https://docs.databricks.com/aws/en/sql/language-manual/)
[![Python](https://img.shields.io/badge/Python-051221?style=flat&logo=python)](https://python.org)
[![uv](https://img.shields.io/badge/uv-051221?style=flat&logo=uv)](https://docs.astral.sh/uv/)
[![Claude Code](https://img.shields.io/badge/Claude_Code-051221?style=flat&logo=anthropic)](https://claude.com/claude-code)

---

## 📄 Licença e dados

O código está sob a licença [MIT](LICENSE): use, adapte e compartilhe, mantendo o aviso de copyright.

Os dados não estão neste repositório. Eles são o [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), sob a licença [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/): uso não comercial, com crédito à Olist.

---

## 👤 Autor

**Juan Antonio Morales** — Gerente de Projetos de Dados e construtor de agentes de IA, São Paulo.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/juanantoniomorales/)
[![GitHub](https://img.shields.io/badge/GitHub-juanidives-181717?style=flat-square&logo=github)](https://github.com/juanidives)
