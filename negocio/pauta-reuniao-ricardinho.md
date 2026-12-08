# Pauta da reunião com o Ricardinho

Versão de 05/12/2026. Junta numa pauta única as perguntas de todas as frentes do projeto (modelo de negócio, sociedade, sistemas, time, licenças, compras e financeiro), incluindo a lista `plano/perguntas-para-ricardinho.md` da frente financeira (PR #8), que fica coberta por esta pauta. Leve impressa ou no celular e marque as respostas.

**Objetivo da reunião:** sair com os números de como o restaurante funciona hoje (para calibrar o plano financeiro), com o inventário do time e dos equipamentos, e com o alinhamento sobre a sociedade e sobre como sair da Oca sem herdar o passivo dela.

**Como usar:** os blocos estão em ordem de prioridade. Se o tempo for curto, cubra os blocos 1 a 4 e peça o resto por escrito (planilhas, extratos, fotos das contas). Os itens marcados com 📎 são documentos para ele mandar depois.

---

## O que já sabemos (não precisa perguntar)

- A Oca opera café e almoço em buffet, **de segunda a sexta, das 7h às 18h**. Não abre à noite nem no fim de semana.
- **Cozinha e buffet não ficam no ponto.** Boa parte terá de ser reposta (garimpo de usados em andamento).
- A cessão do espaço hoje é **só o repasse do aluguel**: R$ 15 mil de aluguel, cerca de R$ 24 a 25 mil com IPTU e demais encargos. O Dr. Alberto está renegociando o contrato com o proprietário e a imobiliária.
- A **Aldeia está no lucro real**, com faturamento de cerca de R$ 4,5 milhões.
- O CNPJ novo só será aberto **depois de 18/12**, para não coincidir com a Oca em funcionamento.
- No Google, a Oca tem nota 4,2 (116 avaliações). Elogios à comida, ao buffet e à chef; críticas ao atendimento e a um evento de Dia dos Namorados.

## ⚠️ Antes de tudo: sigilo e sucessão

Os outros dois sócios da Oca **ainda não sabem** que o Ricardinho vai assumir a operação. Isso afeta várias tarefas que as frentes previram para esta semana:

- A frente de licenças pediu documentos da Oca (alvará, licença sanitária, laudos de gás e de incêndio) até 09/12.
- A frente de compras pediu para perguntar aos donos atuais o que fica no ponto.
- A frente de sistemas pediu a exportação dos dados do sistema atual antes da entrega.

**Combinar com o Ricardinho:** o que ele consegue levantar sozinho, sem expor o projeto, e o que espera até a conversa com os sócios da Oca. E definir **quando e como** essa conversa acontece, de preferência depois de alinhar com o Dr. Alberto.

---

## O que o sistema da Oca já respondeu

A leitura do Cloudfy (diagnóstico e auditoria no PR #9, em `operacao/diagnostico-oca/`) já responde boa parte do bloco 1. Não precisa perguntar de novo, só confirmar se algo parecer estranho:

- Faturamento médio de **R$ 79 mil por mês** nos últimos 12 meses (R$ 1,31 milhão em 2025). Jan a nov/26 caiu **29%** contra 2025, e a queda é de clientes (de 157 para cerca de 120 cupons por dia útil), não de tíquete (R$ 35,40).
- Almoço = 88% do faturamento. Buffet a R$ 88,90/kg no cadastro e livre a R$ 46,90. Café da manhã e da tarde somam cerca de 12%.
- Delivery irrelevante; cerca de 120 marmitas por mês; dois convênios de marmita.
- 75 eventos e coffee breaks cadastrados (R$ 111 mil), cobrados fora do caixa. A Aldeia é cliente recorrente.
- Compras lançadas eram 26% do faturamento em 2025, e nada foi lançado depois de abr/26. Custos não estão cadastrados, então não há CMV confiável no sistema.

## Bloco 1A. Pontos que os dados levantaram (prioridade)

Estes são os pontos mais importantes da reunião. **Como abordar:** são perguntas para entender, não acusações. Há explicações inocentes possíveis para quase tudo (comandas de convênio acertadas por fora, testes, erro de balança, falha de integração). O Ricardo informou que todos os funcionários usavam o mesmo login do gerente no sistema, então o nome do usuário nos registros não identifica quem fez cada operação. Ouvir a explicação primeiro e, se for o caso, confirmar depois com extratos.

**Estornos de abril a junho de 2026** — ✅ *já confirmado pelo Ricardinho (08/12): foi consumo que entrou mas ficou com a comanda aberta e foi zerado na manhã seguinte; o dinheiro entrou. Contamos como venda real (queda do ano ~23,5%). Não precisa reabrir, só confirmar os extratos.*
1. Entre 09/04 e 19/06/2026, cerca de 3 mil itens (por volta de R$ 70 mil) foram estornados nas comandas 1 e 2, quase todos entre 6h e 8h, antes de abrir, em lotes no mesmo minuto, com justificativa "ERR". O que eram as comandas 1 e 2 e o que aconteceu nesse período?
2. ~~Esses itens foram consumidos e pagos de outra forma?~~ **Confirmado: sim.**
3. De onde vieram as duas entradas grandes em dinheiro sem venda no dia: R$ 14,9 mil em 29/04 e R$ 22,2 mil em 11/05?
4. Por que há dias abertos quase zerados (20/04, 30/04 e 08/05)?
5. 📎 Se possível, extratos das maquininhas e do banco (incluindo PIX) de março a junho de 2026, para fechar a conta.

**PIX e caixa**
6. O PIX aparece zerado no sistema o tempo todo. Como o PIX é recebido, em qual conta (CNPJ da Oca, pessoa física, outra empresa) e como era lançado ("Outros", "Cheque" ou fora do sistema)?
7. Por que o fechamento de caixa não era conferido no sistema (cartões informados como zero e dinheiro informado diferente do calculado)?
8. Todos usavam um único login. Quantas pessoas operavam o caixa e quem fazia estornos e o fechamento?
9. Desde quando o certificado digital está vencido? A Oca está emitindo nota fiscal?

**Queda de clientes e do café**
10. Em out a nov/2025 o restaurante caiu de cerca de 160 para 130 clientes por dia útil, sem mudança de preço. ✅ *A Bruna (coworking) levantou que coincide com saídas de empresas grandes do prédio: My Side (set/25), Uber e Frenet (out/25), depois Alfama (convênio de marmita) e Finfix (mai/26).* **Confirmar com ele/Bruna:** quantas pessoas cada empresa tinha e se almoçavam/tomavam café na Oca, e se há contratos novos entrando que devolvam esse público.
11. No mesmo período o café despencou (de cerca de 47 para 27 cafés por dia, e 15 em mai/26), junto com salgados e doces, e a tarde perdeu mais da metade dos clientes. O que aconteceu com o café: barista saiu, máquina quebrou, mudou o fornecedor, mudou o horário?
    - 📎 **Hipótese do próprio Ricardinho (08/12):** parte das vendas de café é cobrada só na maquininha, sem lançar no PDV — então o café "registrado" pode estar abaixo do real. **Checar na reunião:** cruzar o total de maquininha/PIX do período com a venda de café lançada no sistema, para medir quanto do café ficou fora do caixa.
12. Por que os sábados pararam em mai/2025? Quanto vendiam?
13. Em set/2026 houve seis dias muito fracos. Foi o feriado de 7 de setembro e a emenda, ou outra coisa?
14. Como os eventos eram cobrados (nota avulsa, boleto, transferência) e quanto renderam por mês? Por que não passavam pelo caixa?
15. Em dez/2025 houve muitos estornos à noite em eventos (chopp). O que aconteceu?

---

## Bloco 1. Como o negócio funciona hoje (números)

Isso calibra o plano financeiro, hoje montado só com premissas de mercado.

1. 📎 Faturamento mensal dos últimos 12 a 24 meses, separado em buffet, café e bebidas.
2. Quantas refeições por dia: média, dia mais forte e dia mais fraco da semana. Quais são os meses fracos (janeiro? julho?).
3. Preço do quilo hoje e quando foi o último reajuste; se há preço fixo além do quilo; peso médio do prato (relatório da balança) e tíquete médio do almoço. Qual o recorde de refeições num dia?
4. Quanto o café vende e qual o tíquete, de manhã (7h às 11h30) e à tarde (14h às 18h).
5. Qual parte do público é da Aldeia, do Centro Cívico (servidores, escritórios) e de passagem? Existe convênio com empresas ou órgãos?
5a. Qual porcentagem das refeições leva bebida, sobremesa ou café depois do almoço?
6. Vende para viagem ou por delivery hoje? Em qual aplicativo, quanto representa e em qual plano?
7. Já fez eventos, coffee breaks ou encomendas? Quanto faturou e o que deu errado no Dia dos Namorados?
8. Quais pratos vendem mais, quais dão mais sobra, quanto se joga fora por dia e o que é feito com a sobra?
8a. Como é o buffet hoje: quantas cubas, saladas, proteínas e sobremesas por dia? Tem ficha técnica? Quem define o cardápio?
8b. Como funciona o caixa no pico (balança, comanda, caixa), quanto tempo de fila e onde está o gargalo (cozinha, reposição, caixa, mesas)?
9. Quais são os itens mais rentáveis do café (cappuccino, bolos e banoffee aparecem como destaques no Google)?

## Bloco 2. Custos

1. 📎 CMV mensal ou gasto mensal com fornecedores; principais fornecedores e condições de pagamento. Quais continuariam atendendo a Comuna?
2. 📎 Folha: funções, quantidade de pessoas e salários; vale-transporte, vale-alimentação, convenção coletiva que aplicam.
3. 📎 Contas de energia, gás e água dos últimos 3 meses. O gás é GLP (botijão ou central) ou gás natural?
4. Taxas de cartão, adquirente, vouchers (VR, Alelo etc.) e quanto cada um representa.
5. Regime tributário da Oca e alíquota efetiva que paga hoje.
6. Mensalidade dos sistemas (PDV, balança, financeiro) e de outros serviços (contador, dedetização, manutenção, limpeza de coifa, uniformes, internet, música, seguros).
7. Quanto investe em marketing e onde (Instagram, Google, iFood)?
8. Como é feito o controle de estoque e as compras (quem, quando, com que ferramenta)?

## Bloco 3. Time

1. Preencher juntos a tabela de quem fica: **nome, função, tempo de casa, desempenho (1 a 5), assiduidade (1 a 5), fica?, função na Comuna**.
2. A chef (citada nas avaliações) continua? Se não, ele tem indicação de chef?
3. Como está a escala hoje: quantas pessoas por turno, quem abre às 7h e quem fecha às 18h.
3a. Rotatividade: quantas pessoas saíram no último ano e por quê? Quais funções faltam ou estão sobrecarregadas?
4. Limpeza é própria ou terceirizada? Faz sentido compartilhar com a Aldeia?
5. O que ele acha de abrir aos sábados na fase 1 (a proposta é não abrir).
6. Abertura dele a contratar pela rede de imigrantes venezuelanos e como ele vê o treinamento de atendimento (ponto fraco nas avaliações).

## Bloco 4. Equipamentos, espaço e garimpo

1. Lista do que **sai** com a Oca e do que **fica** (mesas, cadeiras, louças, balanças, máquina de café, freezers, ar-condicionado, luminárias). A planilha de compras tem todos os itens para marcar.
2. Algo da Oca será comprado? Se sim, só itens avulsos com nota fiscal, nunca o "fundo de comércio" (risco de sucessão; confirmar com o Dr. Alberto).
3. Estado da coifa e da exaustão, das câmaras frias (se ficarem), da caixa de gordura, da rede de gás e da parte elétrica. Algum problema conhecido?
4. Onde estão os pontos de água, esgoto e elétrica na frente (para o café na praça)? Qual a capacidade elétrica e de gás disponível para a cozinha nova?
4a. Onde ficam hoje estoque seco, câmara fria, vestiário e área de funcionários?
5. Contatos dele para o garimpo: fornecedores, técnicos de refrigeração e restaurantes que estão fechando.
6. Alçada de compras: ele fecha sozinho até R$ 3 mil por item e acima disso com aval do Ricardo? (proposta da frente de compras)

## Bloco 5. Sistema

O Ricardo está aberto a trocar de sistema. Perguntas para decidir:

1. O sistema é o Cloudfy (confirmado pelos dados). Quanto paga por mês? Tem fidelidade ou multa? Por que só PDV e vendas eram usados, se o contrato tem estoque, compras, eventos e financeiro?
2. O que funciona bem e o que funciona mal (estabilidade, suporte no horário do almoço, balança, relatórios)?
3. Balanças e equipamentos do sistema são da Oca, alugados ou do fornecedor?
4. Os dados (cadastro de produtos, preços, histórico de vendas) podem ser exportados? Só pedir quando a conversa com os sócios da Oca já tiver acontecido.
5. O que ele acha dos totens de autopagamento no buffet e no café?

## Bloco 6. Licenças e documentos da Oca

Só pedir quando o sigilo permitir. Saber se existem e onde estão:

1. 📎 Alvará de funcionamento (CNAEs e área licenciada) e licença sanitária, com o último termo de inspeção.
2. 📎 Certificado dos Bombeiros da empresa e do prédio, e o projeto de prevenção aprovado.
3. 📎 ART do gás e laudo de estanqueidade; laudos de extintores, iluminação de emergência e exaustão.
4. 📎 Manual de Boas Práticas e POPs (base para o da Comuna).
5. Comprovantes de limpeza da caixa de gordura e da caixa d'água; contrato de dedetização.
6. Quando a Oca vai dar baixa no alvará e nas licenças.
7. Existe alguma notificação ou pendência com a Vigilância, os Bombeiros ou a Prefeitura?

## Bloco 7. Sociedade e o papel dele

Alinhar expectativas antes de levar ao Dr. Alberto:

1. **Qual era o vínculo dele com a Oca:** empregado, administrador nomeado ou sócio? (Isso pesa muito no risco de sucessão.)
2. Ele entende e concorda com o desenho: CNPJ no nome dele, Aldeia como investidora por mútuo conversível e prestadora de apoio administrativo, 50/50 depois do repagamento?
3. Como ele imagina o repagamento: percentual do caixa livre por mês? Em quanto tempo?
4. Pró-labore: a partir de quando e de quanto ele precisa para viver? O que ele faz enquanto não recebe?
5. Dedicação: integral e exclusiva? Tem outros negócios?
6. Ele aceita as proteções para a Aldeia (opção de compra das cotas, penhor das cotas, não concorrência) se tiver contrapartidas justas (preço justo na saída, prazo mínimo)?
7. Que decisões ele quer tomar sozinho e quais precisam do aval da Aldeia?

## Bloco 8. Saída da Oca sem sucessão

**Já respondido pelo Ricardo (05/12):**
- A Oca **tem dívida trabalhista**. O risco de sucessão é real, e a estratégia precisa ser fechada com o Dr. Alberto antes da reabertura.
- O distrato entre Oca e Aldeia será assinado pelas duas partes. A Oca está há menos de 4 anos no ponto e não tem direito ao ponto.
- A expectativa é que a Oca demita e pague a rescisão completa de todos, inclusive de quem for recontratado.
- Todos os fornecedores serão rescindidos e recontratados no CNPJ novo.
- O perfil da Oca no Google e no Instagram não será herdado; provavelmente será encerrado.

**Ainda levantar com o Ricardinho:**
1. Tamanho da dívida trabalhista e se há processos em andamento (quantos, de quem, valores). Algum desses ex-funcionários seria recontratado?
2. A Oca tem também dívidas tributárias ou com fornecedores?
3. Qual o vínculo dele com a Oca e se ele aparece como responsável em algum processo.
4. Quando as rescisões serão pagas e homologadas, e qual intervalo antes da readmissão pela Comuna (definir com o Dr. Alberto).
5. Quem encerra os perfis digitais da Oca e quando, para não coincidir com o lançamento da Comuna.

## Bloco 9. O futuro, na visão dele

1. O que ele mudaria primeiro se pudesse?
2. Café na praça, marmitas, marmitas fit, congeladas, dark kitchen: qual ele acha que vende mais rápido aqui?
3. Eventos à noite e no fim de semana: ele quer operar? Com qual equipe? O condomínio e o proprietário permitem?
4. Novos pratos: o que os clientes pedem e a Oca não oferece?
5. Já fez marmitas, congelados ou fit? Tem receitas e demanda conhecida?
6. Quais metas ele considera realistas para os 6 primeiros meses?

---

## O que precisa sair decidido da reunião

- [ ] Data e forma da conversa com os sócios da Oca.
- [ ] Lista de quem do time fica.
- [ ] Lista do que sai e do que fica no ponto.
- [ ] Explicação dos estornos de abr–jun/26 e do PIX, e se ele consegue os extratos do período.
- [ ] Prazo para ele mandar os números dos blocos 1 e 2.
- [ ] Concordância dele com o desenho societário, para levar ao Dr. Alberto.
- [ ] Data da vistoria na entrega do ponto (16 ou 18/12) e quem participa.

## De onde vieram estas perguntas

| Frente | Documento |
|---|---|
| Modelo de negócio | [modelo-de-negocio-e-evolucao.md](modelo-de-negocio-e-evolucao.md) (PR #1) |
| Sociedade | `societario/estrutura-societaria.md` (PR #2) |
| Sistemas | `operacao/sistemas/pdv-e-autoatendimento.md` (PR #3) |
| Time | `operacao/time/README.md` (PR #5) |
| Licenças | `juridico/licencas-curitiba.md` (PR #6) |
| Compras e garimpo | `operacao/compras/README.md` (PR #7) |
| Financeiro | `financeiro/README.md` (PR #8) |
| Diagnóstico e auditoria da Oca | `operacao/diagnostico-oca/` (PR #9) |
