"""Junta os arquivos conteudo/NN-*.js dentro do index.html, entre os marcadores.

Uso: python montar_conteudo.py
Rodar sempre que mudar um arquivo de conteúdo. O index.html continua sendo um arquivo só,
que funciona offline e no Artifact.
"""
import glob
import os
import re

PASTA = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(PASTA, "..", "index.html")
INI, FIM = "/*CONTEUDO-INICIO*/", "/*CONTEUDO-FIM*/"

partes = ["const CONT = {};"]
for arq in sorted(glob.glob(os.path.join(PASTA, "[0-9][0-9]-*.js"))):
    with open(arq, encoding="utf-8") as f:
        partes.append(f.read().strip())
bloco = INI + "\n" + "\n\n".join(partes) + "\n" + FIM

with open(INDEX, encoding="utf-8", newline="") as f:
    html = f.read()
if INI not in html or FIM not in html:
    raise SystemExit("Marcadores não encontrados no index.html")
novo = re.sub(re.escape(INI) + r".*?" + re.escape(FIM), lambda m: bloco, html, flags=re.S)
if "</script" in bloco.lower():
    raise SystemExit("O conteúdo não pode ter </script>")
with open(INDEX, "w", encoding="utf-8", newline="") as f:
    f.write(novo)
print("Conteúdo montado:", len(partes) - 1, "arquivos,", len(bloco), "caracteres")
