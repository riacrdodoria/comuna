"""Gera financeiro/modelo-financeiro-comuna.xlsx (modelo com fórmulas)."""
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.comments import Comment
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.chart import BarChart, LineChart, Reference

OUT = sys.argv[1]
F = "Arial"
BLUE = Font(name=F, color="0000FF")
BLACK = Font(name=F)
GREEN = Font(name=F, color="008000")
BOLD = Font(name=F, bold=True)
TITLE = Font(name=F, bold=True, size=14)
HDR = Font(name=F, bold=True, color="FFFFFF")
HFILL = PatternFill("solid", fgColor="5B6B3A")  # oliva
SFILL = PatternFill("solid", fgColor="EFE8D8")  # creme
YFILL = PatternFill("solid", fgColor="FFFF00")
TOP = Border(top=Side(style="thin"))
BRL = 'R$ #,##0;(R$ #,##0);"-"'
BRL2 = 'R$ #,##0.00;(R$ #,##0.00);"-"'
NUM = '#,##0;(#,##0);"-"'
NUM2 = '#,##0.00;(#,##0.00);"-"'
PCT = '0.0%;(0.0%);"-"'

wb = Workbook()

def setw(ws, widths):
    for col, w in widths.items():
        ws.column_dimensions[col].width = w

def hdr_row(ws, r, values, c0=1):
    for i, v in enumerate(values):
        c = ws.cell(r, c0 + i, v)
        c.font = HDR; c.fill = HFILL
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)

def section(ws, r, text, ncols):
    for c in range(1, ncols + 1):
        ws.cell(r, c).fill = SFILL
    ws.cell(r, 1, text).font = BOLD

# =====================================================================
# PREMISSAS
# =====================================================================
P = wb.active
P.title = "Premissas"
setw(P, {"A": 52, "B": 16, "C": 14, "D": 70})
P["A1"] = "Comuna | Cozinha Urbana — Premissas do modelo"; P["A1"].font = TITLE
P["A2"] = "Azul = entrada editável. Amarelo = premissa-chave ainda não validada (confirmar com Ricardinho/contador). Valores em R$ por mês, salvo indicação."
P["A2"].font = Font(name=F, italic=True)
A = {}  # key -> absolute ref
r = 4

def inp(key, label, value, fmt=NUM, note="", key_assump=False):
    global r
    P.cell(r, 1, label).font = BLACK
    c = P.cell(r, 2, value); c.font = BLUE; c.number_format = fmt
    if key_assump:
        c.fill = YFILL
    if note:
        P.cell(r, 4, note).font = Font(name=F, size=9, color="555555")
    A[key] = f"Premissas!$B${r}"
    r += 1

def sec(text):
    global r
    r += 1
    section(P, r, text, 4); r += 1

# Cenários
section(P, r, "Cenários", 4); r += 1
P.cell(r, 1, "Cenário ativo (afeta DRE, Fluxo de Caixa e Resumo)").font = BOLD
c = P.cell(r, 2, "Base"); c.font = BLUE; c.fill = YFILL
dv = DataValidation(type="list", formula1='"Pessimista,Base,Otimista"', allow_blank=False)
P.add_data_validation(dv); dv.add(c)
A["cen"] = f"Premissas!$B${r}"
P.cell(r, 4, "Escolha Pessimista, Base ou Otimista.").font = Font(name=F, size=9, color="555555")
r += 2
hdr_row(P, r, ["Cenário", "Fator de volume", "Ajuste de CMV (p.p.)", "Leitura"]); r += 1
scen_first = r
for name, v, a, txt in [
    ("Pessimista", 0.80, 0.02, "20% menos clientes e CMV 2 p.p. pior (desperdício, preço de insumo)"),
    ("Base", 1.00, 0.00, "Premissas como estão abaixo"),
    ("Otimista", 1.15, -0.01, "15% mais clientes e CMV 1 p.p. melhor (escala de compras)"),
]:
    P.cell(r, 1, name).font = BLACK
    c = P.cell(r, 2, v); c.font = BLUE; c.number_format = "0.00x"
    c = P.cell(r, 3, a); c.font = BLUE; c.number_format = PCT
    P.cell(r, 4, txt).font = Font(name=F, size=9, color="555555")
    r += 1
scen_last = r - 1
A["scen_names"] = f"Premissas!$A${scen_first}:$A${scen_last}"
A["scen_vol"] = f"Premissas!$B${scen_first}:$B${scen_last}"
A["scen_cmv"] = f"Premissas!$C${scen_first}:$C${scen_last}"
P.cell(r, 1, "Fator de volume do cenário ativo").font = BOLD
c = P.cell(r, 2, f"=INDEX({A['scen_vol']},MATCH({A['cen']},{A['scen_names']},0))"); c.number_format = "0.00x"
A["V"] = f"Premissas!$B${r}"; r += 1
P.cell(r, 1, "Ajuste de CMV do cenário ativo").font = BOLD
c = P.cell(r, 2, f"=INDEX({A['scen_cmv']},MATCH({A['cen']},{A['scen_names']},0))"); c.number_format = PCT
A["CA"] = f"Premissas!$B${r}"; r += 1

sec("Capacidade")
inp("lugares", "Lugares totais", 220, NUM, "Planta R02: ~220 lugares (152 internos + pátio e área externa).")

sec("Fase 1 · Buffet de almoço (por quilo)")
inp("ref_dia", "Refeições por dia útil na maturidade", 250, NUM, "ESTIMATIVA. Substituir pela média histórica da operação anterior (Ricardinho).", True)
inp("preco_kg", "Preço do quilo (R$/kg)", 89.90, BRL2, "ESTIMATIVA de mercado para buffet de padrão médio no Centro Cívico em 2026. Validar com tabela atual do restaurante.", True)
inp("peso", "Peso médio do prato (kg)", 0.48, "0.000", "Referência de mercado 0,45–0,55 kg. Validar com relatório da balança.", True)
inp("beb_attach", "% de refeições com bebida", 0.40, PCT, "Estimativa.")
inp("beb_preco", "Preço médio da bebida (R$)", 8.00, BRL2, "Estimativa.")
inp("cmv_buffet", "CMV do buffet (% da receita)", 0.34, PCT, "Meta de mercado 30–35%. Validar com histórico.", True)
inp("cmv_beb", "CMV de bebidas (% da receita)", 0.40, PCT, "Estimativa.")

sec("Fase 1 · Café (manhã e tarde)")
inp("cafe_dia", "Tíquetes de café por dia útil na maturidade", 120, NUM, "ESTIMATIVA. Café mais à frente, servindo a praça (planta nova), deve elevar o fluxo.", True)
inp("cafe_ticket", "Tíquete médio do café (R$)", 16.00, BRL2, "Estimativa (café + salgado/doce).")
inp("cmv_cafe", "CMV do café (% da receita)", 0.30, PCT, "Estimativa.")

sec("Fase 3 · Locação para eventos (noite e fim de semana)")
inp("ev_receita", "Receita mensal de eventos na maturidade", 15000, BRL, "Estimativa (locação + consumo). Hoje a operação não abre à noite nem no fim de semana.")
inp("ev_inicio", "Mês de início (1 = jan/27)", 7, NUM, "Julho/27, no mesmo cronograma da dark kitchen. 99 desliga.")
inp("cmv_ev", "CMV de eventos (% da receita)", 0.35, PCT, "Estimativa.")

sec("Fase 2 · Marmitas (congeladas, fit e do dia)")
inp("mar_inicio", "Mês de início (1 = jan/27)", 4, NUM, "Abril/27. Mude para 99 para desligar a fase.")
inp("mar_un_dia", "Unidades por dia na maturidade", 60, NUM, "Estimativa (balcão + Aldeia + delivery).")
inp("mar_dias", "Dias de venda por mês", 26, NUM, "Segunda a sábado.")
inp("mar_preco", "Preço médio por marmita (R$)", 32.00, BRL2, "Estimativa (mix congelada, fit e do dia).")
inp("cmv_mar", "CMV das marmitas (% da receita)", 0.36, PCT, "Estimativa.")
inp("mar_emb", "Embalagem por unidade (R$)", 2.50, BRL2, "Pote + tampa + etiqueta.")
inp("mar_app", "% vendida por aplicativo", 0.40, PCT, "O restante sai no balcão, WhatsApp e Aldeia.")
inp("mar_staff", "Pessoas adicionais na equipe", 2, NUM, "Produção e embalagem.")
inp("mar_capex", "Investimento adicional (R$)", 25000, BRL, "Ultracongelador, seladora, embalagens iniciais.")

sec("Fase 3 · Dark kitchen (delivery)")
inp("dk_inicio", "Mês de início (1 = jan/27)", 7, NUM, "Julho/27. Mude para 99 para desligar a fase.")
inp("dk_ped_dia", "Pedidos por dia na maturidade", 50, NUM, "Estimativa para 1 a 2 marcas virtuais.")
inp("dk_dias", "Dias de operação por mês", 30, NUM, "Delivery roda todos os dias, inclusive à noite.")
inp("dk_ticket", "Tíquete médio do pedido (R$)", 48.00, BRL2, "Estimativa.")
inp("cmv_dk", "CMV da dark kitchen (% da receita)", 0.32, PCT, "Estimativa.")
inp("dk_emb", "Embalagem por pedido (R$)", 3.00, BRL2, "Estimativa.")
inp("dk_app", "% vendida por aplicativo", 0.85, PCT, "Restante por canal próprio.")
inp("dk_staff", "Pessoas adicionais na equipe", 3, NUM, "Turno noturno e fins de semana.")
inp("dk_capex", "Investimento adicional (R$)", 20000, BRL, "Reaproveita a cozinha do almoço. Equipamentos extras, marca virtual e fotos. Lista de compras: faixa usada R$ 24–47 mil para dark kitchen + marmitas juntas.")
inp("ramp_novo", "Meses até a maturidade das fases 2 e 3", 4, NUM, "Crescimento linear até 100%.")

sec("Deduções sobre a receita")
P.cell(r, 1, "Regime tributário do CNPJ operador").font = BOLD
c = P.cell(r, 2, "Simples"); c.font = BLUE; c.fill = YFILL
dv2 = DataValidation(type="list", formula1='"Simples,Lucro Presumido"', allow_blank=False)
P.add_data_validation(dv2); dv2.add(c)
P.cell(r, 4, "Atenção: se a Aldeia (PJ) virar sócia, convertendo o mútuo em quotas, o operador não pode ficar no Simples (LC 123/2006, art. 3º, § 4º). Aí use Lucro Presumido.").font = Font(name=F, size=9, color="555555")
A["regime"] = f"Premissas!$B${r}"; r += 1
inp("imp_simples", "Alíquota efetiva no Simples Nacional", 0.10, PCT, "ESTIMATIVA. Na faixa de R$ 3,6–4,8 mi/ano a efetiva tende a ser maior. Confirmar com contador.", True)
inp("imp_presumido", "Alíquota efetiva no Lucro Presumido (sobre receita)", 0.10, PCT, "ESTIMATIVA: PIS/COFINS 3,65% + IRPJ/CSLL ~2,3% + ICMS de restaurante no PR ~3,5% + adicional de IR. Confirmar com contador.", True)
P.cell(r, 1, "Alíquota efetiva usada no modelo").font = BOLD
c = P.cell(r, 2, f'=IF({A["regime"]}="Simples",{A["imp_simples"]},{A["imp_presumido"]})'); c.number_format = PCT
A["imposto"] = f"Premissas!$B${r}"; r += 1
inp("teto_simples", "Teto anual do Simples Nacional (R$)", 4800000, BRL, "LC 123/2006.")
inp("taxa_cartao", "Taxa média de meios de pagamento (% da receita)", 0.022, PCT, "Mix de crédito, débito, voucher e Pix. Negociar com adquirente.")
inp("comissao_app", "Comissão média dos aplicativos (% da venda no app)", 0.27, PCT, "Plano com entrega do app + taxa de pagamento. Validar no contrato.")

sec("Equipe (encargos e benefícios)")
inp("enc_base", "Encargos e provisões sobre salário (Simples)", 0.37, PCT, "FGTS, férias + 1/3, 13º e FGTS sobre provisões, em empresa do Simples (sem INSS patronal). Validar com contador.")
inp("enc_presumido", "Encargos adicionais fora do Simples", 0.358, PCT, "INSS patronal 20% + RAT ~2% + terceiros 5,8% = 27,8%, também sobre férias e 13º (≈ 35,8% do salário).")
P.cell(r, 1, "Encargos usados no modelo").font = BOLD
c = P.cell(r, 2, f'={A["enc_base"]}+IF({A["regime"]}="Simples",0,{A["enc_presumido"]})'); c.number_format = PCT
A["encargos"] = f"Premissas!$B${r}"; r += 1
inp("beneficio", "Benefícios por pessoa por mês (R$)", 350, BRL, "Vale-transporte líquido e outros. Refeição é servida na casa (já no CMV).")
inp("sal_extra", "Salário médio das pessoas adicionais (fases 2 e 3)", 2500, BRL, "Estimativa.")
inp("prolabore", "Pró-labore do sócio operador (Ricardinho), quando começar", 7000, BRL, "Só depois que o negócio gerar caixa e adequado ao cargo. Valor a definir.", True)
inp("pl_inicio", "Mês de início do pró-labore (1 = jan/27)", 7, NUM, "Premissa: julho/27, quando o EBITDA já está positivo há alguns meses. Ajustar no acordo de sócios.", True)

sec("Estrutura societária (CNPJ operador do Ricardinho; Aldeia como sócia por mútuo conversível)")
inp("caixa_min", "Caixa mínimo mantido no CNPJ operador (R$)", 30000, BRL, "A Aldeia aporta sempre que o caixa ficaria abaixo disso.")
inp("mutuo_juros", "Correção do mútuo ao mês", 0.0, PCT, "0% = repaga só o principal. Ex.: 1% a.m. se o contrato prever correção. A definir com o jurídico.", True)
inp("repag_pct", "% do caixa excedente destinado a repagar o mútuo", 0.70, PCT, "Proposta do Ricardinho: repagar conforme o caixa for sendo gerado. O resto fica de reserva.", True)
inp("caixa_reserva", "Caixa de reserva antes de distribuir lucro (R$)", 80000, BRL, "Distribuição só depois de quitar o mútuo e manter essa reserva.")
inp("dist_pct", "% do caixa acima da reserva distribuído por mês", 1.0, PCT, "")
inp("part_aldeia_soc", "Participação societária da Aldeia nos lucros", 0.50, PCT, "Meio a meio Aldeia e Ricardinho.", True)
inp("part_resultado", "Participação da Aldeia no resultado (apoio administrativo)", 0.10, PCT, "Remuneração do serviço de apoio administrativo, em % do lucro mensal positivo, paga antes da divisão entre sócios. % a definir.", True)

sec("Custos fixos mensais")
fixed_keys = []
for k, lab, v, note, ka in [
    ("aluguel", "Cessão onerosa do espaço: repasse do aluguel (Aldeia)", 15000, "Repasse do aluguel que a Aldeia paga (R$ 15 mil, informado pelo Ricardo em 05/12). Dr. Alberto tenta renegociar com o proprietário.", True),
    ("cond", "Cessão: repasse de IPTU, condomínio e encargos do contrato", 9500, "Total da cessão R$ 24–25 mil/mês segundo o Ricardo; R$ 9,5 mil é a diferença estimada. Confirmar composição.", True),
    ("energia", "Energia elétrica", 7000, "Estimativa. Pedir 3 últimas contas.", True),
    ("gas", "Gás", 3500, "Estimativa. Pedir 3 últimas contas.", False),
    ("agua", "Água e esgoto", 1500, "Estimativa.", False),
    ("internet", "Internet e telefone", 400, "Estimativa.", False),
    ("sistemas", "Sistemas (PDV, totens de autoatendimento, estoque, financeiro)", 1800, "Estimativa de mensalidades. Ver frente de sistemas.", False),
    ("contab", "Contabilidade e folha", 2500, "Estimativa.", False),
    ("mkt", "Marketing e redes sociais", 3000, "Estimativa.", False),
    ("manut", "Manutenção, dedetização e reparos", 2000, "Estimativa.", False),
    ("limpeza", "Limpeza, descartáveis e uniformes", 2500, "Estimativa.", False),
    ("seguros", "Seguros", 500, "Estimativa.", False),
    ("outros", "Outros e imprevistos", 2000, "Estimativa.", False),
]:
    inp(k, lab, v, BRL, note, ka)
    fixed_keys.append((k, lab))

sec("Capital de giro e prazos")
inp("receb_lag", "% da receita recebida só no mês seguinte", 0.30, PCT, "Crédito D+30 e vouchers. Antecipar reduz a necessidade de caixa (com custo).")
inp("pag_lag", "% das compras (CMV) paga no mês seguinte", 0.40, PCT, "Prazo médio com fornecedores.")
inp("estoque_ini", "Estoque inicial antes da abertura (R$)", 15000, BRL, "Secos, bebidas, descartáveis, limpeza.")
inp("pre_op_meses", "Meses de folha antes da abertura", 0.5, NUM2, "Equipe contratada ~2 semanas antes para treino e testes.")
inp("deprec_meses", "Vida útil para depreciação (meses)", 60, NUM, "5 anos.")

# =====================================================================
# EQUIPE
# =====================================================================
E = wb.create_sheet("Equipe")
setw(E, {"A": 38, "B": 10, "C": 16, "D": 16, "E": 16, "F": 50})
E["A1"] = "Equipe da fase 1 (café + buffet de almoço)"; E["A1"].font = TITLE
E["A2"] = "Azul = editável. Salários estimados para Curitiba em 2026; substituir pela folha real da operação anterior."
E["A2"].font = Font(name=F, italic=True)
hdr_row(E, 4, ["Função", "Pessoas", "Salário (R$)", "Custo total/pessoa (R$)", "Custo mensal (R$)", "Observação"])
team = [
    ("Chef de cozinha", 1, 6000, "Contratar ainda em dezembro."),
    ("Cozinheiro(a)", 3, 3000, ""),
    ("Auxiliar de cozinha", 4, 2300, "Foco do recrutamento com imigrantes venezuelanos."),
    ("Copa / lava-louças", 2, 2200, ""),
    ("Atendimento e reposição do buffet", 3, 2200, ""),
    ("Caixa", 1, 2400, "Totens de autoatendimento reduzem a necessidade."),
    ("Barista", 2, 2500, "Café na praça, manhã e tarde."),
    ("Limpeza", 1, 2200, ""),
    ("Compras e estoque", 1, 2800, "Pode ser acumulado pelo sócio operador."),
]
er = 5
for fn, n, sal, obs in team:
    E.cell(er, 1, fn).font = BLACK
    c = E.cell(er, 2, n); c.font = BLUE; c.number_format = NUM
    c = E.cell(er, 3, sal); c.font = BLUE; c.number_format = BRL
    c = E.cell(er, 4, f"=C{er}*(1+{A['encargos']})+{A['beneficio']}"); c.number_format = BRL
    c = E.cell(er, 5, f"=B{er}*D{er}"); c.number_format = BRL
    E.cell(er, 6, obs).font = Font(name=F, size=9, color="555555")
    er += 1
E.cell(er, 1, "Total fase 1").font = BOLD
c = E.cell(er, 2, f"=SUM(B5:B{er-1})"); c.font = BOLD; c.number_format = NUM
c = E.cell(er, 5, f"=SUM(E5:E{er-1})"); c.font = BOLD; c.number_format = BRL
for col in range(1, 6):
    E.cell(er, col).border = TOP
A["folha_f1"] = f"Equipe!$E${er}"
A["pessoas_f1"] = f"Equipe!$B${er}"
er += 2
E.cell(er, 1, "Custo por pessoa adicional (fases 2 e 3)").font = BLACK
c = E.cell(er, 4, f"={A['sal_extra']}*(1+{A['encargos']})+{A['beneficio']}"); c.number_format = BRL
A["custo_extra"] = f"Equipe!$D${er}"
er += 1
E.cell(er, 1, "Pró-labore dos sócios fica em Premissas (fora da folha CLT).").font = Font(name=F, size=9, italic=True)

# =====================================================================
# INVESTIMENTO
# =====================================================================
I = wb.create_sheet("Investimento")
setw(I, {"A": 50, "B": 18, "C": 60})
I["A1"] = "Investimento de implantação (antes da abertura)"; I["A1"].font = TITLE
I["A2"] = "Nada cotado ainda. Bloco 1 era o orçamento preliminar de R$ 100 mil, revisado porque cozinha e buffet não ficam no ponto; bloco 2 são itens que ficaram fora dele. Valores alinhados à lista de compras (operacao/compras)."
I["A2"].font = Font(name=F, italic=True)
hdr_row(I, 4, ["Item", "Valor (R$)", "Observação"])
ir = 5
section(I, ir, "1. Cozinha, buffet e salão (orçamento de R$ 100 mil revisado)", 3); ir += 1
b1_start = ir
for item, v, obs in [
    ("Cozinha completa (usados): fogões, forno, refrigeração, coifa, bancadas", 88000, "Cozinha NÃO fica no ponto (Ricardo, 05/12). Meio da faixa de usados da lista de compras (R$ 48–128 mil)."),
    ("Buffet completo (usados): balcões térmico e refrigerado, réchauds, balanças", 32000, "Buffet NÃO fica no ponto. Meio da faixa de usados (R$ 22–41 mil)."),
    ("Mobiliário do salão e do pátio (garimpo OLX e fechamentos)", 36000, "Meio das faixas de usados: salão R$ 13–38 mil + pátio R$ 5–15 mil."),
    ("Louças, talheres e utensílios", 8000, ""),
    ("Iluminação", 7000, ""),
    ("Identidade visual e comunicação (fachada, placas, cardápios)", 5000, ""),
    ("Instalações, fretes e imprevistos", 12000, ""),
]:
    I.cell(ir, 1, item).font = BLACK
    c = I.cell(ir, 2, v); c.font = BLUE; c.number_format = BRL
    I.cell(ir, 3, obs).font = Font(name=F, size=9, color="555555")
    ir += 1
I.cell(ir, 1, "Subtotal bloco 1").font = BOLD
c = I.cell(ir, 2, f"=SUM(B{b1_start}:B{ir-1})"); c.font = BOLD; c.number_format = BRL
b1_tot = ir; ir += 2
section(I, ir, "2. Itens fora do orçamento preliminar", 3); ir += 1
b2_start = ir
for item, v, obs, ka in [
    ("Café na área externa (balcão, refrigeração, pontos)", 20000, "Máquina e moedores em comodato com torrefação. Sem comodato a faixa vai a R$ 50 mil. Licenças sugerem deixar para a fase 2.", True),
    ("Pequenas alterações de layout (obra civil, elétrica, hidráulica)", 15000, "Depende da revisão da planta R02.", True),
    ("Totens de autoatendimento e PDV (hardware)", 12000, "Alternativa: locação mensal, que tira daqui e soma em Sistemas.", False),
    ("Licenças, contador, jurídico e abertura da empresa", 8000, "Alvará, Vigilância Sanitária, Bombeiros, contrato social, acordo de sócios.", False),
    ("Marketing de pré-lançamento", 5000, "", False),
    ("Luvas ou caução do ponto", 0, "A CONFIRMAR no contrato do ponto.", True),
]:
    I.cell(ir, 1, item).font = BLACK
    c = I.cell(ir, 2, v); c.font = BLUE; c.number_format = BRL
    if ka:
        c.fill = YFILL
    I.cell(ir, 3, obs).font = Font(name=F, size=9, color="555555")
    ir += 1
I.cell(ir, 1, "Subtotal itens adicionais").font = BOLD
c = I.cell(ir, 2, f"=SUM(B{b2_start}:B{ir-1})"); c.font = BOLD; c.number_format = BRL
b2_tot = ir; ir += 1
I.cell(ir, 1, "Reserva de contingência (% sobre blocos 1 e 2)").font = BLACK
c = I.cell(ir, 2, 0.10); c.font = BLUE; c.number_format = PCT
cont_pct = ir; ir += 1
I.cell(ir, 1, "Valor da contingência").font = BLACK
c = I.cell(ir, 2, f"=(B{b1_tot}+B{b2_tot})*B{cont_pct}"); c.number_format = BRL
cont_val = ir; ir += 1
I.cell(ir, 1, "Total de ativos (CAPEX), base para depreciação").font = BOLD
c = I.cell(ir, 2, f"=B{b1_tot}+B{b2_tot}+B{cont_val}"); c.font = BOLD; c.number_format = BRL
for col in range(1, 4):
    I.cell(ir, col).border = TOP
A["capex"] = f"Investimento!$B${ir}"; capex_row = ir; ir += 2
section(I, ir, "3. Pré-operacional (caixa gasto antes de abrir)", 3); ir += 1
I.cell(ir, 1, "Estoque inicial").font = BLACK
c = I.cell(ir, 2, f"={A['estoque_ini']}"); c.font = GREEN; c.number_format = BRL
pre1 = ir; ir += 1
I.cell(ir, 1, "Folha antes da abertura (treinamento e testes)").font = BLACK
c = I.cell(ir, 2, f"={A['folha_f1']}*{A['pre_op_meses']}"); c.font = GREEN; c.number_format = BRL
ir += 1
I.cell(ir, 1, "Cessão e contas durante a obra (dezembro)").font = BLACK
c = I.cell(ir, 2, f"={A['aluguel']}+{A['cond']}+{A['energia']}*0.3"); c.number_format = BRL
I.cell(ir, 3, "Supõe aluguel cheio em dez/26 e 30% da energia. Ajustar se houver carência.").font = Font(name=F, size=9, color="555555")
ir += 1
I.cell(ir, 1, "Subtotal pré-operacional").font = BOLD
c = I.cell(ir, 2, f"=SUM(B{pre1}:B{ir-1})"); c.font = BOLD; c.number_format = BRL
A["preop"] = f"Investimento!$B${ir}"; ir += 2
I.cell(ir, 1, "Investimento total antes de abrir (dez/26)").font = BOLD
c = I.cell(ir, 2, f"={A['capex']}+{A['preop']}"); c.font = BOLD; c.number_format = BRL; c.fill = SFILL
A["inv_total"] = f"Investimento!$B${ir}"; ir += 2
I.cell(ir, 1, "Investimentos das fases seguintes (entram no Fluxo de Caixa no mês de início)").font = BOLD; ir += 1
I.cell(ir, 1, "Fase 2 · Marmitas").font = BLACK
c = I.cell(ir, 2, f"={A['mar_capex']}"); c.font = GREEN; c.number_format = BRL; ir += 1
I.cell(ir, 1, "Fase 3 · Dark kitchen").font = BLACK
c = I.cell(ir, 2, f"={A['dk_capex']}"); c.font = GREEN; c.number_format = BRL; ir += 1

# =====================================================================
# DRE MENSAL
# =====================================================================
D = wb.create_sheet("DRE")
months = ["Dez/26"] + [f"{m}/{y}" for y in ("27", "28") for m in
          ("Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez")]
NC = len(months)  # 25 -> C..AA
C0 = 3
cols = [L(C0 + i) for i in range(NC)]  # C..AA
opcols = cols[1:]  # D..AA (meses 1..24)
T27, T28 = L(C0 + NC), L(C0 + NC + 1)  # AB, AC
setw(D, {"A": 46, "B": 12})
for cl in cols + [T27, T28]:
    D.column_dimensions[cl].width = 12
D.column_dimensions[T27].width = 14; D.column_dimensions[T28].width = 14
D["A1"] = "DRE gerencial mensal (cenário ativo)"; D["A1"].font = TITLE
D["A2"] = f'="Cenário: "&{A["cen"]}&". Linhas azuis (dias, ramp-up, sazonalidade) são editáveis."'
D["A2"].font = Font(name=F, italic=True)
hdr_row(D, 4, ["Linha", "Unid."] + months + ["Total 2027", "Total 2028"])
D.freeze_panes = "C5"
R = {}
dr = 5

def row(key, label, unit="", formula=None, values=None, fmt=BRL, bold=False, totals=True, font=None, start_col=1):
    """formula: função(col_letter, idx_mês) -> str. start_col=0 inclui Dez/26."""
    global dr
    D.cell(dr, 1, label).font = BOLD if bold else BLACK
    D.cell(dr, 2, unit).font = Font(name=F, size=9, color="555555")
    for i, cl in enumerate(cols):
        if i < start_col:
            continue
        if values is not None:
            v = values[i]
            c = D[f"{cl}{dr}"]; c.value = v; c.font = BLUE
        else:
            c = D[f"{cl}{dr}"]; c.value = formula(cl, i)
            c.font = font or (BOLD if bold else BLACK)
        c.number_format = fmt
    if totals:
        for tc, a, b in ((T27, opcols[0], opcols[11]), (T28, opcols[12], opcols[23])):
            c = D[f"{tc}{dr}"]; c.value = f"=SUM({a}{dr}:{b}{dr})"; c.number_format = fmt
            c.font = BOLD
    R[key] = dr
    dr += 1

def sect(text):
    global dr
    section(D, dr, text, C0 + NC + 1); dr += 1

def ref(key, cl):
    return f"{cl}{R[key]}"

sect("Calendário e volume")
row("mes", "Mês do modelo", "nº", values=list(range(NC)), fmt="0", totals=False)
for cl in cols:
    D[f"{cl}{R['mes']}"].font = BLACK
dias = [0, 10, 20, 22, 21, 20, 21, 22, 21, 22, 21, 20, 22,
        20, 20, 22, 20, 21, 21, 22, 22, 21, 20, 20, 21]
row("dias", "Dias úteis de operação (seg–sex)", "dias", values=dias, fmt="0")
D.cell(R["dias"], 1).comment = Comment("Jan/27 = 10 dias (soft opening em 18/01). Descontados feriados nacionais e de Curitiba aproximados.", "Claude")
ramp = [0, 0.55, 0.70, 0.85, 0.95] + [1.0] * 20
row("ramp", "Ramp-up da fase 1 (% da maturidade)", "%", values=ramp, fmt=PCT, totals=False)
saz = [0] + [0.85, 1, 1, 1, 1, 1, 0.9, 1, 1, 1, 1, 0.85] * 2
row("saz", "Sazonalidade (férias em jan, jul e dez)", "%", values=saz, fmt=PCT, totals=False)
row("fator", "Fator de volume da fase 1", "x", lambda c, i: f"={ref('ramp',c)}*{ref('saz',c)}*{A['V']}", fmt="0.00", totals=False, start_col=1)
row("f_ev", "Eventos ativos (0–1)", "x", lambda c, i: f"=IF({ref('mes',c)}>={A['ev_inicio']},MIN(1,({ref('mes',c)}-{A['ev_inicio']}+1)/{A['ramp_novo']}),0)*{A['V']}", fmt="0.00", totals=False, start_col=1)
row("f_mar", "Marmitas ativas (0–1)", "x", lambda c, i: f"=IF({ref('mes',c)}>={A['mar_inicio']},MIN(1,({ref('mes',c)}-{A['mar_inicio']}+1)/{A['ramp_novo']}),0)*{A['V']}", fmt="0.00", totals=False, start_col=1)
row("f_dk", "Dark kitchen ativa (0–1)", "x", lambda c, i: f"=IF({ref('mes',c)}>={A['dk_inicio']},MIN(1,({ref('mes',c)}-{A['dk_inicio']}+1)/{A['ramp_novo']}),0)*{A['V']}", fmt="0.00", totals=False, start_col=1)
row("refeicoes", "Refeições no buffet", "un", lambda c, i: f"={A['ref_dia']}*{ref('fator',c)}*{ref('dias',c)}", fmt=NUM, start_col=1)
row("ref_dia_calc", "Refeições por dia útil", "un/dia", lambda c, i: f"=IF({ref('dias',c)}>0,{ref('refeicoes',c)}/{ref('dias',c)},0)", fmt=NUM, totals=False, start_col=1)
row("giro", "Giro de lugares no almoço", "x", lambda c, i: f"={ref('ref_dia_calc',c)}/{A['lugares']}", fmt="0.00", totals=False, start_col=1)

sect("Receita bruta")
row("r_buffet", "Buffet (comida por quilo)", "R$", lambda c, i: f"={ref('refeicoes',c)}*{A['preco_kg']}*{A['peso']}", start_col=1)
row("r_beb", "Bebidas do almoço", "R$", lambda c, i: f"={ref('refeicoes',c)}*{A['beb_attach']}*{A['beb_preco']}", start_col=1)
row("r_cafe", "Café", "R$", lambda c, i: f"={A['cafe_dia']}*{ref('fator',c)}*{ref('dias',c)}*{A['cafe_ticket']}", start_col=1)
row("r_ev", "Eventos noite e fim de semana (fase 3)", "R$", lambda c, i: f"={A['ev_receita']}*{ref('f_ev',c)}", start_col=1)
row("r_mar", "Marmitas (fase 2)", "R$", lambda c, i: f"={A['mar_un_dia']}*{A['mar_dias']}*{A['mar_preco']}*{ref('f_mar',c)}", start_col=1)
row("r_dk", "Dark kitchen (fase 3)", "R$", lambda c, i: f"={A['dk_ped_dia']}*{A['dk_dias']}*{A['dk_ticket']}*{ref('f_dk',c)}", start_col=1)
row("rb", "Receita bruta", "R$", lambda c, i: f"=SUM({c}{R['r_buffet']}:{c}{R['r_dk']})", bold=True, start_col=1)

sect("Deduções")
row("d_imp", "Impostos sobre a receita", "R$", lambda c, i: f"=-{ref('rb',c)}*{A['imposto']}", start_col=1)
row("d_cartao", "Meios de pagamento", "R$", lambda c, i: f"=-{ref('rb',c)}*{A['taxa_cartao']}", start_col=1)
row("d_app", "Comissão de aplicativos", "R$", lambda c, i: f"=-({ref('r_mar',c)}*{A['mar_app']}+{ref('r_dk',c)}*{A['dk_app']})*{A['comissao_app']}", start_col=1)
row("rl", "Receita líquida", "R$", lambda c, i: f"={ref('rb',c)}+SUM({c}{R['d_imp']}:{c}{R['d_app']})", bold=True, start_col=1)

sect("Custo da mercadoria vendida (CMV)")
row("c_buffet", "CMV buffet", "R$", lambda c, i: f"=-{ref('r_buffet',c)}*({A['cmv_buffet']}+{A['CA']})", start_col=1)
row("c_beb", "CMV bebidas", "R$", lambda c, i: f"=-{ref('r_beb',c)}*({A['cmv_beb']}+{A['CA']})", start_col=1)
row("c_cafe", "CMV café", "R$", lambda c, i: f"=-{ref('r_cafe',c)}*({A['cmv_cafe']}+{A['CA']})", start_col=1)
row("c_ev", "CMV eventos", "R$", lambda c, i: f"=-{ref('r_ev',c)}*({A['cmv_ev']}+{A['CA']})", start_col=1)
row("c_mar", "CMV marmitas + embalagens", "R$", lambda c, i: f"=-({ref('r_mar',c)}*({A['cmv_mar']}+{A['CA']})+{ref('r_mar',c)}/{A['mar_preco']}*{A['mar_emb']})", start_col=1)
row("c_dk", "CMV dark kitchen + embalagens", "R$", lambda c, i: f"=-({ref('r_dk',c)}*({A['cmv_dk']}+{A['CA']})+{ref('r_dk',c)}/{A['dk_ticket']}*{A['dk_emb']})", start_col=1)
row("cmv", "CMV total", "R$", lambda c, i: f"=SUM({c}{R['c_buffet']}:{c}{R['c_dk']})", bold=True, start_col=1)
row("cmv_pct", "CMV % da receita bruta", "%", lambda c, i: f"=IF({ref('rb',c)}>0,-{ref('cmv',c)}/{ref('rb',c)},0)", fmt=PCT, totals=False, start_col=1)
row("lb", "Lucro bruto", "R$", lambda c, i: f"={ref('rl',c)}+{ref('cmv',c)}", bold=True, start_col=1)

sect("Pessoas")
row("p_f1", "Folha CLT fase 1 (com encargos e benefícios)", "R$", lambda c, i: f"=-{A['folha_f1']}", start_col=1)
row("p_mar", "Equipe adicional marmitas", "R$", lambda c, i: f"=-IF({ref('mes',c)}>={A['mar_inicio']},{A['mar_staff']}*{A['custo_extra']},0)", start_col=1)
row("p_dk", "Equipe adicional dark kitchen", "R$", lambda c, i: f"=-IF({ref('mes',c)}>={A['dk_inicio']},{A['dk_staff']}*{A['custo_extra']},0)", start_col=1)
row("p_pl", "Pró-labore do sócio operador", "R$", lambda c, i: f"=-IF({ref('mes',c)}>={A['pl_inicio']},{A['prolabore']},0)", start_col=1)
row("pessoas", "Total pessoas", "R$", lambda c, i: f"=SUM({c}{R['p_f1']}:{c}{R['p_pl']})", bold=True, start_col=1)

sect("Custos fixos")
first_fx = dr
for k, lab in fixed_keys:
    row("fx_" + k, lab, "R$", (lambda kk: (lambda c, i: f"=-{A[kk]}"))(k), start_col=1)
row("fixos", "Total custos fixos", "R$", lambda c, i: f"=SUM({c}{first_fx}:{c}{dr-1})", bold=True, start_col=1)

sect("Resultado")
row("ebitda", "EBITDA (resultado operacional de caixa)", "R$", lambda c, i: f"={ref('lb',c)}+{ref('pessoas',c)}+{ref('fixos',c)}", bold=True, start_col=1)
row("ebitda_pct", "Margem EBITDA", "%", lambda c, i: f"=IF({ref('rb',c)}>0,{ref('ebitda',c)}/{ref('rb',c)},0)", fmt=PCT, totals=False, start_col=1)
row("deprec", "Depreciação", "R$", lambda c, i: f"=-({A['capex']}+IF({ref('mes',c)}>={A['mar_inicio']},{A['mar_capex']},0)+IF({ref('mes',c)}>={A['dk_inicio']},{A['dk_capex']},0))/{A['deprec_meses']}", start_col=1)
row("lai", "Lucro antes da participação da Aldeia", "R$", lambda c, i: f"={ref('ebitda',c)}+{ref('deprec',c)}", start_col=1)
row("part", "Participação da Aldeia no resultado (apoio administrativo)", "R$", lambda c, i: f"=-MAX(0,{ref('lai',c)})*{A['part_resultado']}", start_col=1)
row("ll", "Lucro líquido (Simples: IR/CSLL já no imposto)", "R$", lambda c, i: f"={ref('lai',c)}+{ref('part',c)}", bold=True, start_col=1)
row("ll_pct", "Margem líquida", "%", lambda c, i: f"=IF({ref('rb',c)}>0,{ref('ll',c)}/{ref('rb',c)},0)", fmt=PCT, totals=False, start_col=1)
row("rb12", "Receita bruta acumulada 12 meses", "R$", lambda c, i: f"=SUM({opcols[max(0,i-12)]}{R['rb']}:{c}{R['rb']})", totals=False, start_col=1)

# totais de % nas colunas de ano
for key, num, den in (("cmv_pct", "cmv", "rb"), ("ebitda_pct", "ebitda", "rb"), ("ll_pct", "ll", "rb")):
    for tc in (T27, T28):
        sign = "-" if key == "cmv_pct" else ""
        c = D[f"{tc}{R[key]}"]
        c.value = f"=IF({tc}{R[den]}>0,{sign}{tc}{R[num]}/{tc}{R[den]},0)"
        c.number_format = PCT; c.font = BOLD
for tc in (T27, T28):
    c = D[f"{tc}{R['ref_dia_calc']}"]
    c.value = f"=IF({tc}{R['dias']}>0,{tc}{R['refeicoes']}/{tc}{R['dias']},0)"; c.number_format = NUM; c.font = BOLD

# =====================================================================
# FLUXO DE CAIXA
# =====================================================================
FC = wb.create_sheet("Fluxo de Caixa")
setw(FC, {"A": 46, "B": 12})
for cl in cols + [T27, T28]:
    FC.column_dimensions[cl].width = 12
FC["A1"] = "Fluxo de caixa mensal e necessidade de capital (cenário ativo)"; FC["A1"].font = TITLE
FC["A2"] = "Inclui prazos de recebimento (cartão D+30) e de pagamento a fornecedores. Sem financiamento: mostra quanto os sócios precisam aportar."
FC["A2"].font = Font(name=F, italic=True)
hdr_row(FC, 4, ["Linha", "Unid."] + months + ["Total 2027", "Total 2028"])
FC.freeze_panes = "C5"
Q = {}
fr = 5

def frow(key, label, formula, fmt=BRL, bold=False, totals=True, start_col=0):
    global fr
    FC.cell(fr, 1, label).font = BOLD if bold else BLACK
    FC.cell(fr, 2, "R$").font = Font(name=F, size=9, color="555555")
    for i, cl in enumerate(cols):
        if i < start_col:
            continue
        c = FC[f"{cl}{fr}"]; c.value = formula(cl, i); c.number_format = fmt
        c.font = BOLD if bold else BLACK
    if totals:
        for tc, a, b in ((T27, opcols[0], opcols[11]), (T28, opcols[12], opcols[23])):
            c = FC[f"{tc}{fr}"]; c.value = f"=SUM({a}{fr}:{b}{fr})"; c.number_format = fmt; c.font = BOLD
    Q[key] = fr; fr += 1

def prev(cl):
    return L(C0 + cols.index(cl) - 1)

def dref(key, cl):
    return f"DRE!{cl}{R[key]}"

def is0(i):
    return i == 0

frow("ebitda", "EBITDA (da DRE)", lambda c, i: "=0" if is0(i) else f"={dref('ebitda',c)}")
FC_ebitda_font = True
frow("aj_rec", "Ajuste de recebíveis (vendas a prazo)", lambda c, i: "=0" if is0(i) else
     f"=-{dref('rb',c)}*{A['receb_lag']}" + ("" if i == 1 else f"+{dref('rb',prev(c))}*{A['receb_lag']}"))
frow("aj_pag", "Ajuste de fornecedores (compras a prazo)", lambda c, i: "=0" if is0(i) else
     f"=-{dref('cmv',c)}*{A['pag_lag']}" + ("" if i == 1 else f"+{dref('cmv',prev(c))}*{A['pag_lag']}"))
frow("part", "Participação da Aldeia no resultado (da DRE)", lambda c, i: "=0" if is0(i) else f"={dref('part',c)}")
frow("op", "Caixa operacional", lambda c, i: f"=SUM({c}{Q['ebitda']}:{c}{Q['part']})", bold=True)
frow("capex", "Investimento de implantação (CAPEX)", lambda c, i: f"=-{A['capex']}" if is0(i) else "=0")
frow("preop", "Pré-operacional (estoque, folha de treino, dezembro)", lambda c, i: f"=-{A['preop']}" if is0(i) else "=0")
frow("capex_f", "Investimento das fases 2 e 3", lambda c, i: "=0" if is0(i) else
     f"=-IF(DRE!{c}{R['mes']}={A['mar_inicio']},{A['mar_capex']},0)-IF(DRE!{c}{R['mes']}={A['dk_inicio']},{A['dk_capex']},0)")
frow("fluxo", "Fluxo de caixa do mês", lambda c, i: f"={c}{Q['op']}+SUM({c}{Q['capex']}:{c}{Q['capex_f']})", bold=True)
frow("acum", "Caixa acumulado (sem aporte)", lambda c, i: f"={c}{Q['fluxo']}" if is0(i) else f"={prev(c)}{fr}+{c}{Q['fluxo']}", bold=True, totals=False)
frow("payflag", "Mês do payback (auxiliar)", lambda c, i: '=""' if is0(i) else
     f'=IF(AND({c}{fr-1}>=0,{prev(c)}{fr-1}<0),DRE!{c}{R["mes"]},"")', fmt="0", totals=False)
fr += 1
FC.cell(fr, 1, "Necessidade máxima de caixa (aporte dos sócios)").font = BOLD
c = FC.cell(fr, 3, f"=-MIN(C{Q['acum']}:{opcols[-1]}{Q['acum']})"); c.number_format = BRL; c.font = BOLD; c.fill = SFILL
A["necess"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1
FC.cell(fr, 1, "Mês em que o caixa acumulado é mais negativo").font = BLACK
c = FC.cell(fr, 3, f"=INDEX(C4:{opcols[-1]}4,MATCH(MIN(C{Q['acum']}:{opcols[-1]}{Q['acum']}),C{Q['acum']}:{opcols[-1]}{Q['acum']},0))")
A["mes_vale"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1
FC.cell(fr, 1, "Capital de giro além do investimento inicial").font = BLACK
c = FC.cell(fr, 3, f"={A['necess']}-{A['inv_total']}"); c.number_format = BRL
A["giro"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1
FC.cell(fr, 1, "Payback (mês em que o caixa acumulado volta a zero)").font = BLACK
c = FC.cell(fr, 3, f'=IF(COUNT(D{Q["payflag"]}:{opcols[-1]}{Q["payflag"]})=0,"Após dez/28",INDEX(D4:{opcols[-1]}4,MATCH(MIN(D{Q["payflag"]}:{opcols[-1]}{Q["payflag"]}),D{Q["payflag"]}:{opcols[-1]}{Q["payflag"]},0)))')
A["payback"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1

fr += 1
section(FC, fr, "Financiamento pela Aldeia (mútuo conversível) e distribuição aos sócios", C0 + NC + 1); fr += 1
s0 = is0
# ordem das linhas: ini, aporte, repag, juros, dist, fim, divida
r_ini = fr; r_fim = fr + 5; r_div = fr + 6
frow("ini", "Saldo de caixa no início do mês", lambda c, i: "=0" if s0(i) else f"={prev(c)}{r_fim}")
frow("aporte", "Aporte da Aldeia (mútuo)", lambda c, i: f"=MAX(0,{A['caixa_min']}-({c}{r_ini}+{c}{Q['fluxo']}))")
frow("repag", "Repagamento do mútuo à Aldeia", lambda c, i: "=0" if s0(i) else
     f"=-MIN({prev(c)}{r_div}*(1+{A['mutuo_juros']}),MAX(0,{c}{r_ini}+{c}{Q['fluxo']}-{A['caixa_min']})*{A['repag_pct']})")
frow("juros", "Correção do mútuo no mês (não sai do caixa)", lambda c, i: "=0" if s0(i) else f"={prev(c)}{r_div}*{A['mutuo_juros']}")
frow("dist", "Distribuição de lucros aos sócios", lambda c, i: "=0" if s0(i) else
     f"=-IF({prev(c)}{r_div}+{c}{Q['juros']}+{c}{Q['repag']}<=0.5,MAX(0,{c}{r_ini}+{c}{Q['fluxo']}+{c}{Q['repag']}-{A['caixa_reserva']})*{A['dist_pct']},0)")
frow("fim", "Saldo de caixa no fim do mês", lambda c, i: f"={c}{r_ini}+{c}{Q['fluxo']}+{c}{Q['aporte']}+{c}{Q['repag']}+{c}{Q['dist']}", bold=True, totals=False)
frow("divida", "Saldo devedor do mútuo com a Aldeia", lambda c, i: f"={c}{Q['aporte']}" if s0(i) else
     f"={prev(c)}{r_div}+{c}{Q['juros']}+{c}{Q['aporte']}+{c}{Q['repag']}", bold=True, totals=False)
assert Q["fim"] == r_fim and Q["divida"] == r_div
frow("dist_aldeia", "Distribuição para a Aldeia (participação societária)", lambda c, i: f"=-{c}{Q['dist']}*{A['part_aldeia_soc']}")
frow("dist_ric", "Distribuição para o Ricardinho", lambda c, i: f"=-{c}{Q['dist']}*(1-{A['part_aldeia_soc']})")
frow("quitflag", "Mês de quitação do mútuo (auxiliar)", lambda c, i: '=""' if s0(i) else
     f'=IF(AND({c}{r_div}<=0.5,{prev(c)}{r_div}>0.5),DRE!{c}{R["mes"]},"")', fmt="0", totals=False)
fr += 1
FC.cell(fr, 1, "Aporte total da Aldeia (mútuo)").font = BOLD
c = FC.cell(fr, 3, f"=SUM(C{Q['aporte']}:{opcols[-1]}{Q['aporte']})"); c.number_format = BRL; c.font = BOLD; c.fill = SFILL
A["aporte_tot"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1
FC.cell(fr, 1, "Mês de quitação do mútuo").font = BLACK
c = FC.cell(fr, 3, f'=IF(COUNT(D{Q["quitflag"]}:{opcols[-1]}{Q["quitflag"]})=0,"Após dez/28",INDEX(D4:{opcols[-1]}4,MATCH(MIN(D{Q["quitflag"]}:{opcols[-1]}{Q["quitflag"]}),D{Q["quitflag"]}:{opcols[-1]}{Q["quitflag"]},0)))')
A["quit"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1
FC.cell(fr, 1, "Saldo devedor do mútuo em dez/28").font = BLACK
c = FC.cell(fr, 3, f"={opcols[-1]}{r_div}"); c.number_format = BRL
A["divida_fim"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1
FC.cell(fr, 1, "Total recebido pela Aldeia em 2027–2028 (cessão + participação + repagamento + lucros)").font = BOLD
c = FC.cell(fr, 3, f"=-(DRE!{T27}{R['fx_aluguel']}+DRE!{T28}{R['fx_aluguel']}+DRE!{T27}{R['fx_cond']}+DRE!{T28}{R['fx_cond']})-(DRE!{T27}{R['part']}+DRE!{T28}{R['part']})-SUM(D{Q['repag']}:{opcols[-1]}{Q['repag']})+SUM(D{Q['dist_aldeia']}:{opcols[-1]}{Q['dist_aldeia']})")
c.number_format = BRL; c.font = BOLD
A["aldeia_rec"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1
FC.cell(fr, 1, "Total recebido pelo Ricardinho em 2027–2028 (pró-labore + lucros)").font = BOLD
c = FC.cell(fr, 3, f"=-(DRE!{T27}{R['p_pl']}+DRE!{T28}{R['p_pl']})+SUM(D{Q['dist_ric']}:{opcols[-1]}{Q['dist_ric']})")
c.number_format = BRL; c.font = BOLD
A["ric_rec"] = f"'Fluxo de Caixa'!$C${fr}"; fr += 1

# gráfico caixa acumulado
ch = LineChart()
ch.title = "Caixa acumulado (R$)"; ch.height = 8; ch.width = 22
data = Reference(FC, min_col=C0, max_col=C0 + NC - 1, min_row=Q["acum"])
ch.add_data(data, from_rows=True, titles_from_data=False)
ch.set_categories(Reference(FC, min_col=C0, max_col=C0 + NC - 1, min_row=4))
ch.legend = None; ch.roundedCorners = False
ch.title.overlay = False
ch.x_axis.delete = False; ch.y_axis.delete = False
ch.y_axis.numFmt = '#,##0'
FC.add_chart(ch, f"A{fr+2}")

# =====================================================================
# PONTO DE EQUILÍBRIO (fase 1, mês maduro)
# =====================================================================
B = wb.create_sheet("Equilibrio")
setw(B, {"A": 60, "B": 18, "C": 60})
B["A1"] = "Ponto de equilíbrio da fase 1 (café + buffet, mês maduro, sem fases 2 e 3)"; B["A1"].font = TITLE
B["A2"] = "Quantas refeições por dia o almoço precisa vender para cobrir todos os custos, contando a contribuição do café e dos eventos."
B["A2"].font = Font(name=F, italic=True)
br = 4
def brow(label, formula, fmt=BRL, bold=False, note=""):
    global br
    B.cell(br, 1, label).font = BOLD if bold else BLACK
    c = B.cell(br, 2, formula); c.number_format = fmt; c.font = BOLD if bold else BLACK
    if note:
        B.cell(br, 3, note).font = Font(name=F, size=9, color="555555")
    br += 1
    return f"B{br-1}"
dias_med = brow("Dias úteis num mês típico", 21, "0")
B[dias_med].font = BLUE
ded = brow("Deduções (imposto + meios de pagamento)", f"={A['imposto']}+{A['taxa_cartao']}", PCT)
tk = brow("Receita por refeição (comida + bebida)", f"={A['preco_kg']}*{A['peso']}+{A['beb_attach']}*{A['beb_preco']}", BRL2)
mc_ref = brow("Margem de contribuição por refeição", f"={A['preco_kg']}*{A['peso']}*(1-{ded}-{A['cmv_buffet']})+{A['beb_attach']}*{A['beb_preco']}*(1-{ded}-{A['cmv_beb']})", BRL2, note="Receita menos impostos, taxa de cartão e CMV.")
mc_ref_pct = brow("Margem de contribuição %", f"={mc_ref}/{tk}", PCT)
mc_cafe = brow("Contribuição do café por mês (maduro)", f"={A['cafe_dia']}*{dias_med}*{A['cafe_ticket']}*(1-{ded}-{A['cmv_cafe']})")
mc_ev = brow("Contribuição de eventos (fase futura: fica fora do equilíbrio da fase 1)", "=0")
fixos_tot = brow("Custos fixos + folha + pró-labore por mês", f"={A['folha_f1']}+{A['prolabore']}+" + "+".join(A[k] for k, _ in fixed_keys))
br += 1
pe_mes = brow("Refeições por mês para empatar", f"=MAX(0,({fixos_tot}-{mc_cafe}-{mc_ev})/{mc_ref})", NUM, True)
pe_dia = brow("Refeições por dia útil para empatar", f"={pe_mes}/{dias_med}", NUM, True)
A["pe_dia"] = f"Equilibrio!{pe_dia}"
pe_giro = brow("Giro de lugares necessário no almoço", f"={pe_dia}/{A['lugares']}", "0.00", note="Refeições por dia ÷ lugares.")
pe_rec = brow("Faturamento mensal de equilíbrio (fase 1)", f"={pe_mes}*{tk}+{A['cafe_dia']}*{dias_med}*{A['cafe_ticket']}", BRL, True)
A["pe_rec"] = f"Equilibrio!{pe_rec}"
marg_seg = brow("Margem de segurança vs. premissa de maturidade", f"=IF({A['ref_dia']}>0,1-{pe_dia}/{A['ref_dia']},0)", PCT, note="Quanto o volume pode cair antes de dar prejuízo.")
A["marg_seg"] = f"Equilibrio!{marg_seg}"
br += 1
B.cell(br, 1, "Sensibilidade: lucro mensal (EBITDA) da fase 1 por refeições/dia × preço do quilo").font = BOLD; br += 1
prices = [79.90, 84.90, 89.90, 94.90, 99.90]
vols = [150, 180, 200, 220, 250, 280, 320]
B.cell(br, 1, "Refeições/dia ↓   Preço do quilo →").font = Font(name=F, italic=True)
for j, p in enumerate(prices):
    c = B.cell(br, 2 + j, p); c.font = BLUE; c.number_format = BRL2
for col in "DEF":
    B.column_dimensions[col].width = 14
sens_hdr = br; br += 1
for v in vols:
    c = B.cell(br, 1, v); c.font = BLUE; c.number_format = NUM; c.alignment = Alignment(horizontal="right")
    for j in range(len(prices)):
        pc = f"{L(2+j)}${sens_hdr}"
        f = (f"=$A{br}*{dias_med}*({pc}*{A['peso']}*(1-{ded}-{A['cmv_buffet']})+{A['beb_attach']}*{A['beb_preco']}*(1-{ded}-{A['cmv_beb']}))"
             f"+{mc_cafe}+{mc_ev}-{fixos_tot}")
        c = B.cell(br, 2 + j, f); c.number_format = BRL
    br += 1
# reorganizar coluna C: a nota da coluna C some sob a tabela; ok

# =====================================================================
# CENÁRIOS (mês maduro, 3 cenários × 3 configurações)
# =====================================================================
S = wb.create_sheet("Cenarios")
setw(S, {"A": 40})
S["A1"] = "Cenários em mês maduro (todas as fases já em 100%, mês de 21 dias úteis)"; S["A1"].font = TITLE
S["A2"] = "Compara o que cada camada de produto acrescenta. Não depende do cenário ativo; usa a tabela de cenários das Premissas."
S["A2"].font = Font(name=F, italic=True)
combos = []
for sn, si in (("Pessimista", 0), ("Base", 1), ("Otimista", 2)):
    for cn, m, d in (("Fase 1", 0, 0), ("+ Marmitas", 1, 0), ("+ Dark kitchen e eventos", 1, 1)):
        combos.append((sn, si, cn, m, d))
for j in range(len(combos)):
    S.column_dimensions[L(2 + j)].width = 14
hdr_row(S, 4, ["Linha"] + [f"{sn}\n{cn}" for sn, _, cn, _, _ in combos])
S.row_dimensions[4].height = 32
sr = 5
SR = {}
def srow(key, label, ffn, fmt=BRL, bold=False):
    global sr
    S.cell(sr, 1, label).font = BOLD if bold else BLACK
    for j, (sn, si, cn, m, d) in enumerate(combos):
        cl = L(2 + j)
        c = S.cell(sr, 2 + j, ffn(cl, si, m, d)); c.number_format = fmt
        c.font = BOLD if bold else BLACK
    SR[key] = sr; sr += 1
first_scen = scen_first
srow("V", "Fator de volume", lambda cl, si, m, d: f"=Premissas!$B${first_scen+si}", "0.00x")
srow("CA", "Ajuste de CMV", lambda cl, si, m, d: f"=Premissas!$C${first_scen+si}", PCT)
srow("m", "Marmitas ligadas", lambda cl, si, m, d: m, "0")
srow("d", "Dark kitchen e eventos ligados", lambda cl, si, m, d: d, "0")
for k in ("m", "d"):
    for j in range(len(combos)):
        S.cell(SR[k], 2 + j).font = BLUE
srow("dias", "Dias úteis", lambda cl, si, m, d: f"=Equilibrio!{dias_med}", "0")
g = lambda k, cl: f"{cl}${SR[k]}"
srow("r_buffet", "Receita buffet + bebidas", lambda cl, si, m, d: f"={A['ref_dia']}*{g('V',cl)}*{g('dias',cl)}*({A['preco_kg']}*{A['peso']}+{A['beb_attach']}*{A['beb_preco']})")
srow("r_cafe", "Receita café", lambda cl, si, m, d: f"={A['cafe_dia']}*{g('V',cl)}*{g('dias',cl)}*{A['cafe_ticket']}")
srow("r_ev", "Receita eventos", lambda cl, si, m, d: f"={g('d',cl)}*{A['ev_receita']}*{g('V',cl)}")
srow("r_mar", "Receita marmitas", lambda cl, si, m, d: f"={g('m',cl)}*{A['mar_un_dia']}*{A['mar_dias']}*{A['mar_preco']}*{g('V',cl)}")
srow("r_dk", "Receita dark kitchen", lambda cl, si, m, d: f"={g('d',cl)}*{A['dk_ped_dia']}*{A['dk_dias']}*{A['dk_ticket']}*{g('V',cl)}")
srow("rb", "Receita bruta mensal", lambda cl, si, m, d: f"=SUM({cl}{SR['r_buffet']}:{cl}{SR['r_dk']})", bold=True)
srow("ded", "Impostos, cartão e apps", lambda cl, si, m, d:
     f"=-{cl}{SR['rb']}*({A['imposto']}+{A['taxa_cartao']})-({cl}{SR['r_mar']}*{A['mar_app']}+{cl}{SR['r_dk']}*{A['dk_app']})*{A['comissao_app']}")
cmv_buf_mix = (f"({A['preco_kg']}*{A['peso']}*{A['cmv_buffet']}+{A['beb_attach']}*{A['beb_preco']}*{A['cmv_beb']})"
               f"/({A['preco_kg']}*{A['peso']}+{A['beb_attach']}*{A['beb_preco']})")
srow("cmv", "CMV + embalagens", lambda cl, si, m, d:
     f"=-({cl}{SR['r_buffet']}*({cmv_buf_mix}+{g('CA',cl)})+{cl}{SR['r_cafe']}*({A['cmv_cafe']}+{g('CA',cl)})"
     f"+{cl}{SR['r_ev']}*({A['cmv_ev']}+{g('CA',cl)})+{cl}{SR['r_mar']}*({A['cmv_mar']}+{g('CA',cl)})+{cl}{SR['r_mar']}/{A['mar_preco']}*{A['mar_emb']}"
     f"+{cl}{SR['r_dk']}*({A['cmv_dk']}+{g('CA',cl)})+{cl}{SR['r_dk']}/{A['dk_ticket']}*{A['dk_emb']})")
srow("pess", "Pessoas (CLT + pró-labore)", lambda cl, si, m, d:
     f"=-({A['folha_f1']}+{A['prolabore']}+{g('m',cl)}*{A['mar_staff']}*{A['custo_extra']}+{g('d',cl)}*{A['dk_staff']}*{A['custo_extra']})")
srow("fix", "Custos fixos", lambda cl, si, m, d: f"=-({fixos_tot.replace('B','Equilibrio!B')}-{A['folha_f1']}-{A['prolabore']})")
srow("ebitda", "EBITDA mensal", lambda cl, si, m, d: f"=SUM({cl}{SR['rb']}:{cl}{SR['fix']})", bold=True)
srow("marg", "Margem EBITDA", lambda cl, si, m, d: f"=IF({cl}{SR['rb']}>0,{cl}{SR['ebitda']}/{cl}{SR['rb']},0)", PCT, True)
srow("anual", "Receita anualizada", lambda cl, si, m, d: f"={cl}{SR['rb']}*12")
srow("simples", "Cabe no Simples Nacional?", lambda cl, si, m, d: f'=IF({cl}{SR["anual"]}<={A["teto_simples"]},"Sim","Não: estourar teto")', "@")
srow("payb", "Meses para recuperar o investimento inicial", lambda cl, si, m, d:
     f'=IF({cl}{SR["ebitda"]}>0,({A["inv_total"]}+{g("m",cl)}*{A["mar_capex"]}+{g("d",cl)}*{A["dk_capex"]})/{cl}{SR["ebitda"]},"Não recupera")', "0.0")
S.cell(sr + 1, 1, "Payback simples: investimento ÷ EBITDA do mês maduro. Não considera o ramp-up; o Fluxo de Caixa mostra o caminho real.").font = Font(name=F, size=9, italic=True)

# =====================================================================
# RESUMO
# =====================================================================
RS = wb.create_sheet("Resumo", 0)
setw(RS, {"A": 56, "B": 20, "C": 64})
RS["A1"] = "Comuna | Cozinha Urbana — Resumo do plano financeiro"; RS["A1"].font = TITLE
RS["A2"] = f'="Cenário ativo: "&{A["cen"]}&"  ·  Regime: "&{A["regime"]}&"  ·  Versão 0.2, 05/12/2026, premissas estimadas (sem dados históricos ainda)"'
RS["A2"].font = Font(name=F, italic=True)
rr = 4
def rrow(label, formula, fmt=BRL, bold=False, note=""):
    global rr
    RS.cell(rr, 1, label).font = BOLD if bold else BLACK
    c = RS.cell(rr, 2, formula); c.number_format = fmt; c.font = GREEN if not bold else Font(name=F, bold=True, color="008000")
    if note:
        RS.cell(rr, 3, note).font = Font(name=F, size=9, color="555555")
    rr += 1
section(RS, rr, "Investimento", 3); rr += 1
rrow("CAPEX de implantação (com contingência)", f"={A['capex']}")
rrow("Pré-operacional (estoque, folha de treino, dezembro)", f"={A['preop']}")
rrow("Investimento total antes de abrir", f"={A['inv_total']}", bold=True)
rrow("Necessidade máxima de caixa da operação", f"={A['necess']}", bold=True, note="Investimento + capital de giro até a operação se pagar. O aporte da Aldeia soma o caixa mínimo.")
rrow("Capital de giro além do investimento", f"={A['giro']}")
rrow("Mês de maior aperto de caixa", f"={A['mes_vale']}", "@")
rrow("Payback do caixa acumulado", f"={A['payback']}", "@")
rr += 1
section(RS, rr, "Estrutura societária (Aldeia aporta por mútuo; CNPJ operador do Ricardinho)", 3); rr += 1
rrow("Aporte total da Aldeia (mútuo conversível)", f"={A['aporte_tot']}", bold=True, note="Aportado conforme o caixa precisa, mantendo o caixa mínimo.")
rrow("Mês de quitação do mútuo", f"={A['quit']}", "@")
rrow("Saldo devedor do mútuo em dez/28", f"={A['divida_fim']}")
rrow("Total recebido pela Aldeia em 2027–2028", f"={A['aldeia_rec']}", note="Cessão do espaço + participação pelo apoio administrativo + repagamento + 50% dos lucros.")
rrow("Total recebido pelo Ricardinho em 2027–2028", f"={A['ric_rec']}", note="Pró-labore (a partir do mês definido) + 50% dos lucros.")
rr += 1
section(RS, rr, "Resultado", 3); rr += 1
for lab, key, col, fmt in [
    ("Receita bruta 2027", "rb", T27, BRL), ("EBITDA 2027", "ebitda", T27, BRL), ("Margem EBITDA 2027", "ebitda_pct", T27, PCT),
    ("Receita bruta 2028", "rb", T28, BRL), ("EBITDA 2028", "ebitda", T28, BRL), ("Margem EBITDA 2028", "ebitda_pct", T28, PCT),
    ("Lucro líquido 2028", "ll", T28, BRL), ("Refeições por dia útil (média 2028)", "ref_dia_calc", T28, NUM),
]:
    rrow(lab, f"=DRE!{col}{R[key]}", fmt)
rr += 1
section(RS, rr, "Fase 1 · Ponto de equilíbrio", 3); rr += 1
rrow("Refeições por dia útil para empatar", f"={A['pe_dia']}", NUM, True)
rrow("Faturamento mensal de equilíbrio", f"={A['pe_rec']}")
rrow("Margem de segurança vs. premissa de maturidade", f"={A['marg_seg']}", PCT)
rr += 1
section(RS, rr, "Alertas", 3); rr += 1
rrow("Maior receita em 12 meses corridos", f"=MAX(DRE!{opcols[0]}{R['rb12']}:{opcols[-1]}{R['rb12']})")
rrow("Teto do Simples Nacional", f"={A['teto_simples']}")
rrow("Situação", f'=IF(MAX(DRE!{opcols[0]}{R["rb12"]}:{opcols[-1]}{R["rb12"]})>{A["teto_simples"]},"ATENÇÃO: receita passa do teto do Simples. Avaliar regime ou CNPJ separado.","Dentro do teto do Simples")', "@", True)

# gráfico receita x ebitda
ch2 = BarChart(); ch2.type = "col"; ch2.grouping = "clustered"
ch2.title = "Receita bruta e EBITDA mensais (R$)"; ch2.height = 8; ch2.width = 24
for key in ("rb", "ebitda"):
    ref_ = Reference(D, min_col=C0 + 1, max_col=C0 + NC - 1, min_row=R[key])
    ch2.add_data(ref_, from_rows=True, titles_from_data=False)
ch2.series[0].tx = None; ch2.series[1].tx = None
from openpyxl.chart.series import SeriesLabel
ch2.series[0].tx = SeriesLabel(v="Receita bruta"); ch2.series[1].tx = SeriesLabel(v="EBITDA")
ch2.set_categories(Reference(D, min_col=C0 + 1, max_col=C0 + NC - 1, min_row=4))
ch2.roundedCorners = False; ch2.legend.overlay = False; ch2.title.overlay = False
ch2.legend.position = "b"
ch2.x_axis.delete = False; ch2.y_axis.delete = False; ch2.y_axis.numFmt = '#,##0'
RS.add_chart(ch2, f"A{rr+2}")

# =====================================================================
# LEIA-ME
# =====================================================================
LM = wb.create_sheet("Leia-me", 1)
setw(LM, {"A": 4, "B": 120})
LM["B1"] = "Como usar este modelo"; LM["B1"].font = TITLE
lines = [
    ("Abas", True),
    ("Resumo: números-chave do cenário ativo (investimento, aporte, payback, resultado, equilíbrio, alertas).", False),
    ("Premissas: todas as entradas. Mude o cenário ativo no topo (Pessimista, Base, Otimista).", False),
    ("Equipe: quadro de pessoas da fase 1 e custo com encargos.", False),
    ("Investimento: orçamento de R$ 100 mil + itens que ficaram fora dele + pré-operacional.", False),
    ("DRE: 24 meses (jan/27 a dez/28) com ramp-up, sazonalidade e entrada das fases 2 (marmitas) e 3 (dark kitchen).", False),
    ("Fluxo de Caixa: caixa mês a mês, quanto os sócios precisam aportar e quando o investimento se paga.", False),
    ("Equilibrio: quantas refeições por dia o almoço precisa vender + tabela de sensibilidade volume × preço.", False),
    ("Cenarios: mês maduro em 3 cenários × 3 configurações (só fase 1, + marmitas, + dark kitchen).", False),
    ("", False),
    ("Convenção de cores", True),
    ("Texto azul = entrada editável. Preto = fórmula. Verde = puxa de outra aba. Fundo amarelo = premissa-chave ainda não validada.", False),
    ("", False),
    ("O que precisamos da operação anterior para calibrar (pedir ao Ricardinho)", True),
    ("1. Faturamento mensal dos últimos 12 a 24 meses, separado em buffet, bebidas e café.", False),
    ("2. Refeições por dia (média, dia mais forte e mais fraco da semana) e meses fracos do ano.", False),
    ("3. Preço do quilo atual, peso médio do prato e preço/tíquete do café.", False),
    ("4. CMV mensal (compras de insumos) ou pelo menos o gasto mensal com fornecedores.", False),
    ("5. Folha: funções, quantidade de pessoas e salários; quem fica no time novo.", False),
    ("6. Contas de energia, gás e água dos últimos 3 meses; aluguel, condomínio e IPTU.", False),
    ("7. Regime tributário e alíquota efetiva paga; taxas de cartão e vouchers.", False),
    ("8. Mensalidade dos sistemas atuais (Cloudify e outros).", False),
    ("9. Lista de equipamentos e móveis que ficam no ponto e em que estado.", False),
    ("", False),
    ("Limitações desta versão", True),
    ("Premissas de mercado estimadas, não cotadas. Sem financiamento bancário. Imposto como alíquota efetiva única (Simples).", False),
    ("Se a receita passar de R$ 4,8 mi/ano, a empresa sai do Simples e a carga muda: ver alerta no Resumo. Isso pesa na estrutura societária (CNPJ separado para a dark kitchen, por exemplo).", False),
]
lr = 3
for t, b in lines:
    c = LM.cell(lr, 2, t); c.font = BOLD if b else BLACK
    c.alignment = Alignment(wrap_text=True)
    lr += 1

for ws in wb.worksheets:
    ws.sheet_view.showGridLines = False
wb.save(OUT)
print("ok", OUT)
