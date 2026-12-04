"""Desenha o ícone (balança da justiça) do Sistema de Estudos OAB e grava PNG e SVG nesta pasta.
Uso: python gerar_icone.py  (depois rode ../conteudo/montar_icone.py para pôr no index.html)"""
import os
from PIL import Image, ImageDraw

PASTA = os.path.dirname(os.path.abspath(__file__))
VINHO, BRANCO = (138, 21, 56, 255), (255, 255, 255, 255)
S = 16  # escala: desenho em grade de 64 x 64

def desenhar(fundo_arredondado=True):
    im = Image.new("RGBA", (64 * S, 64 * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if fundo_arredondado:
        d.rounded_rectangle([0, 0, 64 * S - 1, 64 * S - 1], radius=14 * S, fill=VINHO)
    else:
        d.rectangle([0, 0, 64 * S, 64 * S], fill=VINHO)
    L = lambda pts, w: d.line([(x * S, y * S) for x, y in pts], fill=BRANCO, width=int(w * S), joint="curve")
    L([(32, 15), (32, 47)], 3.2)                     # coluna
    d.ellipse([(32 - 3.4) * S, (12.5 - 3.4) * S, (32 + 3.4) * S, (12.5 + 3.4) * S], fill=BRANCO)  # topo
    L([(13, 20), (51, 20)], 3.2)                     # travessão
    for cx in (17, 47):                              # cordas
        L([(cx, 20), (cx - 6.5, 35)], 1.6)
        L([(cx, 20), (cx + 6.5, 35)], 1.6)
        d.pieslice([(cx - 8) * S, (35 - 6.5) * S, (cx + 8) * S, (35 + 6.5) * S], 0, 180, fill=BRANCO)  # pratos
    d.rounded_rectangle([21 * S, 46 * S, 43 * S, 51 * S], radius=2 * S, fill=BRANCO)                 # base
    return im

grande = desenhar(True)
for n in (32, 192, 512):
    grande.resize((n, n), Image.LANCZOS).save(os.path.join(PASTA, f"icone-{n}.png"))
# iPhone: sem transparência (o sistema arredonda os cantos sozinho)
desenhar(False).resize((180, 180), Image.LANCZOS).convert("RGB").save(os.path.join(PASTA, "icone-180.png"))

svg = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#8a1538"/><g stroke="#fff" stroke-linecap="round" fill="none"><path d="M32 15V47M13 20H51" stroke-width="3.2"/><path d="M17 20 10.5 35M17 20 23.5 35M47 20 40.5 35M47 20 53.5 35" stroke-width="1.6"/></g><g fill="#fff"><circle cx="32" cy="12.5" r="3.4"/><path d="M9 35h16a8 6.5 0 0 1-16 0zM39 35h16a8 6.5 0 0 1-16 0z"/><rect x="21" y="46" width="22" height="5" rx="2"/></g></svg>"""
open(os.path.join(PASTA, "icone.svg"), "w", encoding="utf-8").write(svg)
print("ícones gerados")
