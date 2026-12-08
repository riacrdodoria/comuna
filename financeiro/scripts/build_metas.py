"""Gera financeiro/metas/metas-por-linha.xlsx (metas por linha de receita).
Uso: python3 financeiro/scripts/build_metas.py <saida.xlsx> <mensal.csv>"""
import csv, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

out, mensal = sys.argv[1], sys.argv[2]
F = "Arial"
BLUE = Font(name=F, color="1F4E9E"); BLACK = Font(name=F); BOLD = Font(name=F, bold=True)
H = Font(name=F, bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="7A3B2E")
YF = PatternFill("solid", fgColor="FFF6D6"); GF = PatternFill("solid", fgColor="EAF2E3")
NOTE = Font(name=F, size=9, color="555555"); TITLE = Font(name=F, bold=True, size=14)
BRL = '"R$" #,##0'; BRL2 = '"R$" #,##0.00'; PCT = "0.0%"; NUM = "#,##0"
TOP = Border(top=Side(style="thin"))
wb = Workbook()

# ---------------- Metas ----------------
S = wb.active; S.title = "Metas"
S.column_dimensions["A"].width = 46
for col in "BCDEFGH": S.column_dimensions[col].width = 15
S.column_dimensions["I"].width = 70
S["A1"] = "Comuna · Metas por linha de receita (mês maduro)"; S["A1"].font = TITLE
S["A2"] = "Azul = editável. Tudo em fórmula. Valores históricos da Oca com os estornos de abr–mai/26 tratados como venda (convenção do projeto)."; S["A2"].font = NOTE

r = 4
def hdr(cols):
    global r
    for i, t in enumerate(cols, 1):
        c = S.cell(r, i, t); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, vertical="center")
    r += 1
P = {}
def inp(key, label, val, fmt, note=""):
    global r
    S.cell(r, 1, label).font = BLACK
    c = S.cell(r, 2, val); c.font = BLUE; c.fill = YF; c.number_format = fmt
    if note: S.cell(r, 9, note).font = NOTE
    P[key] = f"$B${r}"; r += 1

hdr(["Premissas gerais", "Valor", "", "", "", "", "", "", "Fonte / observação"])
inp("imp", "Imposto (Simples, alíquota efetiva)", 0.10, PCT, "Mesma premissa do modelo financeiro. Confirmar com contador.")
inp("cart", "Taxa de cartão/PIX/voucher", 0.022, PCT, "Modelo financeiro.")
inp("app", "Comissão do iFood (plano Entrega)", 0.262, PCT, "23% + 3,2% de pagamento (estudo de delivery).")
inp("dias", "Dias úteis por mês (seg–sex)", 21, NUM, "Oca só abre seg–sex.")
inp("lucro_alvo", "Lucro operacional que define um 'bom negócio' (R$/mês)", 30000, BRL, "Sugestão: ~R$ 30 mil/mês paga o aporte (~R$ 300 mil) em ~10 meses de maturidade e dá ~R$ 15 mil/mês para cada lado depois. Mude à vontade.")
r += 1

hdr(["Custos fixos por mês", "Hoje", "Renegociado", "", "", "", "", "", ""])
fix_rows = []
def fixrow(label, hoje, reneg, note=""):
    global r
    S.cell(r, 1, label).font = BLACK
    for col, v in ((2, hoje), (3, reneg)):
        c = S.cell(r, col, v); c.font = BLUE; c.fill = YF; c.number_format = BRL
    if note: S.cell(r, 9, note).font = NOTE
    fix_rows.append(r); r += 1
fixrow("Cessão do térreo (aluguel + IPTU/condomínio)", 24500, 17500, "Hoje R$ 15 mil de aluguel + ~R$ 9,5 mil. Renegociado = meta do Dr. Alberto (aluguel R$ 8 mil) + encargos.")
fixrow("Folha CLT da fase 1 (10 pessoas, com encargos)", 39400, 39400, "Aba Equipe do modelo financeiro.")
fixrow("Pró-labore do Ricardinho", 7000, 7000, "Modelo financeiro (a partir de jul/27).")
fixrow("Contas, sistemas, contador, marketing, manutenção", 16800, 16800, "Soma dos fixos do modelo, sem a cessão.")
S.cell(r, 1, "Total de fixos (antes das linhas novas)").font = BOLD
for col in "BC":
    c = S.cell(r, " BC".index(col) + 1, f"=SUM({col}{fix_rows[0]}:{col}{fix_rows[-1]})"); c.font = BOLD; c.number_format = BRL; c.border = TOP
FIXT = r; r += 1
inp("staff", "Custo de cada pessoa a mais (salário R$ 2,4 mil + encargos + VT)", "=2400*1.37+350", BRL, "Para marmitas, congelados, barista extra.")
S.cell(r, 1, "Cenário de cessão usado nas metas").font = BOLD
c = S.cell(r, 2, "Renegociado"); c.font = BLUE; c.fill = YF
S.cell(r, 9, "Escreva Hoje ou Renegociado.").font = NOTE
P["cen"] = f"$B${r}"; r += 1
S.cell(r, 1, "Fixos do cenário").font = BOLD
c = S.cell(r, 2, f'=IF({P["cen"]}="Hoje",B{FIXT},C{FIXT})'); c.number_format = BRL; c.font = BOLD
P["fix"] = f"$B${r}"; r += 2

# --------- Economia de cada linha ---------
hdr(["Economia por unidade", "Preço balcão", "CMV %", "Embalagem", "% pelo iFood", "Preço no app (+%)", "Outros custos %", "Contribuição por unidade", "Leitura"])
L = {}
def econ(key, label, preco, cmv, emb, app_share, markup, outros, note):
    global r
    S.cell(r, 1, label).font = BLACK
    for col, v, fmt in ((2, preco, BRL2), (3, cmv, PCT), (4, emb, BRL2), (5, app_share, PCT), (6, markup, PCT), (7, outros, PCT)):
        c = S.cell(r, col, v); c.font = BLUE; c.fill = YF; c.number_format = fmt
    f = (f"=(B{r}*(1-{P['imp']}-{P['cart']}-C{r}-G{r})-D{r})*(1-E{r})"
         f"+(B{r}*(1+F{r})*(1-{P['imp']}-{P['app']}-C{r}-G{r})-D{r})*E{r}")
    c = S.cell(r, 8, f); c.number_format = BRL2; c.font = BOLD; c.fill = GF
    S.cell(r, 9, note).font = NOTE
    L[key] = r; r += 1
econ("alm", "Almoço (buffet + bebida), por cliente", 37, 0.33, 0, 0, 0, 0, "Tíquete do almoço da Oca ~R$ 37 (R$ 86,48/kg). CMV 32% buffet / 40% bebida.")
econ("cafe", "Café da entrada / praça, por tíquete", 17, 0.30, 0, 0, 0, 0, "Tíquete do café da Oca ~R$ 17 (café + pão de queijo/bolo).")
econ("mar", "Marmita do dia (balcão, geladeira, iFood almoço)", 28, 0.36, 2.5, 0.5, 0.15, 0, "Oca vendia a R$ 27,90; concorrentes no iFood R$ 19,90–39,90. No app, preço 15% maior para cobrir a comissão.")
econ("fit", "Marmita fit / congelada / bloco, por unidade", 29, 0.36, 3.0, 0.5, 0.15, 0, "Pacotes de 10 no iFood: R$ 17 (Liv Up) a R$ 38 (FAST GOOD); Eat and Fit R$ 20 no pacote de 15. Madero R$ 24–37.")
econ("cb", "Coffee break, por pessoa", 38, 0.35, 0, 0, 0, 0.08, "ALEP paga R$ 36,50–43; Kaminski R$ 47,20. 8% de entrega, louça e montagem.")
S.cell(r, 1, "Contribuição = preço menos imposto, cartão (ou comissão do app), CMV, embalagem. É o que sobra para pagar os fixos.").font = NOTE
r += 2

# --------- Metas ---------
hdr(["Volume por linha", "Oca hoje", "Oca 2025", "Empata", "Bom negócio", "Ótimo", "Dias/mês", "Unidade", "Por que esse número"])
V = {}
def vol(key, label, hoje, y25, emp, bom, oti, dias, unid, note):
    global r
    S.cell(r, 1, label).font = BLACK
    for col, v in ((2, hoje), (3, y25)):
        c = S.cell(r, col, v); c.number_format = NUM
    for col, v in ((4, emp), (5, bom), (6, oti)):
        c = S.cell(r, col, v); c.font = BLUE; c.fill = YF; c.number_format = NUM
    c = S.cell(r, 7, dias); c.font = BLUE; c.fill = YF
    S.cell(r, 8, unid).font = NOTE
    S.cell(r, 9, note).font = NOTE; S.cell(r, 9).alignment = Alignment(wrap_text=True)
    V[key] = r; r += 1
vol("alm", "Almoços por dia", 90, 113, 130, 140, 155, f"={P['dias']}", "por dia útil", "Oca 2025 ~113 almoços/dia (cupons menos cafés; inclui o evento de mar/25); pico orgânico ~140. Hoje ~90 (jun–nov/26). O prédio perdeu 108 pessoas desde set/25.")
vol("cafe", "Cafés por dia (entrada + praça)", 25, 42, 55, 90, 120, f"={P['dias']}", "tíquetes/dia", "Oca 2025 ~42/dia, hoje ~25. Café na praça e mercearia puxam público de fora (Centro Cívico).")
vol("mar", "Marmitas do dia por dia", 6, 6, 40, 80, 130, 22, "unid./dia", "Oca vendia ~120/mês sem esforço. 80/dia = 1/15 do Mr. Piggy (1.200/dia). Seg–sex + alguns sábados no iFood.")
vol("fit", "Fit / congelados por dia", 0, 0, 25, 70, 100, 30, "unid./dia", "Todo dia (geladeira + loja própria no iFood 8h–22h). 70/dia ≈ 7 pacotes de 10.")
vol("cb", "Coffee break: pessoas por mês", 120, 120, 300, 700, 1000, 1, "pessoas/mês", "Oca: 75 eventos em ~24 meses ≈ R$ 4,6 mil/mês ≈ 120 pessoas. 700 = ~30 eventos de 25 pessoas, ou Aldeia + 1 contrato público.")
S.cell(r, 1, "Pessoas a mais na equipe").font = BLACK
for col, v in ((4, 1), (5, 4), (6, 6)):
    c = S.cell(r, col, v); c.font = BLUE; c.fill = YF
S.cell(r, 9, "Empata: 1 na produção de marmitas. Bom: +2 produção/embalagem, +1 barista, +1 entrega de coffee. Ótimo: +2.").font = NOTE
STAFF = r; r += 2

hdr(["Resultado do mês maduro", "", "", "Empata", "Bom negócio", "Ótimo", "", "", ""])
def res(label, fn, fmt=BRL, bold=False):
    global r
    S.cell(r, 1, label).font = BOLD if bold else BLACK
    for col in "DEF":
        c = S.cell(r, " ABCDEF".index(col), fn(col)); c.number_format = fmt
        if bold: c.font = BOLD
    rr = r; r += 1; return rr
rev = {}
rev["alm"] = res("Receita almoço", lambda c: f"={c}{V['alm']}*$G{V['alm']}*$B{L['alm']}")
rev["cafe"] = res("Receita café", lambda c: f"={c}{V['cafe']}*$G{V['cafe']}*$B{L['cafe']}")
rev["mar"] = res("Receita marmitas do dia", lambda c: f"={c}{V['mar']}*$G{V['mar']}*$B{L['mar']}*(1+$E{L['mar']}*$F{L['mar']})")
rev["fit"] = res("Receita fit / congelados", lambda c: f"={c}{V['fit']}*$G{V['fit']}*$B{L['fit']}*(1+$E{L['fit']}*$F{L['fit']})")
rev["cb"] = res("Receita coffee break", lambda c: f"={c}{V['cb']}*$G{V['cb']}*$B{L['cb']}")
RT = res("Receita total", lambda c: f"=SUM({c}{rev['alm']}:{c}{rev['cb']})", bold=True)
con = {}
for k, lab in (("alm", "almoço"), ("cafe", "café"), ("mar", "marmitas do dia"), ("fit", "fit / congelados"), ("cb", "coffee break")):
    con[k] = res(f"Contribuição {lab}", lambda c, k=k: f"={c}{V[k]}*$G{V[k]}*$H{L[k]}")
CT = res("Contribuição total", lambda c: f"=SUM({c}{con['alm']}:{c}{con['cb']})", bold=True)
FX = res("Fixos + equipe extra", lambda c: f"=-({P['fix']}+{c}{STAFF}*{P['staff']})")
EB = res("Lucro operacional (EBITDA)", lambda c: f"={c}{CT}+{c}{FX}", bold=True)
res("Margem", lambda c: f"=IF({c}{RT}>0,{c}{EB}/{c}{RT},0)", PCT)
res("Diferença para o lucro-alvo", lambda c: f"={c}{EB}-{P['lucro_alvo']}")
r += 1
hdr(["Quanto vale +1 por dia em cada linha", "R$/mês", "", "", "", "", "", "", ""])
for k, lab in (("alm", "+1 almoço por dia"), ("cafe", "+1 café por dia"), ("mar", "+1 marmita do dia por dia"), ("fit", "+1 fit/congelado por dia"), ("cb", "+1 pessoa de coffee break por mês")):
    S.cell(r, 1, lab).font = BLACK
    c = S.cell(r, 2, f"=$G{V[k]}*$H{L[k]}"); c.number_format = BRL
    r += 1
S.cell(r, 1, "Use para trocar uma linha por outra: ex. 10 cafés a mais por dia valem ~R$ 2 mil/mês de contribuição.").font = NOTE

# ---------------- Histórico ----------------
Hs = wb.create_sheet("Historico")
Hs["A1"] = "Oca mês a mês (Cloudfy). Abr–jun/26 ajustados: estornos em lote tratados como venda."; Hs["A1"].font = BOLD
cols = ["Mês", "Faturamento", "Dias úteis", "Cupons/dia", "Cafés/dia", "Almoços/dia (cupons − cafés)", "Tíquete médio", "Observação"]
for i, t in enumerate(cols, 1):
    c = Hs.cell(3, i, t); c.font = H; c.fill = HF
adj = {"2026-04": (93458, 127, 27), "2026-05": (87502, 127, 23), "2026-06": (82007, 109, 20)}
obs = {"2025-03": "Evento Octagon/Red Bull (~R$ 35 mil não orgânico)", "2025-09": "Sai My Side (13 pessoas)",
       "2025-10": "Saem Uber e Frenet (69 pessoas)", "2025-11": "Café despenca (−39%)", "2026-05": "Saem Alfama e Finfix (26 pessoas)",
       "2026-09": "Feriado 7/09 (fechado 7–9/09)"}
rr = 4
for row in csv.DictReader(open(mensal)):
    m = row["mes"]; fat = float(row["faturamento"]); cd = float(row["cupons_por_dia"]); caf = float(row["cafes_por_dia"])
    if m in adj: fat, cd, caf = adj[m]
    Hs.cell(rr, 1, m)
    Hs.cell(rr, 2, fat).number_format = BRL
    Hs.cell(rr, 3, int(row["dias_uteis"]))
    Hs.cell(rr, 4, cd).number_format = "0.0"
    Hs.cell(rr, 5, caf).number_format = "0.0"
    Hs.cell(rr, 6, f"=D{rr}-E{rr}").number_format = "0.0"
    Hs.cell(rr, 7, f"=B{rr}/(D{rr}*C{rr})").number_format = BRL2
    Hs.cell(rr, 8, obs.get(m, "") + (" (ajustado)" if m in adj else ""))
    rr += 1
Hs.column_dimensions["A"].width = 10
for col in "BCDEFG": Hs.column_dimensions[col].width = 16
Hs.column_dimensions["H"].width = 48
Hs.cell(rr + 1, 1, "Médias").font = BOLD
Hs.cell(rr + 2, 1, "2025"); Hs.cell(rr + 3, 1, "jun–nov/26")
for col in "BDEF":
    Hs[f"{col}{rr+2}"] = f"=AVERAGE({col}5:{col}16)"
    Hs[f"{col}{rr+3}"] = f"=AVERAGE({col}22:{col}27)"
    for x in (rr + 2, rr + 3): Hs[f"{col}{x}"].number_format = BRL if col == "B" else "0.0"

# ---------------- Referências ----------------
R = wb.create_sheet("Referencias")
R.column_dimensions["A"].width = 34; R.column_dimensions["B"].width = 90
refs = [("Linha", "Referência de mercado (pesquisas do projeto, 06–07/12/2026)"),
        ("Marmita do dia", "Mr. Piggy: >1.200 marmitas/dia, R$ 19,90–30,90, raio 5 km, seg–sáb 10h–14h15. Cozinhas multimarca: Rua da Paz 665 (3 marcas), Marmitaria Caseira a 500 m (3 marcas), R$ 19,90–39,90."),
        ("Fit / congelados", "Liv Up R$ 14,50–16 (110 g), pacote 10 a R$ 17/un; FAST GOOD R$ 38/un; Eat and Fit pacote 15 por R$ 299; Pratos Prontos Madero a 300 m (350 g R$ 24–37). Ninguém vende blocos perto."),
        ("Coffee break", "Só 3 lojas no iFood a partir da Aldeia. ALEP (500 m): R$ 612 mil/ano em alimentação de eventos, R$ 36,50–43/pessoa. Câmara, Defensoria e AMEP também licitam. Cenários do estudo: R$ 11,5k a R$ 33k/mês sem ata."),
        ("Café", "Oca 2025 ~42 cafés/dia; hoje ~25. Hipótese do Ricardinho: parte do café era cobrada só na maquininha (café real pode ser maior)."),
        ("Almoço", "Oca 2025 ~113 almoços/dia (pico orgânico ~140); queda veio de 108 pessoas que saíram do prédio (set/25 e mai/26)."),
        ]
for i, (a, b) in enumerate(refs, 1):
    R.cell(i, 1, a).font = BOLD if i == 1 else BLACK
    R.cell(i, 2, b).alignment = Alignment(wrap_text=True)
wb.save(out)
print("ok", out)
