"""Gera os arquivos do logotipo da Comuna em SVG (vetor puro, texto convertido em curvas).

Uso: python3 gerar_logo.py <pasta_das_fontes> <pasta_de_saida>
Fontes (Google Fonts, licença OFL): Anton Regular (Anton.ttf) e Jost Medium (Jost500.ttf).
"""
import math, random, sys, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

FONTES, SAIDA = sys.argv[1], sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)

CORES = dict(carvao="#2B2724", creme="#F1E6D2", terracota="#B8492B", oliva="#5E6B32")

def texto(fonte, s, tamanho, x0=0.0, baseline=0.0, tracking=0.0, sx=1.0):
    """Converte texto em path SVG. Retorna (d, largura, bounds, posições x de cada letra)."""
    f = TTFont(fonte)
    gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    esc = tamanho / upm
    pen = SVGPathPen(gs); bp = BoundsPen(gs)
    x = x0; xs = []
    for i, ch in enumerate(s):
        g = cmap[ord(ch)]
        xs.append(x)
        if ch != " ":
            t = (esc * sx, 0, 0, -esc, x, baseline)
            gs[g].draw(TransformPen(pen, t)); gs[g].draw(TransformPen(bp, t))
        x += f["hmtx"][g][0] * esc * sx + (tracking if i < len(s) - 1 else 0)
    xs.append(x)
    return pen.getCommands(), x - x0, bp.bounds, xs

def pincelada(x0, x1, y, h, seed=4):
    """Traço de pincel irregular (polígono com bordas tremidas e pontas afinando)."""
    rnd = random.Random(seed); n = 60
    top, bot = [], []
    for i in range(n + 1):
        t = i / n; x = x0 + (x1 - x0) * t
        # corpo cheio com pontas arredondadas e levemente desfiadas
        taper = (math.sin(math.pi * t) ** 0.18) * (1 - 0.15 * t)
        inc = -h * 0.35 * (t - 0.5)  # leve subida para a direita
        top.append((x, y + inc - h / 2 * taper + rnd.uniform(-h * .06, h * .06)))
        bot.append((x, y + inc + h / 2 * taper + rnd.uniform(-h * .09, h * .04)))
    # fiapos na ponta direita
    pts = top + bot[::-1]
    return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + "Z"

def textura(w, h, seed=11, densidade=0.0022):
    """Falhas de carimbo como geometria (círculos irregulares) para usar como máscara."""
    rnd = random.Random(seed); out = []
    for _ in range(int(w * h * densidade)):
        cx, cy = rnd.uniform(0, w), rnd.uniform(0, h)
        r = rnd.choice([0.7, 1.0, 1.0, 1.4, 1.9, 2.8, 4.0]) * (w / 900)
        k = rnd.randint(5, 8); pts = []
        for j in range(k):
            a = 2 * math.pi * j / k; rr = r * rnd.uniform(.6, 1.3)
            pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
        out.append("M" + " L".join(pts) + "Z")
    # alguns arranhões
    for _ in range(int(w * h * densidade / 25)):
        x, y = rnd.uniform(0, w), rnd.uniform(0, h); L = rnd.uniform(8, 30) * (w / 900); a = rnd.uniform(-.4, .4)
        x2, y2 = x + L * math.cos(a), y + L * math.sin(a); e = .7 * (w / 900)
        out.append(f"M{x:.1f},{y:.1f} L{x2:.1f},{y2:.1f} L{x2:.1f},{y2+e:.1f} L{x:.1f},{y+e:.1f}Z")
    return " ".join(out)

# --- geometria base ---------------------------------------------------------
ANTON = os.path.join(FONTES, "Anton.ttf"); JOST = os.path.join(FONTES, "Jost500.ttf")
CAP = 300  # tamanho do COMUNA
d_word, w_word, b_word, xs = texto(ANTON, "COMUNA", CAP, 0, CAP * 0.92, tracking=10, sx=1.12)
wx0, wy0, wx1, wy1 = b_word
# traço sob "MUN" (letras 2 a 4)
sx0 = xs[2] - CAP * 0.04; sx1 = xs[5] + CAP * 0.02
stroke_h = CAP * 0.13; stroke_y = wy1 + CAP * 0.05 + stroke_h / 2
d_stroke = pincelada(sx0, sx1, stroke_y, stroke_h)
# descritor com a mesma largura do COMUNA
DESC = "COZINHA URBANA"; desc_size = CAP * 0.17
_, w0, _, _ = texto(JOST, DESC, desc_size)
trk = ((wx1 - wx0) - w0) / (len(DESC) - 1)
desc_base = stroke_y + stroke_h / 2 + CAP * 0.27
d_desc, _, b_desc, _ = texto(JOST, DESC, desc_size, wx0, desc_base, tracking=trk)

def svg(w, h, corpo, vb_x=0, vb_y=0, bg=None):
    fundo = f'<rect x="{vb_x}" y="{vb_y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb_x:.1f} {vb_y:.1f} {w:.1f} {h:.1f}" '
            f'width="{w:.0f}" height="{h:.0f}">{fundo}{corpo}</svg>\n')

M = CAP * 0.16  # margem (respiro mínimo é a altura do "O"; aqui usamos margem menor para recorte)

def principal(cor_txt, cor_traco, texturizado=False, bg=None, nome=""):
    x0, y0 = wx0 - M, wy0 - M; x1, y1 = wx1 + M, b_desc[3] + M
    w, h = x1 - x0, y1 - y0
    mask = defs = ""
    if texturizado:
        defs = (f'<defs><mask id="t" maskUnits="userSpaceOnUse" x="{x0}" y="{y0}" width="{w}" height="{h}">'
                f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" fill="#fff"/>'
                f'<path transform="translate({x0},{y0})" d="{textura(w, h)}" fill="#000"/></mask></defs>')
        mask = ' mask="url(#t)"'
    corpo = (f'{defs}<path d="{d_word}" fill="{cor_txt}"{mask}/><path d="{d_stroke}" fill="{cor_traco}"/>'
             f'<path d="{d_desc}" fill="{cor_txt}"/>')
    return svg(w, h, corpo, x0, y0, bg)

def compacta(cor_txt, cor_traco, bg=None):
    x0, y0 = wx0 - M, wy0 - M; x1, y1 = wx1 + M, stroke_y + stroke_h + M
    w, h = x1 - x0, y1 - y0
    return svg(w, h, f'<path d="{d_word}" fill="{cor_txt}"/><path d="{d_stroke}" fill="{cor_traco}"/>', x0, y0, bg)

def selo(cor, cor_traco, bg=None):
    R = 300; cx = cy = R
    dC, wC, bC, _ = texto(ANTON, "C", 400, sx=1.12)
    cw = bC[2] - bC[0]; ch = bC[3] - bC[1]
    tx = cx - cw / 2 - bC[0]; ty = cy - ch / 2 - bC[1] - 28
    trc = pincelada(cx - 120, cx + 105, cy + ch / 2 - 28 + 52, 42, seed=9)
    anel = (f'<circle cx="{cx}" cy="{cy}" r="{R-14}" fill="none" stroke="{cor}" stroke-width="22"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R-50}" fill="none" stroke="{cor}" stroke-width="5"/>')
    corpo = f'{anel}<g transform="translate({tx:.1f},{ty:.1f})"><path d="{dC}" fill="{cor}"/></g><path d="{trc}" fill="{cor_traco}"/>'
    return svg(2 * R, 2 * R, corpo, 0, 0, bg)

C = CORES
arquivos = {
    "comuna-logo-principal-carvao.svg": principal(C["carvao"], C["terracota"]),
    "comuna-logo-principal-creme.svg": principal(C["creme"], C["terracota"]),
    "comuna-logo-principal-carvao-textura.svg": principal(C["carvao"], C["terracota"], True),
    "comuna-logo-principal-creme-textura.svg": principal(C["creme"], C["terracota"], True),
    "comuna-logo-principal-mono-preto.svg": principal("#000000", "#000000"),
    "comuna-logo-principal-mono-branco.svg": principal("#FFFFFF", "#FFFFFF"),
    "comuna-logo-compacta-carvao.svg": compacta(C["carvao"], C["terracota"]),
    "comuna-logo-compacta-creme.svg": compacta(C["creme"], C["terracota"]),
    "comuna-logo-compacta-creme-sobre-terracota.svg": compacta(C["creme"], C["creme"], C["terracota"]),
    "comuna-selo-carvao.svg": selo(C["carvao"], C["terracota"]),
    "comuna-selo-creme.svg": selo(C["creme"], C["terracota"]),
    "comuna-selo-mono-preto.svg": selo("#000000", "#000000"),
    "comuna-avatar-redes.svg": selo(C["creme"], C["terracota"], C["carvao"]),
}
for nome, conteudo in arquivos.items():
    open(os.path.join(SAIDA, nome), "w").write(conteudo)
print("\n".join(arquivos))
