"""Gera os arquivos do logotipo da Comuna a partir do logo original do concept book.

O desenho vem de `logo-original-camadas.json`, criado por `vetorizar_logo_original.py`
(vetorização do painel 01_identidade). Este script só monta as versões e as cores.

Uso: python3 gerar_logo.py <camadas.json> <pasta_saida_svg>
"""
import json, os, sys

camadas, SAIDA = json.load(open(sys.argv[1])), sys.argv[2]
os.makedirs(SAIDA, exist_ok=True)
C = dict(carvao="#2B2724", creme="#F1E6D2", terracota="#B8492B")

px0, py0, px1, py1 = camadas["caixa_palavra"]
dx0, dy0, dx1, dy1 = camadas["caixa_descritor"]
tx0, ty0, tx1, ty1 = camadas["caixa_traco"]
ALT = py1 - py0           # altura da palavra
M = ALT * 0.25            # margem do arquivo

# Decisão de 06/12: o traço terracota passa a sublinhar a palavra toda (no concept book ficava só sob "MUN").
# Mesmo pincel do original, esticado na horizontal até a largura de COMUNA, logo abaixo das letras.
base = camadas["base_palavra"]
TL0, TL1 = px0 + ALT * 0.02, px1 - ALT * 0.02
sx = (TL1 - TL0) / (tx1 - tx0)
ty_novo = base + ALT * 0.04
TRACO_T = f"matrix({sx:.5f},0,0,1,{TL0 - tx0 * sx:.3f},{ty_novo - ty0:.3f})"
ty0, ty1 = ty_novo, ty_novo + (camadas["caixa_traco"][3] - camadas["caixa_traco"][1])
tx0, tx1 = TL0, TL1
# descritor desce para manter a mesma distância do traço que tinha no original
DESC_DY = (ty1 + (dy0 - camadas["caixa_traco"][3])) - dy0 + ALT * 0.06
DESC_T = f"translate(0,{DESC_DY:.3f})"
dy0, dy1 = dy0 + DESC_DY, dy1 + DESC_DY

def svg(x0, y0, x1, y1, corpo, bg=None):
    w, h = x1 - x0, y1 - y0
    fundo = f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {y0:.2f} {w:.2f} {h:.2f}" '
            f'width="{w*4:.0f}" height="{h*4:.0f}">{fundo}{corpo}</svg>\n')

def p(nome, cor):
    tr = {"traco": TRACO_T, "descritor": DESC_T}.get(nome)
    attr = f' transform="{tr}"' if tr else ""
    return f'<path d="{camadas[nome]}" fill="{cor}"{attr}/>'

def principal(cor, cor_traco, textura=True, bg=None):
    corpo = p("palavra_textura" if textura else "palavra_limpa", cor) + p("descritor", cor)
    if cor_traco:
        corpo += p("traco", cor_traco)
    return svg(px0 - M, py0 - M, px1 + M, dy1 + M, corpo, bg)

def compacta(cor, cor_traco, textura=False, bg=None):
    corpo = p("palavra_textura" if textura else "palavra_limpa", cor)
    if cor_traco:
        corpo += p("traco", cor_traco)
    return svg(px0 - M, py0 - M, px1 + M, ty1 + M, corpo, bg)

def avatar(cor, cor_traco, bg):
    """Quadrado para perfil das redes: logo compacto centralizado."""
    w = (px1 - px0) * 1.25; cx = (px0 + px1) / 2; cy = (py0 + ty1) / 2
    corpo = p("palavra_limpa", cor) + p("traco", cor_traco)
    return svg(cx - w / 2, cy - w / 2, cx + w / 2, cy + w / 2, corpo, bg)

arquivos = {
    # principal, como no concept book (com a textura de carimbo)
    "comuna-logo-principal-carvao.svg": principal(C["carvao"], C["terracota"]),
    "comuna-logo-principal-creme.svg": principal(C["creme"], C["terracota"]),
    "comuna-logo-principal-creme-sobre-terracota.svg": principal(C["creme"], None, bg=C["terracota"]),
    # versão limpa, para tamanhos pequenos, bordado e telas
    "comuna-logo-principal-limpo-carvao.svg": principal(C["carvao"], C["terracota"], textura=False),
    "comuna-logo-principal-limpo-creme.svg": principal(C["creme"], C["terracota"], textura=False),
    "comuna-logo-principal-mono-preto.svg": principal("#000000", "#000000", textura=False),
    "comuna-logo-principal-mono-branco.svg": principal("#FFFFFF", "#FFFFFF", textura=False),
    # compacta (sem o descritor), como no avental do concept book
    "comuna-logo-compacta-carvao.svg": compacta(C["carvao"], C["terracota"]),
    "comuna-logo-compacta-creme.svg": compacta(C["creme"], C["terracota"]),
    "comuna-logo-compacta-creme-textura.svg": compacta(C["creme"], C["terracota"], textura=True),
    "comuna-avatar-redes.svg": avatar(C["creme"], C["terracota"], C["carvao"]),
}
for nome, conteudo in arquivos.items():
    open(os.path.join(SAIDA, nome), "w").write(conteudo)
print("\n".join(arquivos))
