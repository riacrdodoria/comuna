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

def svg(x0, y0, x1, y1, corpo, bg=None):
    w, h = x1 - x0, y1 - y0
    fundo = f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {y0:.2f} {w:.2f} {h:.2f}" '
            f'width="{w*4:.0f}" height="{h*4:.0f}">{fundo}{corpo}</svg>\n')

def p(nome, cor):
    return f'<path d="{camadas[nome]}" fill="{cor}"/>'

def principal(cor, cor_traco, textura=True, bg=None):
    corpo = p("palavra_textura" if textura else "palavra_limpa", cor) + p("descritor", cor)
    if cor_traco:
        corpo += p("traco", cor_traco)
    return svg(px0 - M, py0 - M, px1 + M, dy1 + M, corpo, bg)

def compacta(cor, cor_traco, textura=False, bg=None):
    corpo = p("palavra_textura" if textura else "palavra_limpa", cor)
    if cor_traco:
        corpo += p("traco", cor_traco)
    return svg(px0 - M, py0 - M, px1 + M, max(py1, ty1) + M, corpo, bg)

def avatar(cor, cor_traco, bg):
    """Quadrado para perfil das redes: logo compacto centralizado."""
    w = (px1 - px0) * 1.25; cx = (px0 + px1) / 2; cy = (py0 + max(py1, ty1)) / 2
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
