# Sistemas: PDV, autoatendimento, balança, delivery e fiscal

_Versão 1, 05/12/2026. Pesquisa feita em sites públicos dos fornecedores. Nenhum preço aqui foi cotado formalmente: são preços de tabela publicados ou estimativas, e estão marcados como tal._

## 1. Recomendação em uma frase

**Manter o Cloudfy na reabertura (contrato novo, no CNPJ novo, com os módulos de autopesagem e totem de autopagamento), usar Saipos e Consumer como referência de preço na negociação, e reavaliar a troca de sistema só depois de 6 meses de operação.**

Por quê:

- O sistema que o restaurante usa hoje (o Ricardo chamou de "Cloudify") é quase certamente o **Cloudfy**, uma empresa de Curitiba (R. Marechal Deodoro, 869, Centro). _A confirmar com o Ricardinho._
- O Cloudfy já tem **tudo o que a Comuna quer** para o buffet, o café e a dark kitchen: autopesagem pelo cliente, self-checkout (o cliente lê a comanda e paga sozinho), totem de pedido com senha, KDS, integração com 26 apps de delivery (iFood, 99Food, Rappi, Keeta…), delivery próprio, NFC-e, TEF, Pix, ficha técnica/CMV, produção em lote e financeiro com DRE. Funciona offline.
- A janela é curta: ponto entregue em 16 ou 18/12, soft opening previsto em 18/01. Trocar de sistema nesse intervalo significa recadastrar produtos e preços, reintegrar balanças e retreinar o time ao mesmo tempo em que a cozinha é remontada. O Ricardinho e quem fica do time já conhecem o Cloudfy.
- Suporte local em Curitiba pesa muito para balança e totem, que são as peças que mais dão problema.

O que poderia mudar essa recomendação: proposta do Cloudfy muito acima do mercado (referência abaixo), contrato com fidelidade longa, ou relato ruim do Ricardinho sobre suporte e estabilidade.

## 2. Como a operação ficaria no sistema

### Buffet a quilo com autopagamento (almoço)

1. Cliente monta o prato no buffet.
2. **Autopesagem**: o próprio cliente pesa o prato no terminal de balança. O sistema desconta a tara, calcula o valor com o preço do quilo do momento e lança numa comanda (cartão/comanda reutilizável com código, ou um comprovante impresso com QR). O terminal impede pesar o mesmo prato duas vezes.
3. Bebidas, sobremesas e café entram **na mesma comanda** (lançadas no balcão ou pelo atendente).
4. **Saída**: o cliente lê a comanda no **totem de self-checkout**, paga com Pix ou cartão por aproximação, e a NFC-e sai na hora.
5. Um **caixa humano** fica aberto para quem prefere, para dinheiro, para convênio de empresa e para resolver exceções.

Controle de evasão (o ponto fraco de qualquer autopagamento em buffet):

- Comanda obrigatória e numerada; perda de comanda cobrada pelo valor máximo (regra comum em restaurante por quilo, deixar visível na entrada).
- Nas primeiras semanas, um anfitrião na saída ajudando no totem. Isso também acelera a adoção.
- Relatório diário de comandas abertas e não pagas no fechamento.

### Café na área externa (servindo a praça)

- **Totem de pedido** (o cliente escolhe, paga e recebe senha) + PDV de balcão com maquininha.
- Pedidos caem num **KDS** (tela) na bancada do café; chamada por senha.
- Opcional depois: pedido por QR Code na mesa da praça, que o Cloudfy também tem.

### Dark kitchen e marmitas (fase 2)

- Pedidos do iFood, 99Food, Keeta e delivery próprio caem numa tela só, com **KDS separado** do salão.
- **Cardápio por canal** (preço do app diferente do balcão, para absorver a comissão).
- **Produção em lote** com ficha técnica para marmitas congeladas e fit: dá baixa nos insumos e controla o estoque de produto pronto. Para etiqueta com validade e tabela nutricional vale uma balança etiquetadora (avaliar quando a linha de congelados começar).

## 3. Requisitos que qualquer sistema precisa cumprir

| Requisito | Por quê |
|---|---|
| Integração com balança (Toledo, Filizola, Elgin) e autopesagem pelo cliente | Base do buffet |
| Totem de self-checkout que lê comanda | Autopagamento pedido pelo Ricardo |
| Totem de pedido com senha + KDS | Café externo |
| NFC-e (certificado A1 + CSC da Sefaz-PR) | Obrigatório no varejo no PR |
| TEF/SmartPOS e Pix integrados | Sem redigitar valor, sem erro de caixa |
| Integração iFood/99Food/Keeta e delivery próprio | Dark kitchen e marmitas |
| Ficha técnica, CMV e estoque | Margem do buffet e dos novos pratos |
| Funcionar offline | Buffet não pode parar se a internet cair |
| Convênio/crédito para empresas | Público da Aldeia e do Centro Cívico |
| Exportação de dados e contrato sem fidelidade longa | Liberdade de trocar depois |

## 4. Comparativo de fornecedores

| | **Cloudfy** (atual) | **Saipos** | **Consumer** | **Sischef** | **Teknisa** |
|---|---|---|---|---|---|
| Sede / suporte | Curitiba | Nacional (remoto) | Nacional (remoto) | Nacional (remoto) | Nacional, foco em grandes redes |
| Autopesagem pelo cliente | Sim (Toledo, Elgin) | Sim ("leitura de peso dinâmico", módulo à parte) | Sim, balança no caixa | Sim | Sim |
| Self-checkout por comanda | Sim | Não confirmado para por quilo | Não detalhado | Sim (totem de checkout) | Sim |
| Totem de pedido | Sim | Sim | Só no plano mais caro | Sim | Sim |
| KDS | Sim | Sim | Não detalhado | Sim | Sim |
| Delivery (apps + próprio) | 26 apps + delivery próprio | 50+ apps + site próprio | iFood só no plano mais caro | Integradora recomendada pelo iFood | Sim |
| NFC-e | Sim | Sim | Sim | Sim | Sim |
| Offline | Sim | Não informado | Sim | Não informado | Não informado |
| **Preço publicado** | Não publica (sob proposta) | A partir de **R$ 240,79/mês**; totem **+R$ 179,90/mês** (1º) e **+R$ 89,90** (demais) | **R$ 59,90 / R$ 179,90 / R$ 269,90 por mês** (totem e iFood só no de R$ 269,90) | A partir de **US$ 23/mês** no plano básico (Capterra); demais sob consulta | Sob proposta (porte enterprise) |
| Leitura | **Melhor encaixe e menor risco de transição** | Forte em delivery; bom benchmark de preço | Barato; bom para comparar | Alternativa sólida para self-service | Superdimensionado para uma loja |

Faixa de referência para negociar com o Cloudfy: **R$ 300 a R$ 700 por mês** para sistema completo com 1 a 2 totens, a partir dos preços publicados de Saipos e Consumer. _Estimativa._

## 5. Equipamentos e custo estimado

| Item | Qtde | Preço unitário de referência | Observação |
|---|---|---|---|
| Balança de checkout com saída para PDV (ex.: Toledo Prix, Elgin) | 2 | R$ 1.500 a 3.000 _(estimativa)_ | Verificar se as balanças atuais ficam com o ponto. Balança comercial precisa de verificação anual do Inmetro/IPEM-PR |
| Terminal de autopesagem (tela + impressora de comanda) | 2 | Incluído na proposta do sistema ou R$ 2.700 a 4.500 | Pode usar o mesmo hardware de totem |
| Totem de self-checkout (saída do buffet) | 2 | R$ 4.499 (Positivo Tupi 1500 15,6" com impressora) a R$ 9.900 (totem 21,5" Windows) | Preços de tabela/varejo encontrados |
| Totem de pedido do café | 1 | R$ 2.700 a 4.500 | Tablet de balcão (Tupi 900, 11") já resolve no começo |
| PDV de caixa (computador, impressora térmica, gaveta, leitor) | 2 | R$ 3.000 a 5.000 _(estimativa)_ | Um no buffet, um no café |
| KDS (tela na cozinha e no café) | 2 | R$ 1.000 a 2.000 _(estimativa)_ | Tablet ou monitor |
| Maquininhas SmartPOS | 2 a 3 | Comodato da adquirente | Negociar taxa (MDR); Pix no totem reduz custo |
| Certificado digital A1 | 1 | ~R$ 200/ano _(estimativa)_ | Emitido no CNPJ novo |
| Comandas reutilizáveis | 200 a 300 | R$ 2 a 5 _(estimativa)_ | |

**CAPEX estimado de sistemas: R$ 20 mil a R$ 40 mil**, ou bem menos se os totens e balanças atuais ficarem com o ponto. A Saipos cita R$ 15 a 40 mil para uma estrutura de self-checkout em restaurante por quilo, o que bate com essa faixa.
**Custo mensal estimado: R$ 300 a R$ 1.000** (sistema + totens + módulos), fora as taxas de cartão.

Isso deve entrar no CAPEX e no custo fixo do plano financeiro.

## 6. Atenção: dependência crítica

A NFC-e só pode ser emitida com o **CNPJ novo ativo, inscrição estadual no PR, certificado A1 e CSC da Sefaz-PR**. Se a estrutura societária e a abertura da empresa atrasarem, o restaurante não consegue faturar no soft opening. Essa data precisa ser casada com a frente societária e com o contador.

Outro ponto: o cadastro de produtos e o histórico de vendas no Cloudfy pertencem à empresa atual. Vale pedir a exportação (cardápio, preços, fichas técnicas, ticket médio e vendas por dia) antes da entrega do ponto. Esses dados também alimentam o plano financeiro.

## 7. Perguntas para a reunião com o Cloudfy (e para as cotações de comparação)

1. Quais módulos o restaurante usa hoje e quanto paga? Há multa de rescisão no contrato atual?
2. Dá para migrar cadastro e histórico para o CNPJ novo sem recadastrar?
3. Preço mensal com: PDV (2 caixas), autopesagem (2 balanças), self-checkout (2 totens), totem do café, KDS (2), integração iFood/99Food/Keeta, delivery próprio, NFC-e, financeiro.
4. Custo de implantação e treinamento. Prazo para instalar até 08/01/2027.
5. Hardware: vendem, alugam ou indicam? Funciona com as balanças e totens que já estão no ponto?
6. Self-checkout aceita Pix e aproximação sem atendente? Qual adquirente/TEF?
7. Como funciona no offline o autopagamento e a NFC-e (contingência)?
8. Suporte: horário, tempo de resposta no almoço, atendimento presencial em Curitiba?
9. Fidelidade, reajuste e exportação de dados se sairmos.

## 8. Próximos passos

| Quando | O quê | Quem |
|---|---|---|
| Até 09/12 | Confirmar com o Ricardinho que o sistema é o Cloudfy, módulos, custo atual, o que funciona mal e quais equipamentos ficam no ponto | Ricardo |
| Até 12/12 | Reunião e proposta do Cloudfy (WhatsApp comercial: (41) 9277-0152); pedir demonstração e preço de Saipos e Consumer para comparar | Ricardo / Claude prepara o roteiro |
| Até 16/12 | Pedir exportação dos dados do sistema atual antes da entrega do ponto | Ricardo |
| Até 19/12 | Decidir o fornecedor e assinar | Sócios |
| 04 a 08/01 | Instalação de PDV, balanças, totens e KDS (já previsto no cronograma) | Fornecedor |
| 11 a 16/01 | Teste completo: pesagem, autopagamento, NFC-e, delivery; treinamento do time | Time |

## Fontes

- Cloudfy: [produtos e soluções](https://www.cloudfy.net.br/produtos-e-solucoes.html), [balança de autopesagem](https://www.cloudfy.net.br/produtos/balanca-pesagem-automatica.html), [FAQ](https://www.cloudfy.net.br/faq.html)
- Saipos: [planos e preços](https://saipos.com/planos-e-precos), [totem de autoatendimento](https://saipos.com/sistema/totem-de-autoatendimento), [self-service](https://saipos.com/sistema/restaurante-self-service), [self checkout em restaurante](https://saipos.com/sistema/restaurante/self-checkout-restaurante)
- Consumer: [sistema self-service com balança](https://consumer.com.br/sistema-self-service)
- Sischef: [self-service](https://sischef.com/sistema-para-restaurante-self-service/), [Capterra](https://www.capterra.com/p/205224/Sischef/)
- Teknisa: [self-service](https://www.teknisa.com/en/?p=89384)
- Hardware: [totem 21" Megaview na KaBuM!](https://www.kabum.com.br/produto/999288/totem-21-kiosk-i3-8-8gb-ssd-256-wifi-scan-e-impressora-megaview), [self checkout no Brasil (PDV Smart)](https://pdvsmart.site/blog/self-checkout-autoatendimento-brasil)
