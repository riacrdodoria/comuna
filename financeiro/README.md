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
| Cenários de volume | ±20% | **Pessimista = Oca hoje; Base = Oca 2025; Otimista = perto do pico de mar/25** |
| Sazonalidade | genérica | padrão da Oca em 2025 (março forte, dezembro fraco) |

## O resultado: com os custos de hoje, a conta não fecha

No cenário Base (voltar ao volume de 2025, mútuo com cláusula de anjo, Simples, 2% da receita à Aldeia pela exploração):

- **O almoço precisa de 187 refeições por dia para empatar.** A Oca faz ~93 hoje e fez ~125 em 2025. O pico foi ~200 cupons por dia em março de 2025.
- **Custos fixos de R$ 88 mil por mês** (cessão R$ 24,5 mil + equipe R$ 38 mil + pró-labore R$ 7 mil + contas R$ 17 mil) contra **R$ 19,80 de margem por almoço**.
- **EBITDA de −R$ 266 mil em 2027 e −R$ 126 mil em 2028.** O aporte da Aldeia passaria de R$ 700 mil sem retorno até 2028.
- **A cessão de R$ 24,5 mil pesa ~25% do faturamento atual da Oca.** Em restaurante, ocupação costuma ficar em até 10%.

Premissas de 06/12 (Ricardo): sem arquiteto nem obra, sem designer contratado (identidade com Claude), sem chef (a cozinheira comanda a cozinha, R$ 3,8 mil), e a empresa só abre depois do encerramento do contrato com a Oca.

## O que precisa ser verdade para fechar a conta

Cada linha soma uma alavanca à anterior (cenário Base, salvo indicação):

| Configuração | Equilíbrio (almoços/dia) | EBITDA 2027 | EBITDA 2028 | Margem 2028 | Aporte da Aldeia |
|---|---:|---:|---:|---:|---:|
| 1. Como está | 187 | −R$ 266 mil | −R$ 126 mil | −5,3% | R$ 716 mil |
| 2. Cessão cai para R$ 10 mil | 151 | −R$ 92 mil | R$ 48 mil | 2,0% | R$ 420 mil |
| 3. + equipe de 8 (folha ~R$ 32 mil) | 131 | R$ 0 | R$ 141 mil | 5,9% | R$ 341 mil |
| 4. + quilo a R$ 92 e pró-labore só em 2028 | **124** | R$ 75 mil | R$ 178 mil | 7,3% | R$ 321 mil |
| 5. Igual a 4, com volume perto do pico | 124 | R$ 309 mil | R$ 481 mil | 15,8% | R$ 283 mil |
| 6. Igual a 4, com o volume da Oca hoje | 124 | −R$ 187 mil | −R$ 162 mil | −9,2% | R$ 644 mil |

Leitura:

1. **Volume é a condição número um.** Com o movimento de hoje (~93 almoços), nenhuma combinação de custos fecha. A Comuna precisa voltar pelo menos ao nível de 2025 (~125–130 almoços por dia) e crescer o café.
2. **A cessão precisa cair para perto de R$ 10 mil** enquanto o volume não volta. Como a Aldeia paga R$ 24,5 mil ao proprietário, a diferença é, na prática, um subsídio da Aldeia (ou o resultado da renegociação do Dr. Alberto).
3. **Equipe de 8 a 10 pessoas**, com o Ricardinho fazendo gestão, compras e caixa.
4. **Reajuste do quilo para ~R$ 92** e pró-labore só depois do primeiro ano.
5. **Investimento enxuto:** o modelo já usa o P0 da frente de compras (R$ 105 mil em cozinha, buffet, salão, louças e iluminação; café externo na fase 2), o que dá R$ 226 mil antes de abrir com redecoração (sem arquiteto nem obra), identidade feita com Claude (só produção física, R$ 4 mil), totens, licenças, contingência e pré-operacional. A versão enxuta de compras (R$ 65–70 mil) tiraria mais ~R$ 40 mil.

A aba **Equilibrio** tem duas tabelas para testar isso: lucro mensal por almoços/dia × preço do quilo, e almoços/dia de equilíbrio por cessão × folha.

### Comparação das formas de entrada da Aldeia (configuração 4, Base)

No Lucro Presumido (Aldeia ou Ricardo PF como sócios com quotas), a configuração 4 precisa de 141 almoços por dia em vez de 124, tem EBITDA de −R$ 31 mil em 2027 e R$ 58 mil em 2028 (2,4%), e o aporte sobe para R$ 387 mil. O Simples vale cerca de 17 almoços por dia.

## Estrutura societária modelada

Como o Ricardo decidiu em 06/12 (detalhe em `societario/desenho-mutuo-e-exploracao.md`, PR 2; a estruturar com o Dr. Alberto):

- **CNPJ operador em nome do Ricardinho**, aberto depois de 18/12, com os funcionários e a operação.
- **A Aldeia aporta todo o dinheiro.** No modelo, o aporte entra quando o caixa do operador cairia abaixo de R$ 30 mil.
- **Devolução conforme o caixa é gerado:** 70% do caixa acima do mínimo, todo mês, até devolver tudo (no investidor-anjo puro, só a partir do mês 25; no mútuo com cláusula de anjo, desde o início).
- **Contrato de exploração:** a operadora paga à Aldeia um fixo pelo espaço (repasse do aluguel, IPTU e condomínio) mais um percentual da receita pela marca, pelos padrões e pelo apoio administrativo. O modelo usa 2% como marcador (percentual a definir); cada ponto percentual custa cerca de 3 almoços por dia no equilíbrio.
- **Aldeia só como mutuante, com cláusula de investidor-anjo:** não entra no quadro de sócios, o operador fica no Simples, o mútuo é devolvido pelo caixa e, depois de quitado, a Aldeia recebe até 50% do lucro.
- **Pró-labore do Ricardinho só depois que o negócio gerar caixa:** a partir de jul/27, R$ 7 mil/mês (valor e data a definir).
- **Lucros meio a meio** entre Aldeia (como investidora-anjo) e Ricardinho, mantendo R$ 80 mil de reserva de caixa.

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
