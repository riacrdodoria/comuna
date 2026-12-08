# Plano financeiro — Comuna | Cozinha Urbana

Versão 0.3, 05/12/2026, calibrada com os dados da Oca (Cloudfy). Arquivo: [`modelo-financeiro-comuna.xlsx`](modelo-financeiro-comuna.xlsx) (todas as contas são fórmulas; mude as células azuis em **Premissas**).

> **Importante:** volume, preço, tíquete, mix e sazonalidade agora vêm do Cloudfy da Oca. Ainda são estimativas: folha, CMV real, contas de consumo e o que a Oca paga hoje de ocupação.

## O que o modelo cobre

| Aba | Conteúdo |
|---|---|
| Resumo | Investimento, aporte necessário, payback, resultado 2027–2028, ponto de equilíbrio e alertas |
| Premissas | Todas as entradas, com seletor de cenário (Pessimista, Base, Otimista) |
| Equipe | Quadro enxuto da fase 1 (10 pessoas) e custo com encargos (muda com o regime) |
| Investimento | Orçamento de R$ 100 mil + itens que ficaram fora dele + pré-operacional |
| DRE | 24 meses (jan/27 a dez/28) com ramp-up, sazonalidade e entrada das fases |
| Fluxo de Caixa | Caixa mês a mês, aporte máximo e payback |
| Equilibrio | Refeições/dia para empatar e sensibilidade volume × preço do quilo |
| Cenarios | Mês maduro em 3 cenários × 3 configurações (fase 1, + marmitas, + dark kitchen) |

## Fases modeladas

1. **Fase 1 (jan/27):** café + buffet por quilo, segunda a sexta das 7h às 18h, como a Oca opera hoje. Soft opening em 18/01.
2. **Fase 2 (abr/27):** marmitas (do dia, congeladas, fit), com R$ 20 mil de equipamento e 1 pessoa a mais. A Oca já vende ~120 por mês.
3. **Fase 3 (jul/27):** dark kitchen para delivery (R$ 20 mil de equipamento, 3 pessoas a mais) e locação para eventos à noite e no fim de semana.

Os meses de início são premissas: troque por 99 para desligar uma fase.

## v0.3: calibrado com os dados reais da Oca

Fonte: [diagnóstico do Cloudfy](../operacao/diagnostico-oca/diagnostico-oca-cloudfy.md) (PR 9). O que mudou no modelo:

| Premissa | v0.2 (estimada) | v0.3 (Oca) |
|---|---:|---:|
| Almoços por dia útil na maturidade | 250 | **130** (Oca hoje ~93; 2025 ~125) |
| Preço do quilo / tíquete do almoço | R$ 89,90 / ~R$ 46 | **R$ 86,48 / ~R$ 37** |
| Café por dia | 120 tíquetes | **50** (Oca hoje ~20; caiu ~45% em 2026) |
| Coffee breaks e eventos corporativos | dentro de eventos | **R$ 6 mil/mês desde a abertura** (Oca: 75 eventos fora do caixa, Aldeia cliente recorrente) |
| Equipe da fase 1 | 18 pessoas, R$ 71,5 mil | **10 pessoas, R$ 39,4 mil** |
| Custos fixos (com cessão de R$ 24,5 mil) | R$ 56 mil | **R$ 41 mil** |
| Investimento antes de abrir | R$ 350 mil | **R$ 226 mil** (P0 da frente de compras, café externo na fase 2, sem obra, sem designer) |
| Cenários de volume | ±20% | **Pessimista = Oca hoje; Base = Oca 2025; Otimista = perto do pico de mar/25** (ver ressalva abaixo) |
| Sazonalidade | genérica | padrão da Oca em 2025 (março forte, dezembro fraco) |

### Confirmações do Ricardinho (08/12/2026)

Duas coisas foram confirmadas depois de ver os gráficos da auditoria, e ajustam a leitura (não os números do cenário Base, que já parte do nível de 2025):

- **Estornos de abr–mai/26 = venda real.** O Ricardinho confirmou que os lotes estornados de manhã foram consumo que entrou e não ficou registrado. A queda real de 2025 para 2026 é de **~23,5%**, não 29% (ver auditoria). Isso não muda o Base — que já usa o volume de 2025 como meta —, mas reforça que o ponto de partida da Comuna é o nível de 2025 recuperável, e não o fundo de 2026.
- **O pico de mar/25 foi um evento (ajusta o cenário Otimista).** O recorde de R$ 150 mil em mar/25 veio da Octagon/Red Bull, que fechou os almoços por ~3 semanas (~R$ 35 mil do mês, ¼). Não é movimento orgânico recorrente. O teto orgânico real de 2025 foi ~R$ 115–125 mil/mês, então o cenário **Otimista não deve ser calibrado no pico de março** — usar o patamar orgânico de 2025, tratando eventos como receita extra e eventual.
- **Café pode ser maior do que o sistema mostra (hipótese).** O Ricardinho acredita que parte das vendas de café é cobrada só na maquininha, sem lançamento no PDV. Se for verdade, o café real é maior do que os ~50/dia que o modelo usa, e a premissa de café está **conservadora** (é upside, não risco). Não dá para quantificar pelo Cloudfy; a checagem é cruzar maquininha/PIX com a venda de café registrada. **Consequência prática:** a Comuna precisa integrar maquininha + PIX ao PDV desde a abertura, para que esse dinheiro apareça no caixa — o que também melhora a margem contábil do modelo.

## O resultado: com os custos de hoje, a conta não fecha

No cenário Base (voltar ao volume de 2025, mútuo com cláusula de anjo, Simples, marca sem taxa):

- **O almoço precisa de 179 refeições por dia para empatar.** A Oca faz ~93 hoje e fez ~125 em 2025. O pico foi ~200 cupons por dia em março de 2025.
- **Custos fixos de R$ 88 mil por mês** (cessão R$ 24,5 mil + equipe R$ 38 mil + pró-labore R$ 7 mil + contas R$ 17 mil) contra **R$ 20,50 de margem por almoço**.
- **EBITDA de −R$ 232 mil em 2027 e −R$ 78 mil em 2028.** O aporte da Aldeia passaria de R$ 630 mil sem retorno até 2028.
- **A cessão de R$ 24,5 mil pesa ~25% do faturamento atual da Oca.** Em restaurante, ocupação costuma ficar em até 10%.

Premissas de 06/12 (Ricardo): sem arquiteto nem obra, sem designer contratado (identidade com Claude), sem chef (a cozinheira comanda a cozinha, R$ 3,8 mil), e a empresa só abre depois do encerramento do contrato com a Oca.

## O que precisa ser verdade para fechar a conta

Cada linha soma uma alavanca à anterior (cenário Base, salvo indicação):

| Configuração | Equilíbrio (almoços/dia) | EBITDA 2027 | EBITDA 2028 | Margem 2028 | Aporte da Aldeia |
|---|---:|---:|---:|---:|---:|
| 1. Como está | 179 | −R$ 232 mil | −R$ 78 mil | −3,3% | R$ 632 mil |
| 2. Cessão cai para R$ 10 mil | 144 | −R$ 58 mil | R$ 96 mil | 4,0% | R$ 379 mil |
| 3. + equipe de 8 (folha ~R$ 32 mil) | 125 | R$ 34 mil | R$ 188 mil | 7,9% | R$ 321 mil |
| 4. + quilo a R$ 92 e pró-labore só em 2028 | **118** | R$ 110 mil | R$ 227 mil | 9,3% | R$ 304 mil |
| 5. Igual a 4, com volume perto do pico | 118 | R$ 353 mil | R$ 542 mil | 17,8% | R$ 280 mil |
| 6. Igual a 4, com o volume da Oca hoje | 118 | −R$ 161 mil | −R$ 127 mil | −7,2% | R$ 584 mil |

Leitura:

1. **Volume é a condição número um.** Com o movimento de hoje (~93 almoços), nenhuma combinação de custos fecha. A Comuna precisa voltar pelo menos ao nível de 2025 (~125–130 almoços por dia) e crescer o café.
2. **A cessão precisa cair para perto de R$ 10 mil** enquanto o volume não volta. Como a Aldeia paga R$ 24,5 mil ao proprietário, a diferença é, na prática, um subsídio da Aldeia (ou o resultado da renegociação do Dr. Alberto).
3. **Equipe de 8 a 10 pessoas**, com o Ricardinho fazendo gestão, compras e caixa.
4. **Reajuste do quilo para ~R$ 92** e pró-labore só depois do primeiro ano.
5. **Investimento enxuto:** o modelo já usa o P0 da frente de compras (R$ 105 mil em cozinha, buffet, salão, louças e iluminação; café externo na fase 2), o que dá R$ 226 mil antes de abrir com redecoração (sem arquiteto nem obra), identidade feita com Claude (só produção física, R$ 4 mil), totens, licenças, contingência e pré-operacional. A versão enxuta de compras (R$ 65–70 mil) tiraria mais ~R$ 40 mil.

A aba **Equilibrio** tem duas tabelas para testar isso: lucro mensal por almoços/dia × preço do quilo, e almoços/dia de equilíbrio por cessão × folha.

### Comparação das formas de entrada da Aldeia (configuração 4, Base)

No Lucro Presumido (Aldeia ou Ricardo PF como sócios com quotas), a configuração 4 precisa de 135 almoços por dia em vez de 118, tem EBITDA de R$ 4 mil em 2027 e R$ 107 mil em 2028 (4,4%), e o aporte sobe para R$ 356 mil. O Simples vale cerca de 17 almoços por dia.

## Estrutura societária modelada

Desenho final do Ricardo em 06/12 (detalhe em `societario/desenho-mutuo-e-exploracao.md`, seção 6, PR 2; a estruturar com o Dr. Alberto):

- **CNPJ operador em nome do Ricardinho**, aberto depois de 18/12, com os funcionários e a operação.
- **A Aldeia aporta todo o dinheiro.** No modelo, o aporte entra quando o caixa do operador cairia abaixo de R$ 30 mil.
- **Ordem do caixa livre:** primeiro a reserva mínima de 2 meses de custo fixo e folha; depois todo o excedente devolve o mútuo (sem juros, ou só IPCA); depois de quitado, lucros 50/50.
- **Contrato de exploração:** a operadora paga à Aldeia um fixo pelo espaço (repasse do custo, hoje ~R$ 24,5 mil) e o BPO a preço de custo (valor a definir, hoje 0 no modelo; pode ir embutido no fixo). **Marca sem taxa.** Não há percentual sobre a receita.
- **Aldeia só como mutuante, com cláusula de investidor-anjo:** não entra no quadro de sócios, o operador fica no Simples, o mútuo é devolvido pelo caixa e, depois de quitado, a Aldeia recebe até 50% do lucro.
- **Pró-labore do Ricardinho só depois que o negócio gerar caixa:** a partir de jul/27, R$ 7 mil/mês (valor e data a definir).
- **Lucros meio a meio** entre Aldeia (como investidora-anjo, só sobre o lucro) e Ricardinho, depois de pró-labore, impostos e reserva.

Todas essas alavancas estão em **Premissas**.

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
