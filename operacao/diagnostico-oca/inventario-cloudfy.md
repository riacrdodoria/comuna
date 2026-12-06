# Inventário do Cloudfy da Oca

Varredura feita em 05 e 06/12/2026 com o login de administrador do Ricardinho. Só leitura: nada foi alterado, apagado, exportado para terceiros ou enviado pelo sistema. Os relatórios foram lidos dentro do próprio Cloudfy, sem baixar arquivos.

**Resposta curta:** tudo o que tem valor para a Comuna e que pode ser guardado sem dados pessoais já está no repositório. O que ficou de fora foi deixado de propósito (dados pessoais ou telas de ação) ou porque o módulo está vazio.

## O que existe e o que foi salvo

| Área do Cloudfy | O que tem | O que foi salvo | Onde |
|---|---|---|---|
| Vendas por período | Faturamento, cupons e tíquete por dia e por mês, desde jun/2024 | Série mensal completa e série semanal | `auditoria/dados/faturamento_longo.csv`, `mensal.csv`, `semanal.csv` |
| Vendas anuais | Totais por mês e quilos de buffet (2024 a 2026) | Incluído na série mensal | `auditoria/dados/faturamento_longo.csv` |
| Vendas por horário e dia da semana | Clientes e R$ por hora | Comparativo 2025 x 2026 | `auditoria/dados/horario.csv` |
| Curva ABC (máx. 120 dias por consulta) | Produtos e grupos por valor | 6 janelas de 120 dias por grupo, top 20 itens de ago–nov/26, categorias e teste do prato | `grupos_janelas.csv`, `curva_abc_ago_nov26.csv`, `categorias.csv`, `mounjaro.csv` |
| Fechamento de caixa (por operador e por data/forma) | Pagamentos por forma, suprimentos, sangrias, valor informado x calculado | % por forma de pagamento em 6 janelas; caixa mensal de mar–jun/26 (vendas, estornos, pagamentos) | `pagamentos.csv`, `caixa.csv` |
| Estornos | Item, hora, comanda, justificativa | Agregado mensal (quantidade, valor, autoautorizados, horário) | `estornos.csv` |
| Pagamento de conta | Consumo de funcionários | Só o total (74 lançamentos pequenos); sem nomes | citado no relatório |
| Compras (NF-e de entrada) | Notas de fornecedores lançadas | Total mensal jan/25–abr/26 | `compras_lancadas.csv` |
| Cadastro de produtos | 403 produtos ativos, preços e grupos | Cardápio com preços | `cardapio-precos-oca.csv` |
| Cadastro de serviços | 75 eventos e coffee breaks com preço | Contagem e soma (R$ 111 mil), sem os clientes | `diagnostico-oca-cloudfy.md` |
| Fornecedores | 47 fornecedores PJ | Só a contagem e os tipos de insumo | `diagnostico-oca-cloudfy.md` |
| Formas de pagamento e adquirentes | Dinheiro, débito, crédito, PIX CHAVE (tipo "Cheque"), VOUCHER (tipo "Outros"); Getnet e PagSeguro, sem integração | Configuração descrita | `auditoria/auditoria-queda-faturamento.md` |
| Painel / monitor da empresa | Alertas (certificado vencido, custos não cadastrados) | Alertas descritos | `diagnostico-oca-cloudfy.md` |

Os números calculados a partir disso (ponte da queda, linha do tempo, índices de preço, contexto de mercado) estão em `auditoria/dados/` e no painel https://claude.ai/artifact/WnarmAFTkKGbJHPkPDYnhM.

## O que ficou de fora e por quê

**Dados pessoais (de propósito):**

- Cadastro de clientes, convênios e clientes de eventos: nomes, CPF/CNPJ e contatos.
- Funcionários, usuários e registros de acesso. O login era compartilhado pela equipe, então esses registros também não identificariam quem fez o quê.
- Comandas e cupons individuais: foram lidos para os agregados, mas não guardados linha a linha.

**Telas de ação (de propósito):** contas a pagar, lançamentos, ajustes de estoque, emissão de nota e configurações. Abrir essas telas cria ou altera registros, e alguns menus abrem formulários de cadastro direto.

**Módulos vazios ou sem uso (não há o que baixar):**

- Financeiro (contas a pagar e a receber): sem uso.
- Conta digital Cloudfy e PIX por QR Code: nunca ativados.
- Custos e fichas técnicas: não cadastrados, então não há CMV nem margem no sistema.
- Compras: nada lançado desde abr/2026.
- Histórico de alteração de preço: o sistema não guarda.
- Relatório de descontos: sem dados no período.
- Notas fiscais eletrônicas: o certificado digital está vencido.

## Rastros deixados

Cada relatório gerado fica marcado no Cloudfy como "Emitido por" o usuário do Ricardinho. Não houve nenhum outro registro, alteração ou envio.

## O que vale pegar enquanto o acesso existe

Nada essencial ficou pendente. Se quiserem algo além, os candidatos são: o cardápio de eventos com a descrição de cada pacote (sem os clientes), para servir de base à oferta de coffee breaks da Comuna, e a série diária completa desde jun/2024, se o modelo financeiro precisar de sazonalidade por dia.
