"""Põe os ícones (gerados por gerar_icone.py) dentro do index.html, entre os marcadores <!--ICONE-->."""
import base64, os, re
PASTA = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(PASTA, "..", "index.html")
b64 = lambda n: base64.b64encode(open(os.path.join(PASTA, n), "rb").read()).decode()
svg = base64.b64encode(open(os.path.join(PASTA, "icone.svg"), "rb").read()).decode()
bloco = ("<!--ICONE-INICIO-->\n"
  f'<link rel="icon" type="image/svg+xml" href="data:image/svg+xml;base64,{svg}">\n'
  f'<link rel="icon" type="image/png" sizes="32x32" href="data:image/png;base64,{b64("icone-32.png")}">\n'
  f'<link rel="icon" type="image/png" sizes="192x192" href="data:image/png;base64,{b64("icone-192.png")}">\n'
  f'<link rel="apple-touch-icon" sizes="180x180" href="data:image/png;base64,{b64("icone-180.png")}">\n'
  '<meta name="theme-color" content="#8a1538">\n'
  '<meta name="apple-mobile-web-app-title" content="Estudos OAB">\n'
  "<!--ICONE-FIM-->")
html = open(INDEX, encoding="utf-8", newline="").read()
if "<!--ICONE-INICIO-->" in html:
    html = re.sub(r"<!--ICONE-INICIO-->.*?<!--ICONE-FIM-->", lambda m: bloco, html, flags=re.S)
else:
    alvo = "<title>Estudos OAB 48º Exame</title>"
    assert html.count(alvo) == 1
    html = html.replace(alvo, alvo + "\n" + bloco)
open(INDEX, "w", encoding="utf-8", newline="").write(html)
print("ícone no index.html:", len(bloco), "caracteres")
