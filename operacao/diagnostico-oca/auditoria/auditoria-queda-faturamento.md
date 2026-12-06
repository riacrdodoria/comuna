# Auditoria da Oca: por que o faturamento caiu 29%

Leitura do Cloudfy em 05/12/2026. Só números agregados; nenhum nome de cliente ou funcionário foi registrado. Painel com os gráficos: https://claude.ai/artifact/WnarmAFTkKGbJHPkPDYnhM (privado). Dados em `dados/`.

## Resumo

- Jan–nov/2025: R$ 1,24 milhão. Jan–nov/2026: R$ 882 mil. Queda de R$ 361 mil (29%).
- A queda é de **gente**, não de prato: os cupons por dia útil foram de 157 para 120 (fora os meses de crise), e o tíquete subiu de R$ 33,49 para R$ 35,54.
- **Mounjaro não explica.** O prato de quilo médio subiu (0,404 → 0,412 kg por cupom), o gasto por cupom no almoço subiu 2% (igual ao reajuste do quilo), e os doces por cliente subiram 17%.
- **Mix:** todas as categorias caíram, exceto as marmitas. O café e a tarde caíram mais (tarde −54%, café −43%), por isso o almoço passou de 73% para 78% do faturamento.
- **Risco de caixa (sinal forte, a investigar):** em abr–mai/2026, R$ 70 mil em itens foram estornados, quase todos pelo mesmo usuário, que se autoautorizou, em lotes entre 6h e 8h, nas comandas 1 e 2. Com os estornos somados, a venda bruta de abril (R$ 96,6 mil) e a de maio (R$ 90,5 mil) ficam perto de um mês normal.

## Ponte do faturamento (jan–nov, R$ mil)

| Etapa | R$ mil |
|---|---:|
| 2025 | 1.242,5 |
| Sábados fechados desde mai/25 (inclui evento de mar/25) | −45,7 |
| 4 dias úteis a menos | −21,1 |
| Quedas de abr–mai e set/2026 | −70,6 |
| Menos clientes por dia (157 → 120) | −278,4 |
| Tíquete maior (R$ 33,49 → 35,54) | +55,1 |
| 2026 | 881,7 |

## Linha do tempo

1. **Dez/24 a set/25:** de 150 a 185 cupons por dia útil. O quilo sobe 10% (R$ 78,45 → 86,50 em mai/25), e o volume aguenta.
2. **Out–nov/25:** degrau para cerca de 130 cupons/dia, sem mudança de preço. Os cafés vendidos por dia caem de 47 para 27.
3. **Abr–mai/26:** média de 82 cupons/dia e 20 dias abaixo de R$ 2.500. Quase tudo é estorno (ver abaixo).
4. **Jun–nov/26:** volta a cerca de 130/dia, com seis dias fracos em set/26.

## Teste do Mounjaro (jan–nov)

| Indicador | 2025 | 2026 | Var. |
|---|---:|---:|---:|
| Quilos por cupom de buffet a quilo | 0,404 | 0,412 | +2% |
| Gasto por cupom no almoço (11h–14h) | R$ 40,20 | R$ 41,02 | +2% |
| Livres entre os pratos de buffet | 25,0% | 25,6% | +0,6 p.p. |
| Doces e bolos por cliente | 0,157 | 0,183 | +17% |
| Marmitas vendidas | 1.370 | 1.369 | 0% |
| Cupons no almoço | 24.790 | 18.217 | −27% |

As canetas de GLP-1 cresceram muito no Brasil desde o lançamento do Mounjaro, em maio/25. O efeito pode existir no mercado, mas não aparece no prato de quem continua indo à Oca.

## Sinais de risco de caixa

**Estornos (itens de até R$ 500, % da venda bruta):**

- Jan–nov/25: 3,2% em média; cerca de 65% autoautorizados (quem lança é quem autoriza).
- Dez/25: 13,9%, com muitos estornos à noite em eventos (chopp).
- Jan–fev/26: 7,6%.
- **Abr/26: 37,6%. Mai/26: 37,3%.**
- Jun/26: 8,6%.
- Desde dez/25, 100% dos estornos são autoautorizados.

**O padrão de abr–mai/26:**

- 2.981 itens estornados. 2.974 deles foram feitos pelo mesmo usuário, que lançou e autorizou o próprio estorno.
- 2.537 foram feitos entre 6h e 8h, antes de abrir, em lotes no mesmo minuto, nas comandas 1 e 2.
- A justificativa é "ERR"/"ERRR".
- Os itens são buffet a quilo (1.160), livre (378), marmita, bebidas e café.
- O padrão vai de 09/04 a 19/06/2026.

**Pagamentos x vendas (fechamento por data e forma de pagamento):**

| Mês | Vendas líquidas | Estornos | Venda bruta | Pagamentos no caixa | Em dinheiro |
|---|---:|---:|---:|---:|---:|
| mar/26 | 103.275 | 3.942 | 107.217 | 104.830 | 7.997 |
| abr/26 | 60.298 | 36.319 | 96.617 | 74.529 | 22.027 |
| mai/26 | 56.681 | 33.778 | 90.459 | 82.230 | 33.117 |
| jun/26 | 77.511 | 7.268 | 84.779 | 78.959 | 6.667 |

- Houve duas entradas grandes em dinheiro sem venda no dia: R$ 14,9 mil em 29/04 e R$ 22,2 mil em 11/05.
- Mesmo contando essas entradas, ficam cerca de R$ 30 mil de consumo estornado sem pagamento registrado.
- Há dias abertos quase zerados: 20/04 (R$ 516), 30/04 (R$ 201) e 08/05 (R$ 186).

**Outros sinais:**

- O PIX aparece zerado em todos os períodos. Deve estar lançado como "Outros" ou "Cheque", ou entrar fora do sistema.
- O fechamento de caixa não é conferido: o valor informado é zero em cartões e o dinheiro informado não bate com o calculado.
- 75 eventos estão cadastrados (R$ 111 mil em preços), cobrados fora do PDV.
- O certificado digital está vencido.
- Não há compras lançadas desde abr/26.

**Leitura:** são sinais a investigar, não uma conclusão. Há explicações inocentes possíveis: comandas de convênio ou de empresa deixadas abertas e acertadas por fora, testes, ou uma falha de integração. A confirmação está fora do sistema: extratos das maquininhas, extrato bancário e PIX do período, e a explicação de quem operava o caixa. Para vendas não registradas em geral, o sistema sozinho não basta: o teste é cruzar os extratos das adquirentes e do banco com o PDV, mês a mês.

## Laudo

- **Por que caiu:**
  - O degrau de clientes em out–nov/25, junto com o colapso do café e da tarde.
  - Os sábados fechados.
  - Os estornos em lote de abr–mai/26, que derrubam a venda registrada.
  - Os dias fracos de set/26.
  - Preço, Mounjaro e mix não explicam a queda.
- **Administrativo:**
  - Estorno sem segundo autorizador e justificativas vazias.
  - Caixa sem conferência.
  - Certificado vencido.
  - Compras e custos não lançados: não há margem confiável no sistema.
- **Financeiro:** a Oca roda a cerca de 120 cupons por dia útil e tíquete de R$ 35. O modelo da Comuna (PR #8) precisa de 182 almoços/dia nas premissas atuais.
- **Estratégico:**
  - A demanda de almoço é fiel: o que se perdeu foi gente e periferia (café, tarde, sábado, eventos).
  - A Comuna deve abrir com estorno com dupla autorização, PIX integrado, conferência diária de caixa e eventos faturados pelo sistema.

## Perguntas para o Ricardinho

1. O que eram as comandas 1 e 2, e por que tantos itens foram estornados nelas às 6h–7h entre abril e junho de 2026?
2. De onde vieram as entradas em dinheiro de 29/04 e 11/05?
3. Como o PIX é recebido, e em qual conta?
4. O que mudou em out–nov/2025: equipe, café, horário, obra no prédio, concorrente?
5. Por que os sábados pararam em mai/25? O que houve nos dias fracos de set/26?

## Método

- Os relatórios foram lidos no próprio Cloudfy, sem baixar arquivos, em janelas de até 120 dias (limite do sistema).
- Estornos acima de R$ 500 por item (prováveis erros de digitação de peso) ficaram fora dos percentuais.
- "Cupom de buffet a quilo" = cupons das 11h às 14h menos livres, especiais e marmitas.
- "Menos clientes por dia" compara 2026 sem abr, mai e set com 2025.
- Os relatórios gerados ficam marcados no Cloudfy como emitidos pelo usuário do Ricardinho.
