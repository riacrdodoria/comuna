# Sistemas: PDV, autoatendimento, balança, delivery e fiscal

_Versão 3, 06/12/2026. Avaliação aberta: a Comuna não precisa ficar no sistema atual (Cloudfy). A pesquisa usou sites públicos dos fornecedores e comparativos independentes. Nenhum preço foi cotado formalmente: são preços de tabela publicados ou estimativas, marcados como tal._

## 1. Recomendação

_Versão 3 (06/12): ver também o [comparativo visual](comparativo-pdv.html) ([artefato](https://claude.ai/artifact/FXqaYAWViQeNWPMa48hEAN))._

**Fazer demonstração com Cloudfy e Sischef. No papel, os dois atendem a Comuna: Cloudfy 87% e Sischef 80% de aderência ponderada (buffet com peso 3).** O Saipos é bom em delivery, mas não mostra autopesagem com autopagamento de buffet (58%). O Consumer fica como plano B barato (45%). O desempate é o que o Ricardinho conta do Cloudfy no dia a dia e o que cada um faz ao vivo no roteiro da demo. Escolher em dezembro, assinar quando o CNPJ novo existir (depois do encerramento do contrato com a Oca).

| | Por que está na lista |
|---|---|
| **Cloudfy** (atual) | Cobre mais itens: autopesagem, self-checkout, totem, KDS, 26 apps de delivery, offline, NF-e de entrada para mercearia, suporte em Curitiba. Ricardinho já conhece. Abordar como cliente novo, por sigilo |
| **Sischef** | Melhor alternativa: autopesagem e **totem de checkout** na saída, convênio com empresas, financeiro forte, KDS com vários pontos, suporte 7 dias, recomendado pelo iFood. Ponto a provar: funcionamento sem internet |
| Saipos | Mais forte em delivery (50+ apps, roteirização, WhatsApp). Mas a página de peso dinâmico mostra o operador pesando, o totem é só de pedido, a contingência não cobre queda da internet do restaurante e a nota em reclamações caiu para 6,6/10. Reconsiderar se delivery passar de um terço da receita |
| Consumer (plano B) | R$ 59,90 a R$ 269,90/mês, mas sem autopesagem e sem autopagamento de buffet |

Fora da lista, e por quê:

- **Colibri, TOTVS Food Service, Teknisa**: robustos, mas pensados para redes. Preço só por revenda/proposta, implantação pesada para uma loja e prazo apertado.
- **Goomer, Anota AI**: são canais de pedido (cardápio digital, totem de pedido, WhatsApp). Não emitem NFC-e nem fazem estoque. Podem entrar depois como complemento, não como sistema principal.
- **Zig**: cashless para bares e eventos. Pode fazer sentido para os eventos à noite e no fim de semana no futuro, não para o buffet.

### O que decide entre os três

A demo deve rodar **o fluxo real da Comuna**, não a apresentação padrão do vendedor:

1. Cliente pesa o prato sozinho, a comanda abre, ele pega um suco e um café, e paga sozinho no totem com Pix. Sai a NFC-e.
2. Um pedido do café (área externa) feito no totem cai na tela da bancada com senha.
3. Um pedido do iFood e um do delivery próprio caem numa tela separada da cozinha.
4. Uma marmita congelada é produzida em lote e dá baixa nos insumos.
5. A internet cai no meio do almoço. O que continua funcionando?
6. Um relatório de comandas abertas no fechamento e o DRE do mês.

O sistema que fizer os passos 1 e 5 sem gambiarra ganha. Delivery e financeiro desempatam.

## 2. Como a operação ficaria no sistema

A operação de partida é a mesma de hoje: **café e buffet de almoço, das 7h às 18h, de segunda a sexta**. Depois entram dark kitchen, marmitas e locação para eventos à noite e no fim de semana.

### Buffet a quilo com autopagamento (almoço)

1. Cliente monta o prato.
2. **Autopesagem**: o cliente pesa o prato no terminal. O sistema desconta a tara, aplica o preço do quilo e abre ou alimenta uma comanda (cartão reutilizável ou comprovante com QR). O mesmo prato não pode ser pesado duas vezes.
3. Bebidas, sobremesas e café entram na mesma comanda.
4. **Saída**: o cliente lê a comanda no **totem de checkout** e paga com Pix ou cartão por aproximação. A NFC-e sai na hora.
5. **Um caixa humano** continua aberto para dinheiro, convênio e exceções.

Contra evasão: comanda obrigatória e numerada, perda de comanda cobrada pelo valor máximo (aviso visível na entrada), anfitrião na saída nas primeiras semanas e relatório diário de comandas abertas.

### Café na área externa (servindo a praça)

Totem de pedido (escolhe, paga, recebe senha) mais PDV de balcão. Pedidos caem numa tela na bancada do café. Pedido por QR Code na mesa da praça pode vir depois.

### Dark kitchen e marmitas (fase 2)

Pedidos dos apps (iFood, 99Food, Keeta) e do delivery próprio numa tela só, com tela de cozinha separada do salão. Cardápio e preço por canal, para absorver a comissão dos apps. Produção em lote com ficha técnica e estoque de produto pronto para marmitas congeladas e fit. Para etiqueta com validade, uma balança etiquetadora quando a linha de congelados começar.

### Eventos (fase 3)

Locação do espaço e pacotes de alimentação para eventos. O sistema precisa emitir NF-e para empresa e ter pré-venda/comanda de evento. Avaliar quando a fase chegar; não deve pesar na escolha agora.

## 3. Requisitos obrigatórios

| Requisito | Por quê |
|---|---|
| Autopesagem pelo cliente, com balanças Toledo, Filizola ou Elgin | Base do buffet |
| Totem de checkout que lê comanda de buffet | Autopagamento |
| Totem de pedido com senha e tela de cozinha | Café externo |
| NFC-e e NF-e | Obrigatório |
| TEF/SmartPOS e Pix integrados | Sem redigitar valor |
| Funcionar offline | O almoço não pode parar |
| iFood, 99Food, Keeta e delivery próprio | Fase 2 |
| Ficha técnica, CMV, estoque, produção em lote | Margem e marmitas |
| Convênio/crédito para empresas | Público da Aldeia e do Centro Cívico |
| Sem fidelidade longa e com exportação de dados | Liberdade para trocar |

## 4. Comparativo

| | **Sischef** | **Saipos** | **Cloudfy** | Consumer | Colibri / TOTVS / Teknisa |
|---|---|---|---|---|---|
| Autopesagem pelo cliente | Sim | Sim (módulo de peso dinâmico, à parte) | Sim | Não (balança no caixa) | Sim |
| Autopagamento de comanda | **Sim** (totem de checkout) | A confirmar | Sim | Não | Sim (TOTVS: totem com TEF) |
| Totem de pedido | Sim | Sim (Positivo Tupi) | Sim | Só no plano mais caro | Sim |
| Tela de cozinha | Sim (até 10 pontos no Enterprise) | Sim | Sim | Limitado | Sim |
| Delivery | iFood (super integradora) e outros | **50+ apps**, roteirização, WhatsApp | 26 apps e delivery próprio | iFood, 99Food, Keeta no plano mais caro | Sim |
| Financeiro | **Forte** (DRE, DFC, conciliação com IA) | Bom | Bom (DRE, Open Finance) | Básico | Forte |
| Offline | A confirmar | Contingência não cobre queda da internet do restaurante (segundo análise independente) | Sim | Sim | Colibri: sim |
| Suporte | 7 dias, remoto | Remoto; nota em queixas públicas caiu para 6,6/10 | Curitiba, seg a sex + plantão | Remoto | Depende da revenda |
| Preço publicado | Não (planos Economy, Enterprise, Premium). Capterra cita a partir de US$ 23/mês | A partir de **R$ 240,79/mês**; totem **+R$ 179,90/mês** (1º) e **+R$ 89,90** (demais) | Não | **R$ 59,90 / 179,90 / 269,90** por mês no anual; R$ 99,90 / 249,90 / 359,90 no mensal | Sob proposta |
| Atenção | NFC-e do plano Economy só para Simples Nacional (deve ser o caso da Comuna, ver frente societária) | Caro no mensal | Contato agora pode expor a mudança antes da hora | Sem autopagamento de buffet | Superdimensionados |

**Faixa esperada para um sistema completo com 2 a 3 totens: R$ 400 a R$ 900 por mês** _(estimativa a partir dos preços publicados)_, fora taxas de cartão.

## 5. Equipamentos (tudo novo ou garimpado: nada fica no ponto)

| Item | Qtde | Referência de preço | Observação |
|---|---|---|---|
| Balança com saída para PC (ex.: Toledo Prix, Elgin) | 2 | R$ 1.500 a 3.000 _(estimativa)_ | Pode vir do garimpo se tiver selo de verificação do Inmetro em dia. Verificação anual no IPEM-PR |
| Terminal de autopesagem (tela + impressora de comanda) | 2 | R$ 2.700 a 4.500 | Às vezes vem na proposta do sistema |
| Totem de checkout (saída do buffet) | 2 | R$ 4.499 (Positivo Tupi 1500, 15,6", com impressora) a R$ 9.900 (totem 21,5" Windows) | Preço de tabela/varejo |
| Totem de pedido do café | 1 | R$ 2.700 a 4.500 | Tablet de balcão (Tupi 900, 11") resolve no começo |
| PDV de caixa (PC, impressora térmica, gaveta, leitor) | 2 | R$ 3.000 a 5.000 _(estimativa)_ | Um no buffet, um no café. PC e gaveta podem vir do garimpo |
| Tela de cozinha | 2 | R$ 1.000 a 2.000 _(estimativa)_ | Tablet ou monitor |
| Maquininhas SmartPOS | 2 a 3 | Comodato da adquirente | Negociar taxa; Pix no totem reduz custo |
| Certificado digital A1 | 1 | ~R$ 200/ano _(estimativa)_ | No CNPJ novo |
| Comandas reutilizáveis | 200 a 300 | R$ 2 a 5 _(estimativa)_ | |

**CAPEX de sistemas: R$ 25 mil a R$ 45 mil** _(estimativa)_. A Saipos cita R$ 15 a 40 mil só para a estrutura de self-checkout de restaurante por quilo. Totem usado é arriscado (garantia, compatibilidade com o sistema); balança, PC e gaveta usados são razoáveis.

Esse valor e a mensalidade entram no CAPEX e no custo fixo do plano financeiro.

## 6. Riscos e prazos

**NFC-e e CNPJ (crítico).** A empresa nova só será aberta depois do encerramento do contrato com a Oca. Para emitir nota é preciso CNPJ ativo, inscrição estadual no PR, certificado A1 e CSC da Sefaz-PR, e isso cai no meio das festas. Se o soft opening for em 18/01, o contador precisa protocolar tudo no primeiro dia útil possível. O sistema pode ser configurado antes (cadastro, cardápio, preços, balanças em teste) e só ligar a emissão quando a inscrição sair. Se a inscrição atrasar, o soft opening precisa atrasar junto: vender sem nota não é opção.

**Sigilo com os sócios atuais.** Até o distrato com a Oca, não falar com o Cloudfy em nome do restaurante atual nem pedir exportação de dados. O Cloudfy pode ser abordado como cliente novo, sem citar o ponto. Os dados de hoje (cardápio, preços, vendas por dia, ticket médio) devem vir pelo Ricardinho, com o que ele já usa no trabalho, e a cessão desses dados pode entrar no distrato.

**Contrato.** Negociar e escolher em dezembro; assinar no CNPJ novo. Pedir período de teste e cláusula de saída sem multa nos primeiros meses.

## 7. Perguntas para cada demonstração

1. Rodar o roteiro da seção 1 ao vivo, mais a venda de um item de mercearia por código de barras.
2. Preço mensal com: 2 caixas, 2 autopesagens, 2 totens de checkout, 1 totem de pedido, 2 telas de cozinha, delivery (apps + próprio), NFC-e, financeiro e convênio.
3. Custo de implantação e treinamento. Conseguem instalar entre 04 e 08/01?
4. Hardware: vendem, alugam ou indicam? Quais balanças e totens são homologados?
5. Quais adquirentes/TEF? O totem aceita Pix e aproximação sem atendente?
6. O que funciona sem internet: autopesagem, autopagamento e NFC-e em contingência?
7. Suporte no horário de almoço: canal e tempo de resposta. Tem alguém em Curitiba?
8. Fidelidade, reajuste anual e exportação de dados na saída.
9. Dá para configurar tudo antes da inscrição estadual sair?

## 8. Próximos passos

| Quando | O quê | Quem |
|---|---|---|
| Esta semana | Na reunião com o Ricardinho: o que funciona e o que não funciona no Cloudfy, quanto pagam, volume de almoços e cafés por dia, picos de fila | Ricardo |
| 09 a 13/12 | Demos de Cloudfy (como cliente novo) e Sischef com o roteiro acima; Ricardinho junto | Ricardo e Ricardinho |
| Até 19/12 | Escolher o sistema e negociar | Sócios |
| Logo após o encerramento com a Oca | Abrir CNPJ, pedir inscrição estadual e certificado A1 | Contador |
| 04 a 08/01 | Instalar PDV, balanças, totens e telas | Fornecedor |
| 11 a 16/01 | Teste completo e treinamento do time | Time |

## Fontes

- Sischef: [self-service](https://sischef.com/sistema-para-restaurante-self-service/), [Capterra](https://www.capterra.com/p/205224/Sischef/)
- Saipos: [planos e preços](https://saipos.com/planos-e-precos), [totem](https://saipos.com/sistema/totem-de-autoatendimento), [self-service](https://saipos.com/sistema/restaurante-self-service), [self checkout](https://saipos.com/sistema/restaurante/self-checkout-restaurante)
- Cloudfy: [produtos](https://www.cloudfy.net.br/produtos-e-solucoes.html), [autopesagem](https://www.cloudfy.net.br/produtos/balanca-pesagem-automatica.html), [FAQ](https://www.cloudfy.net.br/faq.html)
- Consumer: [self-service com balança](https://consumer.com.br/sistema-self-service)
- Comparativos independentes: [Hackceleration, 5 PDVs para restaurante](https://hackceleration.com/pt/labs/melhor/pdv-para-restaurante), [Nação Digital, 8 sistemas com preços](https://nacao.digital/blog/sistema-para-restaurante/), [Takeat](https://takeat.app/blog/sistemas-para-restaurante-comparativo)
- Teknisa: [self-service](https://www.teknisa.com/en/?p=89384)
- Hardware: [totem 21" na KaBuM!](https://www.kabum.com.br/produto/999288/totem-21-kiosk-i3-8-8gb-ssd-256-wifi-scan-e-impressora-megaview), [PDV Smart sobre self checkout](https://pdvsmart.site/blog/self-checkout-autoatendimento-brasil)
