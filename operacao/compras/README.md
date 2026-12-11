# Compras: mobiliário, equipamentos e garimpo de usados

Versão de 05/12/2026 (revisada no mesmo dia: cozinha e buffet não ficam no ponto). Prazo para pedidos: **23/12/2026** (antes do recesso de fornecedores).

> **Resumo (atualizado em 05/12, à noite).** A cozinha e o buffet **não ficam no ponto**: a reposição é quase total. O teto desta frente é de **R$ 60 a 100 mil**. No pior caso (nada do salão ficando), o soft opening (P0) custa cerca de R$ 109 mil a preço de usado. Com o lote do Rebouças, o P0 cabe em cerca de R$ 99 mil. Para chegar a R$ 60 a 70 mil, o café externo vai para a fase 2 e o resto vem de lotes garimpados (seção 3). O garimpo já começou: varremos cerca de 1.000 anúncios da Grande Curitiba e separamos 68 com link e preço. O mais promissor é um restaurante vendendo tudo no Rebouças (22 mesas, 70 cadeiras, bancadas inox, coifa, forno e fritadeira por R$ 10.500).

Arquivos desta pasta:

| Arquivo | O que é |
|---|---|
| [`controle-capex-inventario.xlsx`](controle-capex-inventario.xlsx) | **Planilha de controle.** Abas: Resumo (orçado contra pago, por prioridade e por área, contra o teto), Necessidades (54 itens com preço alvo), Compras (registro de cada compra, que alimenta o resumo), Garimpo OLX (shortlist com status) e Inventário (patrimônio, incluindo comodatos) |
| [`garimpo-olx.csv`](garimpo-olx.csv) | Shortlist de 68 anúncios da OLX em Curitiba e região, vistos em 05/12/2026, com link, preço, bairro e observação |
| [`lista-mobiliario-equipamentos.csv`](lista-mobiliario-equipamentos.csv) | Lista item a item: área, quantidade, prioridade, faixa de preço usado, **preço alvo** (com base nos anúncios), preço de referência novo e status. Separador `;` |
| este README | Estratégia, canais, cronograma até 23/12, checklist de inspeção e orçamento |

## 1. Princípio: reposição quase total, comprando em lotes

1. **Cozinha e buffet saem com a Oca.** Toda a lista de cozinha (C) e buffet (B) está como "Comprar". Coifa (C08) e câmara fria (C11) estão como "Verificar": costumam ser instalação do imóvel e podem ficar. Confirmar na vistoria.
2. **Não comprar o lote de equipamentos da Oca.** Por causa do cuidado com sucessão (ver seção 8), não recomendamos comprar o conjunto de equipamentos do operador anterior, mesmo que seja barato. Se algum item isolado da Oca fizer muito sentido, só com aval do Dr. Alberto, a preço de mercado e com recibo ou nota.
3. **Priorizar lotes de restaurantes fechando.** Um lote resolve várias linhas da planilha com uma visita e um frete, e dá poder de negociação. Os três primeiros contatos estão na seção 4.0.
4. **Testar antes de pagar** (seção 5) e **registrar toda compra** na aba Compras da planilha, para o CAPEX real fechar sozinho.

## 2. Prioridades

| Prioridade | Quando precisa estar pronto | O que entra |
|---|---|---|
| **P0** | Soft opening (18/01) | Operar como antes: cozinha, buffet, balanças, salão, café externo e louças |
| **P1** | Inauguração (01/02) | Melhorias: forno combinado, lava-louças, Mesa Grande, Varanda, Mercearia, iluminação, guarda-sóis, máquina de gelo |
| **P2** | Depois da estabilização (fev/mar) | Dark kitchen e marmitas congeladas: ultracongelador, seladora, freezers de estoque, etiquetadora, embaladora a vácuo |

**Café externo: P0 ou fase 2?** A frente de licenças ([PR #6](https://github.com/riacrdodoria/comuna/pull/6)) recomenda reabrir com o layout que já era licenciado e levar o café para a frente só na fase 2, para não abrir projeto novo na Vigilância nem mexer no projeto de incêndio. Se essa recomendação for aceita, os itens K01 a K09 da planilha passam para P1, e o P0 cai de cerca de R$ 99 mil para R$ 87 mil a preço alvo. Nesse caso, ainda vale garimpar o balcão e a vitrine do café com calma, sem pressa de 23/12.

P2 não precisa ser pedido até 23/12. Mas, se aparecer um ultracongelador bom em leilão ou fechamento de restaurante antes disso, vale comprar: é o item mais caro da lista e o que mais varia de preço.

## 3. Orçamento estimado e teto de R$ 60 a 100 mil

Teto definido pelo Ricardo em 05/12: **entre R$ 60 mil e R$ 100 mil** para esta frente.

A coluna **preço alvo** da planilha é o valor que consideramos razoável pagar por item usado, com base nos anúncios de Curitiba vistos em 05/12/2026. A conta abaixo é o pior caso, **sem nada do salão ficando no ponto**. Quando a vistoria disser o que fica, basta preencher a coluna "Qtd que fica no ponto" na aba Necessidades e o total se ajusta sozinho.

| Prioridade | Orçado a preço alvo (pior caso) |
|---|---:|
| P0 · soft opening | R$ 109.360 |
| P1 · inauguração | R$ 45.380 |
| P2 · dark kitchen e marmitas | R$ 31.700 |
| **Total** | **R$ 186.440** |

### Como caber no teto

| Cenário | P0 estimado | O que precisa acontecer |
|---|---:|---|
| **Teto de R$ 100 mil** | cerca de R$ 99 mil | Fechar o lote do Rebouças (economiza cerca de R$ 10 mil contra comprar item a item). Café externo entra completo, com máquina em comodato |
| **Meta de R$ 60 a 70 mil** | cerca de R$ 65 a 70 mil | Tudo acima, mais: café externo na fase 2 (−R$ 11,5 mil); mobília do pátio ficando no ponto (−R$ 5 mil); Mesa Grande com mesas comuns unidas no início e cadeiras Tiffany do lote de São José dos Pinhais (−R$ 6 mil); louças, utensílios e cubas em lote garimpado (−R$ 6 mil); balcão de sobremesas trocado por mesa neutra (−R$ 3 mil) |

Abaixo de R$ 60 mil só fecha se boa parte das mesas e cadeiras do salão ficar no ponto. P1 e P2 ficam fora do teto e entram com o caixa da operação.

### Itens que podem sair de graça (comodato)

- **Máquina de espresso e moedores:** torrefações de Curitiba costumam ceder em comodato em troca de consumo mínimo mensal de café. Pedir proposta a pelo menos três.
- **Expositores de bebidas:** Ambev, Coca-Cola e marcas de sorvete costumam ceder refrigeradores com a marca deles. Avaliar se a marca no equipamento conflita com a identidade da Comuna.

## 4. Onde garimpar em Curitiba

### Mobiliário por ambiente (a vila da Comuna)

As cadeiras podem ser misturadas: cada ambiente do concept book ganha um modelo, o que deixa o garimpo bem mais barato e combina com a ideia de vila. A lista da planilha está separada assim:

| Ambiente | Onde fica na planta R02 | Lugares | Cadeira sugerida | Candidato no garimpo |
|---|---|---:|---|---|
| Praça | Pátio descoberto | 52 | Metal ou material de área externa | Mobília atual do pátio, se ficar |
| Café | Frente, servindo a praça | cerca de 18 | Banquetas de balcão + bistrô | Balcão de bar de época (R$ 6.500) |
| Cantina | Salão frontal, 134 m² | cerca de 68 | Madeira ou bistrô | Lote do Rebouças: 70 cadeiras + 22 mesas |
| Mesa Grande | Área intermediária, 53 m² | cerca de 40 | Tiffany de ferro ou madeira escura, em mesas coletivas | 70 Tiffany (São José dos Pinhais) ou 60 de madeira escura (Sítio Cercado); mesa rústica maciça (R$ 2.600) |
| Varanda | Lounge | 6 poltronas | Poltronas de brechó | Poltronas de imbuia restauradas (Guabirotuba) |
| Casa | Área posterior, 47 m² | 12 a 16 | Estofadas, sala de reunião (P1) | A buscar |

### Lote do Rebouças (visitado em 10/12 por Ricardo e Ricardinho)

Um único vendedor, desmobilizando o próprio restaurante, com três anúncios: [mesas, cadeiras e fornos](https://www.olx.com.br/vi/1557498183), [inox e refrigeração](https://www.olx.com.br/vi/1558959510) e [fogão, fritadeira e balcões](https://www.olx.com.br/vi/1557548017). Não tem ligação com a Oca, então não traz risco de sucessão.

A base é a **lista que o Ricardo fechou na visita: R$ 16.550**. Ela inclui itens que não estão nos anúncios (o freezer, a bancada de 1,90), e os preços dela valem sobre os dos anúncios. Duas notas:
- A **"câmara fria" de R$ 3.200**, pelo anúncio, é uma **geladeira inox de 4 portas, 800 L, 220 V**. Ela cobre uma das duas geladeiras (C09), não a câmara. A câmara do ponto continua como "verificar".
- A **bancada inox de 1,90** é uma bancada (não a pia) e entra com as 3 bancadas de 1,50 x 0,60 por **R$ 2.000** no total (C12). A **mesa com pia de 2 cubas** (1,90 x 0,80, R$ 1.200) é outro item do mesmo vendedor, **fora da lista**: vale perguntar, porque a cozinha precisa de 2 pias (C13).

| Item | Preço | Cobre na planilha | Comparação com o garimpo | Avaliação |
|---|---:|---|---|---|
| 22 mesas + 70 cadeiras | R$ 5.000 | S01 e S02 (Cantina inteira) e sobram 5 mesas | R$ 71 por lugar. Outros lotes: R$ 166 a R$ 212 | Ótimo |
| Geladeira inox 4 portas 800 L 220 V | R$ 3.200 | C09 (1 de 2) | R$ 2.100 a R$ 5.000 | Justo. Testar temperatura por 2 h |
| Bancada inox 1,90 + 3 bancadas inox 1,50 x 0,60 | R$ 2.000 | C12 (todas) | Mesas inox avulsas de R$ 450 a R$ 1.450 | Bom (R$ 500 por bancada) |
| Forno a gás Venâncio guilhotina | R$ 1.300 | C25 | Venâncio Roma a R$ 2.100 | Bom |
| Forno elétrico de convecção Progás | R$ 1.000 | C04 | Forno turbo a gás a R$ 5.410 | Bom. Conferir voltagem |
| Fogão industrial 6 bocas | R$ 650 | C01 | R$ 300 a R$ 3.790 | Bom. Conferir pressão e gás |
| Fritadeira elétrica água e óleo | R$ 700 | C06 | R$ 350 a R$ 1.250 | Justo |
| Prateleira inox 5 níveis 0,80 | R$ 500 | C14 | Estantes inox de R$ 1.000 a R$ 1.400 | Bom |
| Balcão de caixa inox com gaveta | R$ 700 | S10 | | Útil na saída do buffet |
| Balcão de apoio inox (micro-ondas) | R$ 600 | C24 | | Opcional |
| Freezer horizontal Midea 150 L (visto na visita, fora dos anúncios) | R$ 900 | C10 (parcial) | Freezers de 400 a 550 L de R$ 1.000 a R$ 2.200 | Parece quase novo, mas é pequeno para estoque. Serve no café; senão, tirar ou pedir R$ 600 |
| **Lista fechada pelo Ricardo na visita** | **R$ 16.550** | | | |
| Mesa com pia 2 cubas 1,90 x 0,80 (fora da lista) | R$ 1.200 | C13 (1 de 2) | Pias industriais de R$ 520 a R$ 2.890 | Justo. Vale incluir |
| Prateleira inox 4 níveis 2,00 x 1,80 | R$ 1.300 | C14 | | Vale levar: estoque seco |
| Bancada inox 2 níveis 2,00 x 0,80 | R$ 800 | C12 (extra) | | Opcional |
| Coifa inox 3,00 x 1,00 | R$ 2.000 | C08 | Coifa nova: R$ 8 mil a R$ 20 mil | Só se a coifa do ponto sair |
| Coifa inox 1,50 | R$ 500 | C08 | | Pequena para a linha de cocção |

**O que as fotos mostram** ([pasta de fotos](fotos-lote-reboucas/), 16 fotos de 10/12):
- **Salão:** mesas quadradas de madeira escura com pé central e cadeiras de madeira com assento estofado cinza. Estão inteiras e com estilo uniforme, combinando com a paleta madeira da Cantina. Conferir o tecido dos assentos de perto: se estiver manchado, reestofar sai por cerca de R$ 40 a R$ 60 por cadeira.
- **Inox:** bancadas, prateleiras e a pia de 2 cubas em bom estado, sem amassados visíveis. Só precisam de limpeza pesada.
- **Geladeira de 4 portas:** inox, inteira, com as portas alinhadas. Testar se segura 2 a 5 °C por 2 horas antes de pagar.
- **Fogão de 6 bocas:** estrutura pintada (não é inox) e grelhas de ferro fundido. É robusto. Conferir se os registros abrem e fecham e se é de alta ou baixa pressão.
- **Forno Venâncio de guilhotina:** usado, com gordura acumulada. Pedir para acender. Ao lado dele há um **fogareiro de 2 bocas** que não está nos anúncios: pedir para incluir (é o item C02).
- **Forno de convecção Progás:** modelo de bancada, menor do que parece no anúncio. Serve para assados e gratinados, não substitui um combinado. Ele está apoiado num **carrinho esqueleteiro de assadeiras** que também vale pedir no lote.
- **Itens nas fotos que não estão nos anúncios:** um balcão com vitrine de vidro e estrutura inox (foto 5570) e um armário inox com tampo de granito (foto 5568). Perguntar o preço: podem servir de vitrine e apoio no café.
- **Coifa:** aparece instalada sobre a linha de cocção. Se for levar, a desmontagem e a remontagem com o duto precisam de serralheiro.

**Negociação sugerida (Ricardo concorda em oferecer menos):** a lista de R$ 16.550 sem o freezer de 150 L dá R$ 15.650. Oferecer **cerca de R$ 13.500 à vista**, com retirada de tudo de uma vez, pedindo para incluir o fogareiro de 2 bocas e o carrinho esqueleteiro. Se ele topar colocar a pia de 2 cubas, subir até cerca de R$ 14.500. Teto: os R$ 15.650. A coifa de 3 m fica reservada até a vistoria do ponto.

**O que o lote não cobre** no soft opening:
- **Cozinha:** 1 geladeira de 4 portas, 1 freezer grande, 2 pias (ou 1, se a de 2 cubas entrar), chapa ou char broiler, caldeirões e fogareiro, processador, liquidificador, cubas GN, panelas e utensílios, 4 estantes de aço e conversão para gás natural.
- **Buffet inteiro:** 2 balcões quentes, 1 refrigerado, 1 de sobremesas, 2 balanças de self-service e louças.
- **Salão:** cadeiras e mesas coletivas da Mesa Grande. As 5 mesas que sobram ajudam.
- **Pátio e café**, se entrarem na abertura.

Com o lote, o P0 a preço alvo fica em cerca de **R$ 103 mil** (R$ 92 mil sem o café externo). Ricardinho disse que o lote "quase completa a cozinha". Na conta, ele cobre cerca de 60% da cozinha, mas nada do buffet. O buffet (cerca de R$ 30 mil) é agora a maior lacuna.

### 4.0 Garimpo em andamento (anúncios vistos em 05/12)

Lista completa com 68 anúncios em [`garimpo-olx.csv`](garimpo-olx.csv) e na aba Garimpo OLX da planilha. Os primeiros contatos:

| Prioridade | Anúncio | Preço | Onde | Link |
|---|---|---:|---|---|
| 1 | Restaurante vendendo tudo: 22 mesas + 70 cadeiras, 4 bancadas inox, coifa, forno Venâncio, forno Progás e fritadeira | R$ 10.500 | Rebouças | [ver](https://www.olx.com.br/vi/1557498183) |
| 2 | 15 mesas + 60 cadeiras de madeira escura, visual rústico | R$ 12.750 | Sítio Cercado | [ver](https://www.olx.com.br/vi/1547250756) |
| 3 | Fabricante de inox no Boqueirão que vende seminovos (linha de buffet completa por R$ 16.900; também fogão, forno, char, geladeira, câmara fria) | sob consulta | Boqueirão | [ver](https://www.olx.com.br/vi/1433222695) |
| 4 | Balcão buffet térmico quente/frio 2,85 m | R$ 5.000 | Fazenda Rio Grande | [ver](https://www.olx.com.br/vi/1555635107) |
| 5 | 70 cadeiras Tiffany de ferro com assento estofado (R$ 75 cada, confirmar) | R$ 5.250 | São José dos Pinhais | [ver](https://www.olx.com.br/vi/1551865220) |
| 6 | Geladeiras 4 portas inox usadas | R$ 2.499 a R$ 2.900 | Portão e CIC | [ver](https://www.olx.com.br/vi/1542864937) · [ver](https://www.olx.com.br/vi/1512003154) |
| 7 | Balanças Toledo Prix 4 (conferir selo do IPEM) | R$ 2.000 a R$ 3.090 | Alto Boqueirão e Boa Vista | [ver](https://www.olx.com.br/vi/1541042227) · [ver](https://www.olx.com.br/vi/1511283815) |
| 8 | Fogão industrial 6 bocas a gás | R$ 3.790 | Uberaba | [ver](https://www.olx.com.br/vi/1538590661) |
| 9 | Forno turbo a gás 5 esteiras | R$ 5.410 | Rebouças | [ver](https://www.olx.com.br/vi/1413268606) |
| 10 | Lava-louças industrial Netter NT200 ou Hobart Ecomax 500, revisadas, com teste no local (P1) | R$ 12.000 | Água Verde | [ver](https://www.olx.com.br/vi/1557219529) |

Anúncios somem rápido. Antes de visitar, confirmar por mensagem na própria OLX que o item ainda está disponível e pedir foto da plaqueta (marca, modelo, voltagem).

### 4.1 Marketplaces (busca diária)

- **OLX**, região de Curitiba e Paranaguá, categorias *Gastronomia e Hotelaria* e *Equipamentos para Comércio*. Exemplos vistos em 05/12: linha de buffet completa por R$ 16.900 (Boqueirão), balcão de buffet por R$ 3.800 (CIC), forno combinado por R$ 7.500 (São José dos Pinhais), cadeiras de restaurante por R$ 125 a R$ 199, ultracongeladores de R$ 15 mil a R$ 25 mil.
- **Facebook Marketplace e grupos** de compra e venda de equipamentos para restaurante em Curitiba.
- **Mercado Livre**, filtrando por Curitiba e "usado".
- Criar alertas de busca salvos para: buffet térmico, balcão self service, forno combinado, lava-louças capota, geladeira 4 portas, cadeiras restaurante lote, ultracongelador, máquina espresso 2 grupos.

### 4.2 Lojas de equipamentos (novos para comparar, perguntar por seminovos e recompra)

- **Friomix Equipamentos** — Rua Dr. Carvalho Chaves, 1046, Parolin. Refrigeração, buffet térmico, inox, coifas. O site não fala em usados; perguntar.
- **Tripacon** — fogões industriais em Curitiba.
- **Silgas Equipamentos** — cozinha industrial em Curitiba.
- **Atlântica Refrigeração** — equipamentos para gastronomia.
- **Fora de Curitiba (plano B, com frete):** Salão dos Usados e Point das Cozinhas, em São Paulo, vendem usados revisados com garantia.

### 4.3 Leilões

- **Topo Leilões** (Curitiba, 100% online): fez os leilões de móveis e equipamentos do Festval/Nacional (abril/2025) e do Condor (abril/2026), com freezers, balcões refrigerados, geladeiras, gôndolas e prateleiras. Ótimo para refrigeração e estantes da Mercearia. Cadastrar e ativar alertas.
- **Leilões judiciais e extrajudiciais** (TRT da 9ª Região, falências): aparecem lotes de "equipamentos de restaurante". Atenção a prazo de retirada e estado "no estado em que se encontra".
- **Bens inservíveis da Prefeitura e do Estado:** bom para cadeiras, mesas e estantes de escolas e escritórios, que o concept book já prevê.

### 4.4 Restaurantes fechando (o garimpo de verdade)

- **Bazares de fechamento:** exemplo real, o bazar dos móveis da Mercadoteca do Mossunguê (setembro/2025), com mesas, cadeiras, sofás e banquetas a partir de R$ 100. Esse tipo de venda acontece com pouco aviso.
- **Rede de contatos do Ricardinho** e do time anterior: fornecedores, técnicos de refrigeração e representantes sabem quem está fechando antes de virar anúncio.
- **Abrasel-PR, contadores e imobiliárias de pontos comerciais** (repasses): quem fecha um ponto quer se livrar do mobiliário rápido.
- **Técnicos de refrigeração e de cozinha industrial:** muitos compram e revendem equipamentos revisados. Bom canal para geladeira, freezer e lava-louças.

## 5. Checklist de inspeção antes de pagar

Regra geral: **pagar só depois de testar ligado**, de preferência com um técnico para itens acima de R$ 3 mil. Pedir recibo com descrição, número de série e valor (vira patrimônio da empresa).

- **Refrigeração (geladeiras, freezers, balcões frios, ultracongelador):** ligar e medir temperatura depois de 2 horas; ouvir o compressor; ver borrachas das portas, ferrugem no gabinete, gás usado e voltagem.
- **Gás (fogões, chapas, fritadeiras, fornos):** o Ricardo informou gás natural da Compagás, com contêineres atrás do imóvel. Confirmar na vistoria se é gás natural encanado ou GLP em tanque, e a pressão da rede. A maioria dos equipamentos usados à venda vem regulada para GLP e precisa trocar os injetores para gás natural (item C23 da planilha, cerca de R$ 250 por equipamento com técnico). Acender todos os queimadores; ver válvulas e registros.
- **Elétrica:** conferir voltagem (127 V, 220 V ou trifásico) contra o quadro do ponto. Forno combinado, lava-louças e ultracongelador quase sempre pedem trifásico.
- **Inox:** preferir inox 304 em bancadas que tocam alimento; testar com ímã (o 304 quase não atrai).
- **Balança de self-service:** precisa ser homologada pelo Inmetro e ter selo de verificação do IPEM-PR válido. Conferir também se conversa com o sistema de PDV que for escolhido. Na dúvida, comprar nova.
- **Cadeiras e mesas:** estabilidade (sentar e balançar), estrutura sem trinca, estofado lavável, empilhável de preferência. Manter a paleta do concept book (oliva, terracota, mostarda, creme e madeira); pintura e estofado novos resolvem modelos diferentes.
- **Coifa e câmara fria existentes:** laudo de limpeza da coifa e dutos; câmara fria segurando temperatura. Os dois pesam na licença sanitária e no Bombeiro.

## 6. Cronograma até 23/12

| Datas | O que fazer | Responsável |
|---|---|---|
| 07–11/12 | Contatar os 10 primeiros anúncios da seção 4.0 e visitar os lotes do Rebouças e do Sítio Cercado; confirmar com o Ricardinho o que de mobiliário, coifa e câmara fria fica no ponto; cadastrar na Topo Leilões e criar alertas na OLX e no Facebook; pedir propostas de comodato de café a 3 torrefações | Ricardo + Ricardinho |
| 07–11/12 | Pedir ao arquiteto a planta nova com o café na frente e confirmar pontos de água, esgoto e elétrica do café externo | Ricardo |
| 14–15/12 | Fechar os lotes de salão e as peças grandes de cozinha e buffet (fogão, forno, balcões, geladeiras), com retirada a partir da entrega do ponto | Ricardo + Ricardinho |
| 16 ou 18/12 | Vistoria com teste de cada equipamento; atualizar o status da planilha; fechar a lista "Comprar" | Ricardinho + técnico |
| 16–20/12 | Visitar ofertas da OLX e lojas; fechar refrigeração e buffet que faltarem; encomendar balcão do café na marcenaria | Ricardinho |
| 21–23/12 | **Último prazo:** pagar e agendar entrega de todo P0; fechar comodatos de café e bebidas; balanças novas pedidas | Ricardo |
| 04–08/01 | Recebimento, instalação e teste; pintura e estofado do mobiliário garimpado | Time de implantação |

## 7. Logística

- **Frete:** carretos dentro de Curitiba costumam custar algumas centenas de reais por viagem; agrupar retiradas no mesmo dia e na mesma região.
- **Onde guardar:** o próprio ponto, a partir da entrega. Antes disso, combinar retirada só depois do dia 16/18.
- **Alçada:** sugerimos que o Ricardinho possa fechar sozinho compras de até R$ 3 mil por item, e acima disso com aval do Ricardo. A ajustar quando a estrutura societária estiver definida.
- **Registro:** cada compra entra na planilha (colunas de status e observações) com valor pago, para fechar o CAPEX real na modelagem financeira.

## 8. Riscos

- **Sucessão com a Oca:** comprar o conjunto de equipamentos e o mobiliário da operação anterior, no mesmo ponto e com o mesmo administrador, reforça a leitura de que a Comuna continua o negócio da Oca (sucessão trabalhista e tributária). Por isso a recomendação é não comprar o lote da Oca e equipar a Comuna com itens de terceiros, com recibo. Validar com o Dr. Alberto, junto do distrato.
- **Orçamento:** com reposição quase total, o P0 passa do teto. Acompanhar o saldo na aba Resumo a cada compra.
- **Coifa ou câmara fria com problema:** prazo longo e custo alto, e travam a licença sanitária.
- **Recesso:** lojas, técnicos e transportadoras param entre 24/12 e 04/01. Tudo P0 precisa estar pago e agendado até 23/12.
- **Usado sem garantia:** testar sempre ligado e, nos itens caros, pagar a visita de um técnico (bem mais barato que um compressor queimado).
- **Balança sem selo:** pode gerar autuação; não economizar aqui.

## 9. O que falta para fechar esta lista

1. Confirmar o que de mobiliário, coifa e câmara fria fica no ponto (Ricardinho). Cozinha e buffet já sabemos que saem.
2. **Planta nova** com o café externo servindo a praça: ela não está no repositório, só a R02 de 2023. Com ela, ajustamos quantidades de mesas, cadeiras e o balcão do café.
3. Escolha do sistema de PDV e autoatendimento, para comprar balanças compatíveis.
4. Teto de CAPEX confirmado na modelagem financeira.

## Fontes

- Planta R02 (André Henning Studio, 28/09/2023) e concept book, em [`referencias/`](../../referencias/).
- Anúncios da OLX em Curitiba e região, consultados em 05/12/2026: buscas por "buffet self service", "forno combinado", "cadeiras restaurante", "ultracongelador" e "fogão industrial 6 bocas" em [olx.com.br](https://www.olx.com.br/comercio-e-escritorio/gastronomia/estado-pr/regiao-de-curitiba-e-paranagua).
- [Friomix Equipamentos](https://www.friomixrefrigeracao.com.br/), [Tripacon](https://www.tripacon.com.br/fogoes_industriais-s4423.html), [Silgas](https://www.silgasequipamentos.com.br/cozinha-industrial), [Atlântica Refrigeração](https://atlanticarefrigeracao.com.br/).
- [Salão dos Usados](https://www.salaodosusados.com.br/) e [Point das Cozinhas](https://www.pointdascozinhas.com.br/) (São Paulo).
- Leilão Festval/Nacional pela Topo Leilões: [catve.com](https://catve.com/noticia/6/443738/supermercados-festval-realizam-grande-leilao-de-moveis-e-equipamentos-em-curitiba). Leilão Condor pela Topo Leilões: [wherecuritiba.com.br](https://www.wherecuritiba.com.br/condor-realiza-leilao-online-de-equipamentos-e-mobiliarios/).
- Bazar da Mercadoteca do Mossunguê: [tribunapr.com.br](https://www.tribunapr.com.br/noticias/curitiba-regiao/bazar-em-curitiba-vende-moveis-da-mercadoteca-a-partir-de-r100/).
