# Auditoria da Oca: por que o faturamento caiu ~24%

Leitura do Cloudfy em 05–06/12/2026. Só números agregados; nenhum nome de cliente ou funcionário foi registrado. Painel com os gráficos: https://claude.ai/artifact/WnarmAFTkKGbJHPkPDYnhM (privado). Dados em `dados/`.

> **Premissa confirmada pelo Ricardinho (08/12/2026).** Os estornos em lote de abr–mai/26 foram tratados como **venda real** (o dinheiro entrou, a comanda é que não foi fechada e foi estornada na manhã seguinte). O Ricardinho confirmou que esses lotes não eram estorno de verdade: o que foi excluído pode ser contado como venda naqueles meses. Para não exagerar, descontamos a **taxa normal de estorno** dos outros meses (~3,3% do bruto) e só o excesso entra como venda real. Com isso, abril e maio voltam ao normal (R$ 93,5 mil e R$ 87,5 mil) e a queda do ano fica em **~23,5%** (e não 29%). A conta pelo número registrado no sistema (queda de 29%) está no anexo, para comparação.

## Resumo

- Jan–nov/2025: R$ 1,24 milhão. Jan–nov/2026 (ajustado): **R$ 950 mil**. Queda de **R$ 292 mil (23,5%)**.
- A queda é de **gente**, não de prato: os cupons por dia útil foram de 157 para 120, e o tíquete subiu de R$ 33,49 para R$ 35,54.
- **Mounjaro não explica.** O prato de quilo médio subiu (0,404 → 0,412 kg por cupom), o gasto por cupom no almoço subiu 2% (igual ao reajuste do quilo), e os doces por cliente subiram 17%.
- **O que desabou foi o café e a tarde.** O café por dia caiu de ~45 para ~27 em nov/25 e nunca voltou; a tarde (15h–17h) perdeu mais de metade dos cupons. O almoço (11h–14h) segurou melhor e hoje é 90% do faturamento.
- **Nenhum produto de café saiu do cardápio** (ver seção do café): todos os cafés continuam sendo vendidos, cada um em cerca de metade do volume. Foi o público da manhã e da tarde que encolheu, não a oferta.
- **Provável causa do degrau: empresas saíram do prédio.** Os maiores escritórios que deixaram a Aldeia Cândido coincidem com a queda — My Side (set/25), Uber e Frenet (out/25) batem com o degrau de out–nov/25; Alfama (convênio de marmita) e Finfix (mai/26) vêm depois. Esvaziou o público cativo do dia, que é justamente o do café e da tarde.

## Confirmado pelo Ricardinho (08/12/2026)

**Parte do faturamento de abr–mai/26 foi lançada e depois estornada em lote.** De 09/04 a 19/06/2026, R$ 70 mil em itens foram estornados: quase tudo pela manhã (6h–8h), nas comandas 1 e 2, pelo mesmo login (compartilhado por toda a equipe, deixado aberto), em lotes no mesmo minuto, com justificativa "ERR". Toda manhã o caixa do dia anterior era fechado, as comandas 1 e 2 eram zeradas e um caixa novo era aberto, em poucos minutos.

O Ricardinho confirmou que **esses lotes não foram estorno de verdade** — foi consumo que entrou mas ficou com a comanda aberta e foi zerado na manhã seguinte. Ou seja, o dinheiro entrou; só não ficou registrado como venda fechada. Isso bate com a venda bruta por dia de abril e maio ser igual à de um mês normal e com as duas entradas grandes em dinheiro no período (R$ 14,9 mil em 29/04 e R$ 22,2 mil em 11/05).

**Como contamos.** O valor excluído volta como venda naqueles meses, descontada a taxa de estorno normal dos outros meses (~3,3% do bruto, média de dez/24 a nov/25 e mar/26), para não contar como venda o estorno legítimo que todo mês tem. Resultado: abr R$ 93,5 mil, mai R$ 87,5 mil, jun R$ 82,0 mil (acréscimo de R$ 33,2 / 30,8 / 4,5 mil sobre o registrado). Dados em `dados/faturamento_cenario_estorno.csv`.

## Ponte do faturamento (jan–nov, R$ mil)

| Etapa | R$ mil |
|---|---:|
| 2025 | 1.242,5 |
| Sábados fechados desde mai/25 (inclui evento de mar/25) | −45,7 |
| 4 dias úteis a menos | −21,1 |
| Menos clientes por dia (157 → 120) | −278,4 |
| Tíquete maior (R$ 33,49 → 35,54) | +55,1 |
| Meses atípicos de 2026, líquido (set/26 fraco, compensado por abr–mai ajustados acima da média) | −2,0 |
| **2026 ajustado** | **950,4** |

Observação: com abr–mai tratados como venda real, os três meses atípicos de 2026 quase se anulam. Setembro (feriado de 7/09, prédio vazio) puxa para baixo, mas abril e maio ajustados ficam um pouco acima da média e compensam. O que resta da queda é estrutural: menos clientes por dia e as perdas de café, tarde e sábado.

## Linha do tempo

1. **Dez/24 a set/25:** de 150 a 185 cupons por dia útil. O quilo sobe 10% (R$ 78,45 → 86,50 em mai/25), e o volume aguenta. **O pico de mar/25 (R$ 150 mil) foi um evento**, não movimento orgânico: a Octagon (produtora do evento da Red Bull) ficou o mês todo em Curitiba e fechou os almoços de toda a equipe por ~3 semanas (café por conta deles também). Tirando o evento, março teria ficado em ~R$ 115 mil, como os meses em volta — ou seja, **~R$ 35 mil (¼ do mês) foi a Octagon** (Bruna, 08/12). Parte de abr/25 também teve o evento, mas não aparece no total (abr/25 ficou no nível normal).
2. **Out–nov/25:** degrau para cerca de 130 cupons/dia, sem mudança de preço. Os cafés vendidos por dia caem de ~45 para 27. É aqui que o café e a tarde quebram — **coincide com My Side (set/25), Uber e Frenet (out/25) saindo do prédio** (ver seção da causa).
3. **Abr–mai/26:** venda registrada baixa por causa dos estornos em lote. Confirmados como venda real pelo Ricardinho, abril e maio voltam ao patamar normal (ver seção "Confirmado pelo Ricardinho").
4. **Jun–nov/26:** cerca de 130 cupons/dia. Os dias fracos de set/26 ficam em volta do feriado de 7/09.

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

## A queda do café (nov/25)

O café foi a maior quebra depois do almoço. Café vendido por dia: ~45 (mai–out/25) → 27 (nov/25) → 18 (fev/26) → ~25 (jul/26). O preço não mudou em nov/25 (o reajuste de +25% só veio em jul/26, e não derrubou o café).

**Não foi um produto que saiu do cardápio.** Comparando os produtos vendidos antes (jul–out/25) e depois (nov/25–fev/26), todos os cafés continuam no cardápio e continuam vendendo — cada um em cerca de metade do volume (`dados/cafe-produtos-antes-depois.csv`):

| Produto | Qtd. jul–out/25 | Qtd. nov/25–fev/26 | Var. |
|---|---:|---:|---:|
| Cappuccino italiano | 547 | 176 | −68% |
| Cappuccino brasileiro | 460 | 198 | −57% |
| Coado do dia | 700 | 347 | −50% |
| Coado com leite | 380 | 134 | −65% |
| Espresso duplo | 437 | 269 | −38% |
| Latte | 227 | 124 | −45% |
| Mocca | 172 | 86 | −50% |
| Macchiato | 119 | 77 | −35% |
| **Total de cafés** | **~3.860** | **~1.820** | **−53%** |

Junto com o café caiu toda a vitrine da manhã e da tarde: pão de queijo (1.783 → 845), coxinha (616 → 296), bolos e doces (todos perto de metade). O cardápio na verdade **cresceu** no período (entraram pizza, alguns pratos e cafés novos como o "affumicato") — ninguém tirou produto.

**Leitura:** não é mix nem produto. É volume. Todo o consumo de café e de vitrine, da manhã e da tarde, caiu junto e de uma vez em nov/25 — o que some é o **público** desse horário, não a oferta. **A explicação mais provável está fora da Oca: empresas saíram do prédio** (ver seção abaixo). Fatores dentro da casa (quem fazia o café saiu, a vitrine perdeu variedade/frescor, a máquina ou a qualidade mudaram) podem ter somado, mas o que coincide com o degrau é o esvaziamento do prédio. **Ressalva:** a janela "depois" (nov–fev) é verão, quando bebida quente cai naturalmente — por isso o chocolate quente despencou mais (−89%). Mas a comparação mês a mês contra o mesmo mês de 2025 (ex.: fev/25 ~42 cafés/dia x fev/26 ~18) mostra que a queda é estrutural, não só sazonal.

**Hipótese do Ricardinho (08/12): parte do café não é lançada no sistema.** Ele acredita que, no café, há vendas que a equipe cobra só na maquininha (ou em dinheiro) e não registra no PDV. Se for isso, o café **real** é maior do que o número do sistema, e parte da "queda" do café a partir de nov/25 pode ser venda que deixou de ser lançada, não cliente que deixou de vir. Isso não dá para medir pelo Cloudfy; a checagem é cruzar o total das maquininhas e do PIX do período com a venda de café registrada. Vale a pena porque, se confirmado, muda o tamanho da oportunidade do café e reforça a necessidade de integrar maquininha + PIX ao PDV desde a abertura da Comuna (ninguém cobra fora do sistema se a maquininha está integrada).

## A causa provável: empresas saíram do prédio

A Bruna (time do coworking) levantou as maiores saídas de contrato da Aldeia Cândido, e elas **coincidem com a queda**. O público do café e da tarde é o pessoal que trabalha no prédio; quando um escritório grande sai, some esse consumo primeiro. Dados em `dados/saidas-predio.csv`.

| Empresa | Saiu | Pessoas | Bate com |
|---|---|---:|---|
| My Side | set/25 | 13 | início do degrau |
| Uber | out/25 | 5 | degrau out–nov/25 |
| Frenet | out/25 (último mês na CAN) | 64 | degrau out–nov/25 |
| Alfama (convênio de marmita) | mai/26 | 16 | segunda perna, marmitas |
| Finfix | mai/26 | 10 | segunda perna |

Headcount confirmado pela Bruna (08/12). Em **set–out/25 saíram 82 pessoas** (My Side 13, Uber 5, Frenet 64); a Oca perdeu **~28 clientes por dia** no mesmo período, ou seja **cerca de 1 em cada 3 dessas pessoas almoçava aqui** — taxa de captura plausível para um prédio (nem todo mundo almoça no mesmo lugar todo dia), o que confirma que as saídas bastam para explicar o degrau. A Frenet (64) tinha duas máquinas de café na sala, então parte do consumo de café dela já era interno; ainda assim parte da equipe descia ao café, e no almoço contavam normalmente. Em **mai/26 saíram 26 pessoas** (Alfama 16 — que era o convênio de marmita — e Finfix 10).

Cruzando com os números da Oca:

| Mês | Cupons/dia | Cafés/dia | Evento |
|---|---:|---:|---|
| ago/25 | 160 | 44 | — |
| set/25 | 155 | 47 | My Side sai |
| out/25 | 139 | 42 | Uber + Frenet saem |
| nov/25 | 132 | 27 | café desaba |
| ... | | | |
| mai/26 | — | — | Alfama + Finfix saem (mês mascarado pelos estornos) |
| jun/26 | 103 | 19 | — |

De ago a nov/25 a Oca perdeu **28 cupons por dia (−18%)** e o café caiu **de 44 para 27 (−39%)** — exatamente na janela em que My Side, Uber e Frenet deixaram o prédio. O café cai mais que o almoço porque depende mais do fluxo de gente no prédio; o almoço é destino e segura melhor. A segunda perna (Alfama + Finfix, mai/26) é mais difícil de isolar porque cai dentro do período dos estornos, e Alfama especificamente era convênio de marmita.

**Ainda não é prova de causa, mas o tamanho fecha:** 82 pessoas saíram em set–out/25 e a Oca perdeu ~28 almoços/dia, uma captura de ~1 em 3 que é totalmente plausível. **Para a Comuna isso é a notícia boa:** a queda não foi a Oca piorar, foi o prédio esvaziar. Se o coworking voltar a encher — e novos contratos entrarem — o movimento volta sem precisar mudar o produto. Vale cruzar a ocupação da Aldeia mês a mês com o faturamento.

## Observações administrativas (para a Comuna corrigir)

Não são conclusão sobre caixa; são falhas de controle que a Comuna deve evitar desde a abertura:

- Estorno sem segundo autorizador e com justificativa vazia ("ERR"). A Comuna deve exigir dupla autorização de estorno.
- Fechamento de caixa não conferido: o valor informado é zero em cartões e o dinheiro informado não bate com o calculado. A Comuna deve conferir o caixa todo dia.
- O PIX por chave está cadastrado como tipo "Cheque" e o voucher como "Outros"; nenhuma maquininha (Getnet, PagSeguro) é integrada, o cartão é digitado à mão. A Comuna deve integrar PIX e maquininhas.
- 75 eventos cadastrados (R$ 111 mil em preços) cobrados fora do PDV. Eventos devem ser faturados pelo sistema.
- Certificado digital vencido (sem NF-e). Compras não lançadas desde abr/26 (sem margem confiável no sistema).

## Laudo

- **Por que caiu (cenário ajustado):**
  - O degrau de clientes em out–nov/25, junto com o colapso do café e da tarde — **provavelmente puxado por empresas que saíram do prédio** (My Side, Uber, Frenet em set–out/25; Alfama e Finfix em mai/26).
  - Os sábados fechados desde mai/25.
  - Os dias fracos de set/26 (feriado).
  - Preço, Mounjaro e mix não explicam a queda.
  - Os estornos de abr–mai/26 **não** entram como queda (confirmado pelo Ricardinho: foi venda que entrou, só não ficou registrada).
  - Parte da queda do café pode ser venda não lançada (hipótese do Ricardinho de cobrança só na maquininha) — a confirmar cruzando maquininha/PIX com a venda registrada.
- **Financeiro:** a Oca roda a cerca de 120 cupons por dia útil e tíquete de R$ 35. O modelo da Comuna (PR #8) precisa de 182 almoços/dia nas premissas atuais — recalibrar.
- **Estratégico:**
  - A demanda de almoço é fiel: o que se perdeu foi o público de periferia (café, tarde, sábado, eventos).
  - O café e a tarde são a maior oportunidade de recuperar: a oferta está lá, faltou o público. Como a causa provável é o prédio ter esvaziado (e não a Oca ter piorado), o movimento tende a voltar conforme o coworking encha de novo — vale cruzar a ocupação da Aldeia com o faturamento mês a mês.
  - A Comuna deve abrir com estorno com dupla autorização, PIX integrado, conferência diária de caixa e eventos faturados pelo sistema.

## Perguntas para o Ricardinho

1. ~~Os lotes estornados de manhã (abr–mai/26) eram consumo pago que ficou com a comanda aberta?~~ **Confirmado (08/12): sim, o dinheiro entrou.**
2. O que mudou no café e na tarde em nov/2025? **Provável resposta (Bruna): saída de empresas do prédio (My Side, Uber, Frenet).** Confirmar: quantas pessoas cada uma tinha e se eram clientes de almoço/café. E quanto do café é cobrado só na maquininha, fora do sistema?
3. De onde vieram as entradas em dinheiro de 29/04 (R$ 14,9 mil) e 11/05 (R$ 22,2 mil)?
4. Em qual conta cai o PIX por chave? Dá para ver o extrato de abr–mai/26?
5. Por que os sábados pararam em mai/25? O que houve nos dias fracos de set/26 (a casa fechou de 7 a 9/09)?

## Método

- Os relatórios foram lidos no próprio Cloudfy, em janelas de até 120 dias (limite do sistema).
- A venda por produto (café antes/depois) veio do relatório curva ABC por produto, janelas jul–out/25 e nov/25–fev/26.
- A venda por hora e por dia da semana veio dos gráficos da própria home (ano de referência 2026): `dados/vendas-por-hora-oca.csv`, `dados/vendas-por-dia-semana-oca.csv`.
- Estornos acima de R$ 500 por item (prováveis erros de digitação de peso) ficaram fora dos percentuais.
- "Menos clientes por dia" compara 2026 sem abr, mai e set com 2025.

## Rodada 2: mercado, preço e café (06/12/2026)

### Foi só a Oca?

Sim. No mesmo período em que a Oca caiu, o setor cresceu ou ficou estável.

- **Faturamento nacional de bares e restaurantes:** R$ 455 bi em 2024, R$ 495 bi em 2025 ([O Hoje/Abrasel](https://ohoje.com/2026/09/09/alimentacao-fora-do-lar-fatura-mais-mas-custos-apertam-lucro/)).
- **Índice Abrasel-Stone:** 1º tri/26 +2,8% contra o 1º tri/25 ([InfoMoney](https://www.infomoney.com.br/?p=3303321)).
- **Jul/26:** 46% dos restaurantes faturaram mais, 28% menos.
- **Canetas:** 61% dos restaurantes notam efeito, principalmente em porções menores e menos sobremesa ([Correio Braziliense/Abrasel](https://blogs.correiobraziliense.com.br/capital-sa/2026/04/24/efeito-ozempic-61-dos-bares-e-restaurantes-identificam-reducao-no-consumo/)). É mudança no que se pede, não fuga de clientes.
- **Café:** o consumo no Brasil caiu 2,3% em 2025 ([CNN/ABIC](https://www.cnnbrasil.com.br/economia/cnn-money/consumo-de-cafe-no-brasil-cai-quase-3-em-2025-diz-industria/)). O cafezinho subiu 9,8% em 12 meses até set/26.
- **Concorrência no Centro de Curitiba:** 662 cafés e similares abertos em jan–ago/26 (+23%) ([Prefeitura](https://www.curitiba.pr.gov.br/noticias/centro-de-curitiba-vive-boom-de-cafeterias-novos-negocios-crescem-23/84991)).

### O preço veio antes da queda?

Não. Ver `dados/indices.csv`. Jan/25 o quilo subiu 6% e o movimento cresceu; mai/25 subiu mais 3% e ficou estável quatro meses; a queda começa em out/25, cinco meses depois do último reajuste, com o preço parado.

### Queda do café (por dia)

| Período | Cafés por dia |
|---|---:|
| mai–set/25 | 44 a 49 |
| out/25 | 42 |
| nov/25 | 27 |
| fev/26 | 18 |
| jul/26 | 25 (depois do reajuste de +25%, não caiu) |
| ago–nov/26 | 24 a 30 |

## Vendas por hora, por dia da semana e pagamentos (06/12/2026)

### Por hora (R$ médio por dia, 2026)

O negócio vive do almoço. 11h–14h = 90% do faturamento; 12h+13h sozinhos = 79%. A manhã (7h–10h) é 4% e a tarde (15h–18h) é 6%. Abrir às 7h não se paga (R$ 11/dia, 1 cliente). Dados em `dados/vendas-por-hora-oca.csv`.

| Hora | R$/dia | Clientes/dia |
|---|---:|---:|
| 7h | 11 | 1 |
| 8h–10h | 155 | 9 |
| 11h | 222 | 6 |
| 12h | 1.802 | 45 |
| 13h | 1.346 | 31 |
| 14h | 193 | 5 |
| 15h–18h | 235 | 8 |
| 19h–21h | 12 | 0 |

### Por dia da semana (R$ médio por dia, 2026)

Todos parecidos, sem dia fraco. Só seg–sex (sem sábado/domingo no sistema). Dados em `dados/vendas-por-dia-semana-oca.csv`.

| Dia | R$/dia | Clientes/dia |
|---|---:|---:|
| Segunda | 3.882 | 113 |
| Terça | 4.064 | 116 |
| Quarta | 3.887 | 109 |
| Quinta | 4.165 | 115 |
| Sexta | 3.888 | 111 |

### Mix de pagamento (mês de referência)

Crédito 49,8% · débito 21,7% · voucher 18,3% · PIX chave 5,7% · dinheiro 3,5% · prazo 0,9%. O PIX chave está cadastrado como "Cheque". Mix por janela em `dados/pagamentos.csv`. O Cloudfy não cruza pagamento por hora.

## Histórico desde jun/2024

O sistema começa em jun/2024. No 2º semestre de 2024 a casa já faturava R$ 98 mil a R$ 119 mil por mês, com o quilo perto de R$ 78,50. O pico foi mar/25 (R$ 150 mil). Série completa em `dados/faturamento_longo.csv`.

### Comparação do mesmo período nos três anos (jun–nov, R$ mil)

Como o sistema só tem jun/24 em diante, comparo os três anos apenas nos meses que existem nos três (jun–nov):

| mês | 2024 | 2025 | 2026 |
|---|---:|---:|---:|
| jun* | 73,6 | 106,6 | 77,5 |
| jul | 100,6 | 121,5 | 96,0 |
| ago | 109,9 | 109,6 | 95,8 |
| set | 98,5 | 105,3 | 64,3 |
| out | 119,1 | 108,9 | 80,6 |
| nov | 105,6 | 89,7 | 87,1 |
| **jun–nov** | **607** | **642** | **501** |
| **jul–nov** | **534** | **535** | **424** |

\*jun/24 é mês parcial (o sistema entrou no meio do mês) e puxa 2024 para baixo. Tirando junho, **2024 e 2025 ficam praticamente iguais (~R$ 534–535 mil) e 2026 cai 21%**. Ou seja: 2025 não foi um ano inflado que 2026 corrigiu — o pico de fev–mar/25 foi compensado por um 2º semestre normal, e 2025 empatou com 2024. O normal da casa nesse período é ~R$ 534 mil, e foi **2026 que quebrou** (−21%, com set/26 o pior mês: R$ 64 mil).

## Anexo: cenário pelo número registrado no sistema (queda de 29%)

Sem a premissa de tratar os estornos como venda real, a conta fica:

| Mês | Registrado | Estornos | Ajustado | Fat/dia reg. | Fat/dia ajust. |
|---|---:|---:|---:|---:|---:|
| abr/26 | R$ 60.298 | R$ 36.319 | R$ 93.525 | R$ 3.015 | R$ 4.676 |
| mai/26 | R$ 56.681 | R$ 33.778 | R$ 87.564 | R$ 2.834 | R$ 4.378 |
| jun/26 | R$ 77.511 | R$ 7.268 | R$ 82.066 | R$ 3.691 | R$ 3.908 |

| Cenário | Jan–nov/26 | Queda vs 2025 |
|---|---:|---:|
| Registrado no sistema | R$ 881,7 mil | −29,0% |
| **Ajustado (esta versão)** | **R$ 950,4 mil** | **−23,5%** |
| Ajustado (100% dos estornos como venda) | R$ 959,1 mil | −22,8% |

Os estornos em lote distorceram cerca de R$ 69 mil (uns 5,5 pontos da queda). Dados em `dados/faturamento_cenario_estorno.csv`.

Inventário do que foi salvo do Cloudfy: `../inventario-cloudfy.md`.
