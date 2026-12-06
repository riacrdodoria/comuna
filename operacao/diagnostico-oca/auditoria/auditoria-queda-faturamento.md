# Auditoria da Oca: por que o faturamento caiu 29%

Leitura do Cloudfy em 05/12/2026. Só números agregados; nenhum nome de cliente ou funcionário foi registrado. Painel com os gráficos: https://claude.ai/artifact/WnarmAFTkKGbJHPkPDYnhM (privado). Dados em `dados/`.

## Resumo

- Jan–nov/2025: R$ 1,24 milhão. Jan–nov/2026: R$ 882 mil. Queda de R$ 361 mil (29%).
- A queda é de **gente**, não de prato: os cupons por dia útil foram de 157 para 120 (fora os meses de crise), e o tíquete subiu de R$ 33,49 para R$ 35,54.
- **Mounjaro não explica.** O prato de quilo médio subiu (0,404 → 0,412 kg por cupom), o gasto por cupom no almoço subiu 2% (igual ao reajuste do quilo), e os doces por cliente subiram 17%.
- **Mix:** todas as categorias caíram, exceto as marmitas. O café e a tarde caíram mais (tarde −54%, café −43%), por isso o almoço passou de 73% para 78% do faturamento.
- **Risco de caixa (sinal forte, a investigar):** em abr–mai/2026, R$ 70 mil em itens foram estornados, quase todos pelo mesmo login (compartilhado por toda a equipe), autoautorizados, em lotes entre 6h e 8h, nas comandas 1 e 2. Com os estornos somados, a venda bruta de abril (R$ 96,6 mil) e a de maio (R$ 90,5 mil) ficam perto de um mês normal.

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
4. **Jun–nov/26:** volta a cerca de 130/dia. Os dias fracos de set/26 ficam em volta do feriado de 7/09 (ver Rodada 3).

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

- 2.981 itens estornados. 2.974 deles foram feitos no mesmo login, que lançou e autorizou o próprio estorno. Esse login era o do gerente, deixado aberto e usado por todos, então não identifica quem fez.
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

- O PIX por chave está cadastrado como tipo "Cheque" e responde por só 5% a 6% do que entra. O voucher está como "Outros". Nenhuma maquininha (Getnet, PagSeguro) é integrada: o cartão é digitado à mão.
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

## Rodada 2: mercado, preço e café (06/12/2026)

### Foi só a Oca?

Sim. No mesmo período em que a Oca caiu 29%, o setor cresceu ou ficou estável.

- **Faturamento nacional de bares e restaurantes:** R$ 455 bi em 2024, R$ 495 bi em 2025 ([O Hoje/Abrasel](https://ohoje.com/2026/09/09/alimentacao-fora-do-lar-fatura-mais-mas-custos-apertam-lucro/)).
- **Índice Abrasel-Stone:** 1º tri/26 +2,8% contra o 1º tri/25. Março/26 foi o 6º mês seguido igual ou acima do ano anterior ([InfoMoney](https://www.infomoney.com.br/?p=3303321)).
- **Jul/26:** 46% dos restaurantes faturaram mais, 28% faturaram menos. Em jan/26, 23% estavam no prejuízo.
- **Canetas:** 61% dos restaurantes notam efeito, principalmente em porções menores, pratos divididos, menos sobremesa e menos álcool ([Correio Braziliense/Abrasel](https://blogs.correiobraziliense.com.br/capital-sa/2026/04/24/efeito-ozempic-61-dos-bares-e-restaurantes-identificam-reducao-no-consumo/)). É mudança no que se pede, não fuga de clientes.
- **Café:** o consumo no Brasil caiu 2,3% em 2025, depois de o varejo subir 37% em 2024 ([CNN/ABIC](https://www.cnnbrasil.com.br/economia/cnn-money/consumo-de-cafe-no-brasil-cai-quase-3-em-2025-diz-industria/)). O cafezinho subiu 9,8% em 12 meses até set/26 ([IPCA](https://mercadoeconsumo.com.br/15/10/2026/foodservice/cafezinho-sobe-257-em-setembro-e-lidera-altas-da-alimentacao-fora-do-lar/)).
- **Concorrência no Centro de Curitiba:** 662 cafés e similares abertos em jan–ago/26 (+23%) ([Prefeitura](https://www.curitiba.pr.gov.br/noticias/centro-de-curitiba-vive-boom-de-cafeterias-novos-negocios-crescem-23/84991)).
- **Home office no Centro Cívico:** não há dado público. O melhor substituto é o movimento da própria Aldeia (check-ins e ocupação) mês a mês.

### O preço veio antes da queda?

Não. Ver `dados/indices.csv`, em índice com jan–abr/25 = 100.

- **Jan/25:** o quilo subiu 6% e o movimento cresceu em fev–mar.
- **Mai/25:** o quilo subiu mais 3% e o movimento ficou estável por quatro meses.
- **Out/25:** a queda começa cinco meses depois do último reajuste, e o preço não mudou mais.

### Canetas: quem fica é quem não toma?

É uma hipótese possível: quem toma a caneta deixa de vir, e quem fica come igual ou mais doce. O livre subiu de 25,0% para 25,6% dos pratos, o que vai nessa direção. Mesmo assim, o efeito parece pequeno perto da queda:

- A queda veio em degraus (out/25 e nov/25), e não aos poucos, acompanhando a adoção das canetas.
- A Oca perdeu 24% dos clientes por dia, mais do que a fatia de usuários de caneta explicaria.
- O setor cresceu no mesmo período.

### Queda do café

| Período | Cafés por dia | Observação |
|---|---:|---|
| mai–set/25 | 44 a 49 | — |
| out/25 | 42 | — |
| nov/25 | 27 | Preço igual; salgados e doces por dia caem junto |
| fev/26 | 18 | — |
| mai/26 | 15 | — |
| jul/26 | 25 | Café sobe 25% (cappuccino R$ 12 → 15, coado R$ 8 → 10) |
| ago–nov/26 | 24 a 30 | A venda não caiu depois do reajuste |

Comparando jan–nov de 2025 e 2026, a manhã (9h às 10h) perdeu 50% dos cupons e a tarde (15h às 17h) perdeu 58%. O gatilho está dentro da casa ou do prédio, em nov/25.

### Linha do tempo com perguntas

Está em `dados/linha_tempo.csv` e no painel. Para cada período há o que aconteceu na Oca, o que aconteceu no mercado e a pergunta para o Ricardinho.

## Rodada 3: estornos, setembro, PIX e histórico (06/12/2026)

### Os estornos de abr–mai/26 eram vendas a mais?

Não. A venda bruta (líquida + estornos) por dia aberto foi de R$ 4.831 em abril, contra R$ 4.874 em março. Ou seja: se os estornos não tivessem acontecido, abril e maio teriam ficado na média dos meses anteriores. A casa vendeu o normal, e uma parte grande foi desfeita depois.

**A característica dos estornos é uma rotina de manhã:** o caixa do dia anterior é fechado, os itens das comandas 1 e 2 são estornados em lote e um caixa novo é aberto, tudo em poucos minutos. Exemplo de 30/04: caixa fechado às 7h14, estornos às 7h14, caixa novo às 7h17. As comandas 1 e 2 parecem ter servido de comanda "geral" do dia anterior, zerada antes de abrir.

- Os estornos de mais de R$ 500 por item não são vendas grandes: quase todos são peso digitado errado no buffet a quilo (47 kg = R$ 4.178), mais um evento de R$ 5 mil e um coffee de R$ 900.
- O "pagamento de conta" (consumo de funcionários) tem 74 lançamentos pequenos desde dez/24 e não explica as entradas em dinheiro de R$ 14,9 mil (29/04) e R$ 22,2 mil (11/05).
- Como o login era compartilhado, o sistema não diz quem fez. Só quem operava o caixa pode explicar.

### Setembro/26

O feriado de 7/09 caiu numa segunda-feira, e a casa ficou fechada de 7 a 9/09. Os dias fracos de 2 a 4/09 e de 10/09 ficam em volta do feriado (semana emendada, prédio vazio), mas não são o feriado em si. Os dias 24 e 28/09 não têm relação com ele.

### PIX

O PIX não é zero: o "PIX CHAVE" está cadastrado com tipo "Cheque", e responde por 4,8% a 6,2% do que entra, conforme a janela. Para um restaurante em 2026, é pouco. O PIX por QR Code integrado nunca foi usado e a conta digital do Cloudfy não foi aberta. A hipótese a checar é se parte dos clientes pagava por PIX direto na chave, fora do caixa. Só o extrato da conta confirma.

| Janela | Crédito | Débito | Dinheiro | PIX | Voucher |
|---|---:|---:|---:|---:|---:|
| dez/24–mar/25 | 48,4% | 27,4% | 7,6% | 5,8% | 10,3% |
| abr–jul/25 | 49,6% | 22,7% | 10,2% | 6,2% | 11,0% |
| ago–nov/25 | 49,9% | 22,0% | 12,7% | 5,3% | 9,1% |
| dez/25–mar/26 | 47,1% | 19,3% | 16,7% | 5,3% | 10,6% |
| abr–jul/26 | 44,3% | 19,1% | 21,3% | 4,8% | 9,0% |
| ago–nov/26 | 47,6% | 23,0% | 10,2% | 6,0% | 12,4% |

### Histórico desde jun/2024

O sistema começa em jun/2024. No 2º semestre de 2024 a casa já faturava R$ 98 mil a R$ 119 mil por mês, com o quilo perto de R$ 78,50. O pico foi mar/25 (R$ 150 mil). Série completa em `dados/faturamento_longo.csv`.

### Novas perguntas para o Ricardinho

1. O que eram as comandas 1 e 2? Por que eram zeradas toda manhã, entre o fechamento e a abertura do caixa?
2. Quem abria o caixa de manhã em abr–mai/26? (O login era compartilhado.)
3. Em qual conta cai o PIX por chave? Dá para ver o extrato de abr–mai/26?
4. O que aconteceu com o café em nov/25?
5. A casa fechou de 7 a 9/09 por quê? O que houve em 24 e 28/09?

Inventário do que foi salvo do Cloudfy: `../inventario-cloudfy.md`.

## Cenário: e se os estornos de abr–mai não fossem perda de venda? (06/12, a confirmar com Ricardinho)

Hipótese do Ricardo: nos estornos em lote de 09/04 a 19/06/2026, o dinheiro entrou — a comanda é que não foi fechada direito. Ou seja, não foram vendas perdidas. Para testar, somamos esses estornos de volta ao faturamento e mantemos só a taxa normal de estorno dos outros meses (~3,2%, média de 2025) como cancelamento de verdade.

| Mês | Faturamento registrado | Estornos | **Faturamento ajustado** | Fat/dia registrado | Fat/dia ajustado |
|---|---:|---:|---:|---:|---:|
| abr/26 | R$ 60.298 | R$ 36.319 | **R$ 93.525** | R$ 3.015 | R$ 4.676 |
| mai/26 | R$ 56.681 | R$ 33.778 | **R$ 87.564** | R$ 2.834 | R$ 4.378 |
| jun/26 | R$ 77.511 | R$ 7.268 | **R$ 82.066** | R$ 3.691 | R$ 3.908 |

Com o ajuste, abr e mai deixam de ser meses de crise e voltam ao patamar normal de 2026 (o fat/dia de abril, R$ 4.676, fica igual ao de março, R$ 4.694). Isso bate com o que já tínhamos visto: a venda bruta por dia de abril e maio era igual à de um mês normal.

**No ano (jan–nov):**

| Cenário | Faturamento jan–nov/26 | Queda vs 2025 |
|---|---:|---:|
| Registrado | R$ 881,7 mil | −29,0% |
| **Ajustado (estorno = venda real, taxa normal mantida)** | **R$ 950,4 mil** | **−23,5%** |
| Ajustado (100% dos estornos como venda) | R$ 959,1 mil | −22,8% |

Ou seja: tratando esses estornos como venda que entrou, a queda do ano cai de **29% para cerca de 23,5%**. Os estornos em lote distorceram cerca de **R$ 69 mil** (uns 5,5 pontos da queda). O resto da queda — cerca de R$ 292 mil, ou 23,5% — continua real e vem de menos clientes, do café e da tarde que despencaram e dos sábados fechados.

**Para confirmar com o Ricardinho:** esses lotes da manhã nas comandas 1 e 2 eram consumo que foi pago (dinheiro/cartão) mas ficou com a comanda aberta e foi estornado no fechamento do dia seguinte? Se sim, o dinheiro entrou no caixa e a venda é real — só não foi registrada como venda fechada. Dados do cenário em `dados/faturamento_cenario_estorno.csv`.
