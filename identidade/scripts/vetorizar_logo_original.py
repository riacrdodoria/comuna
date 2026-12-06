"""Vetoriza o logotipo original da Comuna, como definido no concept book (painel 01_identidade).

Uso: python3 vetorizar_logo_original.py <01_identidade.png> <camadas.json>
Saída: JSON com as camadas em path SVG (palavra com textura, palavra limpa, descritor,
traço terracota e a letra C) e as caixas de cada uma, em unidades do recorte original.
Requer: potracer, opencv-python-headless, numpy.
"""
import sys, json
import numpy as np, cv2, potrace

src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
X0, Y0 = 990, 380
crop = im[Y0:600, X0:1500]            # versão carvão sobre creme do painel
UP = 6
big = cv2.resize(crop, None, fx=UP, fy=UP, interpolation=cv2.INTER_CUBIC)
hsv = cv2.cvtColor(big, cv2.COLOR_BGR2HSV)
gray = cv2.cvtColor(big, cv2.COLOR_BGR2GRAY)
h, s, v = cv2.split(hsv)

dark = (gray < 110).astype(np.uint8)
terra = (((h < 15) | (h > 170)) & (s > 120) & (v > 90)).astype(np.uint8)

def morf(mask, k):
    ker = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k, k))
    m = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, ker)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, ker)

def suave(mask, blur):
    return (cv2.GaussianBlur(mask.astype(np.float32), (0, 0), blur) > 0.5).astype(np.uint8)

traco = suave(morf(terra, 15), 4.0)
dark = dark * (1 - cv2.dilate(traco, np.ones((13, 13), np.uint8)))  # o terracota também é escuro
ys, xs = np.nonzero(traco)
t_top, t_bot = ys.min(), ys.max()

# separa palavra (acima do traço) e descritor (abaixo)
palavra = dark.copy(); palavra[t_bot:, :] = 0
descr = dark.copy(); descr[:t_bot + 4 * UP, :] = 0  # ignora sobras escuras na borda do traço
pal_textura = suave(palavra, 2.0)
pal_limpa = suave(morf(palavra, 31), 6.0)
descritor = suave(descr, 1.5)

# Decisão de 06/12: normalizar a altura das letras. No original, M, U, N e A eram mais curtos
# embaixo (para caber o traço só sob "MUN"). Cada letra é esticada só na parte reta do meio
# (as curvas e pontas ficam intactas) até a linha de base comum.
def normalizar_alturas(limpa, texturas):
    n, lab, st, _ = cv2.connectedComponentsWithStats(limpa)
    letras = sorted([i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 5000], key=lambda i: st[i, 0])
    topo = int(np.median([st[i, 1] for i in letras]))
    base = int(np.median(sorted([st[i, 1] + st[i, 3] for i in letras])[-2:]))  # as mais longas (C e O)
    saidas = [np.zeros_like(limpa) for _ in [limpa] + texturas]
    for i in letras:
        x, y, w, hh = st[i, :4]
        x0, x1 = max(0, x - 6), min(limpa.shape[1], x + w + 6)
        y1 = y + hh
        alvo = base - y                     # nova altura (topo fica onde está)
        for k, m in enumerate([limpa] + texturas):
            reg = m[y:y1, x0:x1]
            if alvo <= hh + 2:
                saidas[k][y:y1, x0:x1] |= reg
                continue
            c0, c1 = int(hh * 0.35), int(hh * 0.62)   # faixa reta do meio
            meio = cv2.resize(reg[c0:c1], (x1 - x0, (c1 - c0) + (alvo - hh)), interpolation=cv2.INTER_NEAREST)
            nova = np.vstack([reg[:c0], meio, reg[c1:]])
            saidas[k][y:y + nova.shape[0], x0:x1] |= nova
    return saidas

pal_limpa, pal_textura = normalizar_alturas(pal_limpa, [pal_textura])

# letra C = primeiro componente da palavra limpa (da esquerda para a direita)
n, lab, stats, _ = cv2.connectedComponentsWithStats(pal_limpa)
comps = sorted([i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] > 5000], key=lambda i: stats[i, cv2.CC_STAT_LEFT])
letra_c = (lab == comps[0]).astype(np.uint8)
letra_c_tex = pal_textura * (cv2.dilate(letra_c, np.ones((25, 25), np.uint8)))

def trace(mask, turd):
    path = potrace.Bitmap(~mask.astype(bool)).trace(turdsize=turd, alphamax=1.0, opticurve=True, opttolerance=0.4)
    d = []
    for c in path:
        d.append(f"M{c.start_point.x/UP:.2f},{c.start_point.y/UP:.2f}")
        for sg in c.segments:
            if sg.is_corner:
                d.append(f"L{sg.c.x/UP:.2f},{sg.c.y/UP:.2f}L{sg.end_point.x/UP:.2f},{sg.end_point.y/UP:.2f}")
            else:
                d.append(f"C{sg.c1.x/UP:.2f},{sg.c1.y/UP:.2f} {sg.c2.x/UP:.2f},{sg.c2.y/UP:.2f} {sg.end_point.x/UP:.2f},{sg.end_point.y/UP:.2f}")
        d.append("Z")
    return "".join(d)

def caixa(mask):
    ys, xs = np.nonzero(mask)
    return [xs.min() / UP, ys.min() / UP, xs.max() / UP, ys.max() / UP]

dados = {
    "fonte": "referencias/concept-book/imagens/01_identidade.png, recorte x=990..1500, y=380..600",
    "palavra_textura": trace(pal_textura, 25), "palavra_limpa": trace(pal_limpa, 200),
    "descritor": trace(descritor, 20), "traco": trace(traco, 200),
    "c_limpo": trace(letra_c, 200), "c_textura": trace(letra_c_tex, 25),
    "caixa_palavra": caixa(pal_limpa), "caixa_descritor": caixa(descritor),
    "caixa_traco": caixa(traco), "caixa_c": caixa(letra_c),
    # linha de base real das letras (ignora respingos isolados)
    "base_palavra": float(np.nonzero(pal_limpa.sum(axis=1) > pal_limpa.shape[1] * 0.02)[0].max() / UP),
}
json.dump(dados, open(out, "w"))
print({k: (len(v) if isinstance(v, str) else v) for k, v in dados.items()})
