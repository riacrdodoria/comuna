# Plano financeiro — Comuna | Cozinha Urbana

Versão 0.2, 05/12/2026. Arquivo: [`modelo-financeiro-comuna.xlsx`](modelo-financeiro-comuna.xlsx) (todas as contas são fórmulas; mude as células azuis em **Premissas**).

> **Importante:** esta versão usa premissas de mercado estimadas. Nenhum número histórico da operação anterior entrou ainda. Os resultados abaixo mudam assim que tivermos os dados do Ricardinho (lista no fim).

## O que o modelo cobre

| Aba | Conteúdo |
|---|---|
| Resumo | Investimento, aporte necessário, payback, resultado 2027–2028, ponto de equilíbrio e alertas |
| Premissas | Todas as entradas, com seletor de cenário (Pessimista, Base, Otimista) |
| Equipe | Quadro da fase 1 (18 pessoas) e custo com encargos (muda com o regime) |
| Investimento | Orçamento de R$ 100 mil + itens que ficaram fora dele + pré-operacional |
| DRE | 24 meses (jan/27 a dez/28) com ramp-up, sazonalidade e entrada das fases |
| Fluxo de Caixa | Caixa mês a mês, aporte máximo e payback |
| Equilibrio | Refeições/dia para empatar e sensibilidade volume × preço do quilo |
| Cenarios | Mês maduro em 3 cenários × 3 configurações (fase 1, + marmitas, + dark kitchen) |

## Fases modeladas

1. **Fase 1 (jan/27):** café + buffet por quilo, segunda a sexta das 7h às 18h, como a Oca opera hoje. Soft opening em 18/01.
2. **Fase 2 (abr/27):** marmitas (do dia, congeladas, fit), com R$ 25 mil de equipamento e 2 pessoas a mais.
3. **Fase 3 (jul/27):** dark kitchen para delivery (R$ 20 mil de equipamento, 3 pessoas a mais) e locação para eventos à noite e no fim de semana.

Os meses de início são premissas: troque por 99 para desligar uma fase.

## Atualização v0.2 (05/12, informações do Ricardo)

- **Cozinha e buffet não ficam no ponto.** O bloco de cozinha, buffet e salão sobe de R$ 83 mil para R$ 188 mil, usando o meio das faixas de usados da [lista de compras](../operacao/compras/).
- **Cessão do espaço = repasse do aluguel:** R$ 15 mil de aluguel + R$ 9,5 mil de IPTU, condomínio e encargos (total R$ 24,5 mil/mês). O Dr. Alberto tenta renegociar.
- **Operação igual à atual:** segunda a sexta, 7h às 18h, sem noite e sem fim de semana. Locação para eventos à noite e no fim de semana virou fase 3, junto com a dark kitchen (jul/27).
- **Forma de entrada da Aldeia** virou um seletor em Premissas, porque muda o imposto:
  - *Investidor-anjo* (padrão): mantém o Simples, a Aldeia recebe até 50% dos lucros, e o aporte só pode ser resgatado depois de 2 anos.
  - *Sócia com quotas*: a Aldeia PJ (lucro real) ou o Ricardo PF (mais de 10% da Aldeia, que fatura R$ 4,5 mi) tiram o operador do Simples. O modelo passa para Lucro Presumido, com INSS patronal sobre a folha.
  - *Mútuo sem participação*: mantém o Simples, mas a Aldeia só recebe a devolução do mútuo, sem parte nos lucros.

## Resultado do cenário Base (premissas estimadas)

| Indicador | Investidor-anjo (Simples) | Sócia com quotas (Presumido) | Mútuo sem participação (Simples) |
|---|---:|---:|---:|
| Investimento antes de abrir | R$ 350 mil | R$ 359 mil | R$ 350 mil |
| Aporte total da Aldeia | R$ 530 mil | R$ 626 mil | R$ 531 mil |
| Ponto de equilíbrio da fase 1 | 205 refeições/dia | **238 refeições/dia** | 205 refeições/dia |
| Margem EBITDA 2027 / 2028 | 5,5% / 10,3% | −0,8% / 5,0% | 5,5% / 10,3% |
| Payback do caixa | ago/28 | depois de dez/28 | ago/28 |
| Aporte devolvido até | depois de dez/28 (resgate só após 2 anos) | depois de dez/28 | set/28 |
| Recebido pela Aldeia em 2027–28 | R$ 976 mil | R$ 932 mil | R$ 1,19 mi |
| Recebido pelo Ricardinho em 2027–28 | R$ 444 mil | R$ 126 mil | R$ 232 mil |

O "recebido pela Aldeia" soma o repasse da cessão (R$ 588 mil em 24 meses, que vai quase todo para o proprietário), a participação pelo apoio administrativo, a devolução do aporte e os lucros.

Por cenário (Simples, mês maduro com todas as fases), a margem EBITDA vai de −5% a 1% (Pessimista), 8% a 12% (Base) e 15% a 17% (Otimista), conforme as fases ligadas.

## Estrutura societária modelada

Como o Ricardo descreveu em 05/12 (a estruturar com o escritório do Dr. Alberto):

- **CNPJ operador em nome do Ricardinho**, aberto depois de 18/12, com os funcionários e a operação.
- **A Aldeia aporta todo o dinheiro.** No modelo, o aporte entra quando o caixa do operador cairia abaixo de R$ 30 mil.
- **Devolução conforme o caixa é gerado:** 70% do caixa acima do mínimo, todo mês, até devolver tudo (no investidor-anjo, só a partir do mês 25).
- **Cessão onerosa do espaço** como repasse do aluguel, IPTU e condomínio.
- **Apoio administrativo pago como participação no resultado:** 10% do lucro mensal positivo (percentual a definir).
- **Pró-labore do Ricardinho só depois que o negócio gerar caixa:** a partir de jul/27, R$ 7 mil/mês (valor e data a definir).
- **Lucros meio a meio** entre Aldeia e Ricardinho, mantendo R$ 80 mil de reserva de caixa.

Todas essas alavancas estão em **Premissas**.

## Leituras principais

- **O aporte real fica perto de R$ 530 mil, não R$ 100 mil.** Sem cozinha e buffet no ponto, o investimento antes de abrir já passa de R$ 350 mil. Os dois primeiros meses ainda queimam caixa (janeiro tem só 10 dias de operação, em mês de férias).
- **Ficar no Simples vale cerca de 33 refeições por dia.** No Lucro Presumido, o INSS patronal sobre a folha e o imposto maior sobem o equilíbrio de 205 para 238 refeições por dia, com margem perto de zero no primeiro ano. Por isso a forma de entrada da Aldeia é decisão financeira, não só jurídica.
- **Teto do Simples em 2028.** Com marmitas, dark kitchen e eventos, a receita passa de R$ 4,8 mi em 12 meses. Saída provável: segundo CNPJ para delivery e marmitas. Validar com o contador.
- **O almoço é o motor.** Cada refeição deixa cerca de R$ 25 de margem de contribuição. Preço do quilo e peso médio do prato são as alavancas mais sensíveis (tabela na aba Equilibrio).
- **Comodato do café e garimpo da cozinha** são as maiores alavancas de investimento: a cozinha sozinha varia de R$ 48 mil a R$ 128 mil no usado.

## O que precisamos do Ricardinho para calibrar

Lista completa para a reunião: [`plano/perguntas-para-ricardinho.md`](../plano/perguntas-para-ricardinho.md). O essencial para o modelo:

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
