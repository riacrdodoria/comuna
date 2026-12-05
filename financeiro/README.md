# Plano financeiro — Comuna | Cozinha Urbana

Versão 0.1, 05/12/2026. Arquivo: [`modelo-financeiro-comuna.xlsx`](modelo-financeiro-comuna.xlsx) (todas as contas são fórmulas; mude as células azuis em **Premissas**).

> **Importante:** esta versão usa premissas de mercado estimadas. Nenhum número histórico da operação anterior entrou ainda. Os resultados abaixo mudam assim que tivermos os dados do Ricardinho (lista no fim).

## O que o modelo cobre

| Aba | Conteúdo |
|---|---|
| Resumo | Investimento, aporte necessário, payback, resultado 2027–2028, ponto de equilíbrio e alertas |
| Premissas | Todas as entradas, com seletor de cenário (Pessimista, Base, Otimista) |
| Equipe | Quadro da fase 1 (18 pessoas) e custo com encargos |
| Investimento | Orçamento de R$ 100 mil + itens que ficaram fora dele + pré-operacional |
| DRE | 24 meses (jan/27 a dez/28) com ramp-up, sazonalidade e entrada das fases |
| Fluxo de Caixa | Caixa mês a mês, aporte máximo e payback |
| Equilibrio | Refeições/dia para empatar e sensibilidade volume × preço do quilo |
| Cenarios | Mês maduro em 3 cenários × 3 configurações (fase 1, + marmitas, + dark kitchen) |

## Fases modeladas

1. **Fase 1 (jan/27):** café + buffet por quilo no almoço, como a operação anterior. Soft opening em 18/01. Eventos e Casa a partir de fevereiro.
2. **Fase 2 (abr/27):** marmitas (do dia, congeladas, fit), com R$ 25 mil de equipamento e 2 pessoas a mais.
3. **Fase 3 (jul/27):** dark kitchen para delivery, com R$ 40 mil de equipamento e 3 pessoas a mais.

Os meses de início são premissas: troque por 99 para desligar uma fase.

## Resultado do cenário Base (premissas estimadas)

| Indicador | Valor |
|---|---|
| CAPEX de implantação (com 10% de contingência) | R$ 170,5 mil |
| Investimento total antes de abrir (com estoque, folha de treino e dezembro) | R$ 243 mil |
| Necessidade máxima de caixa da operação (investimento + capital de giro) | R$ 373 mil, no pior momento em fev/27 |
| **Aporte total da Aldeia por mútuo (com R$ 30 mil de caixa mínimo)** | **R$ 403 mil** (R$ 273 mil em dez/26, R$ 95 mil em jan/27, R$ 35 mil em fev/27) |
| Quitação do mútuo | abr/28, repagando 70% do caixa excedente por mês |
| Payback do caixa acumulado | mar/28 (cerca de 15 meses após abrir) |
| Receita bruta 2027 / 2028 | R$ 3,8 mi / R$ 4,9 mi |
| Margem EBITDA 2027 / 2028 | 7,9% / 11,4% |
| Ponto de equilíbrio da fase 1 | **181 refeições por dia útil** (giro de 0,82 dos 220 lugares) |
| Margem de segurança vs. 250 refeições/dia | 28% |

Por cenário, em mês maduro, a margem EBITDA vai de cerca de 0% (Pessimista) a 12–13% (Base) e 18–19% (Otimista).

## Estrutura societária modelada

Como o Ricardo descreveu em 05/12 (a estruturar juridicamente com o escritório do Dr. Alberto):

- **CNPJ operador em nome do Ricardinho**, com os funcionários e a operação.
- **A Aldeia aporta todo o dinheiro por mútuo conversível.** No modelo, o aporte entra quando o caixa do operador cairia abaixo de R$ 30 mil.
- **Repagamento conforme o caixa é gerado:** 70% do caixa acima do mínimo vai para o mútuo, todo mês, até quitar. Correção do mútuo é uma premissa (0% hoje).
- **Cessão onerosa do espaço:** a Aldeia, que é a locatária, cede o espaço e recebe por isso. Entra no lugar do aluguel (R$ 18 mil/mês, a definir).
- **Apoio administrativo pago como participação no resultado:** 10% do lucro mensal positivo (percentual a definir), antes da divisão entre sócios.
- **Pró-labore do Ricardinho só depois que o negócio gerar caixa:** a partir de jul/27 no modelo, R$ 7 mil/mês (valor e data a definir).
- **Depois de quitado o mútuo, lucros meio a meio** entre Aldeia e Ricardinho, mantendo R$ 80 mil de reserva de caixa.

No cenário Base, em 2027–2028, a Aldeia recebe cerca de R$ 1,08 mi (cessão R$ 432 mil, que em parte repassa ao proprietário; participação no resultado; R$ 403 mil de devolução do mútuo; e lucros) e o Ricardinho cerca de R$ 288 mil (pró-labore e lucros). Todas essas alavancas estão em **Premissas › Estrutura societária**.

Pontos para levar ao jurídico:

1. Se o mútuo converte em participação ou só é repago. O modelo supõe repagamento e sociedade 50/50 desde o início.
2. Como dar à Aldeia controle quase operacional e facilitar a troca de operador: cláusulas de acordo de sócios (veto, call option sobre a participação do operador, vínculo da cessão do espaço ao operador), contrato de cessão com rescisão atrelada ao acordo, e marca Comuna registrada em nome da Aldeia.
3. Tributação da participação no resultado paga a uma PJ e do contrato de cessão onerosa.
4. Teto do Simples (abaixo): considerar um segundo CNPJ para marmitas e dark kitchen.

## Leituras principais

- **R$ 100 mil não fecham a conta.** Só os itens que ficaram fora do orçamento (café na área externa, obra de layout, totens, licenças, marketing) somam R$ 55 mil. Com pré-operacional, capital de giro e caixa mínimo, o aporte da Aldeia fica perto de R$ 400 mil no cenário Base.
- **Os dois primeiros meses queimam caixa.** Janeiro tem só 10 dias de operação em mês de férias. A folha e o aluguel correm cheios. O caixa só vira positivo a partir de março/27.
- **O almoço é o motor.** Cada refeição deixa cerca de R$ 25 de margem de contribuição. Abaixo de ~180 refeições/dia, a operação dá prejuízo. Preço do quilo e peso médio do prato são as alavancas mais sensíveis (ver tabela na aba Equilibrio).
- **Teto do Simples Nacional.** Com marmitas e dark kitchen, a receita passa de R$ 4,8 mi em 12 meses ao longo de 2028. Isso pesa na estrutura societária: uma opção é operar a dark kitchen e as marmitas num CNPJ separado. Validar com o contador, junto com a alíquota efetiva (o modelo usa 10%, que pode estar otimista nessa faixa de receita).
- **Dark kitchen tem margem menor que o salão** por causa da comissão dos apps (~27%). Ela compensa pelo volume incremental com a mesma cozinha.

## O que precisamos do Ricardinho para calibrar

1. Faturamento mensal dos últimos 12 a 24 meses, separado em buffet, bebidas e café.
2. Refeições por dia (média, dia mais forte e mais fraco) e meses fracos do ano.
3. Preço do quilo atual, peso médio do prato e tíquete do café.
4. CMV mensal ou gasto mensal com fornecedores.
5. Folha: funções, quantidade e salários; quem fica no time novo.
6. Contas de energia, gás e água dos últimos 3 meses; aluguel, condomínio e IPTU.
7. Regime tributário e alíquota efetiva paga; taxas de cartão e vouchers.
8. Mensalidade dos sistemas atuais (Cloudify e outros).
9. Lista de equipamentos e móveis que ficam no ponto, e em que estado.

## Como regerar

A planilha é gerada por `scripts/build_model.py` (Python + openpyxl). Edite as premissas direto no Excel ou no script e rode:

```bash
python3 financeiro/scripts/build_model.py financeiro/modelo-financeiro-comuna.xlsx
```
