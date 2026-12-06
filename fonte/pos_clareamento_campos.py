"""Acrescenta o bloco 'REGISTRO DO PACIENTE' na página 2 de docs/orientacoes_pos_clareamento.pdf.
O gerador original (guia_clareamento.py) ficou na conta antiga; este script só sobrepõe os campos.
Uso: python3 pos_clareamento_campos.py   (não roda duas vezes: confere se o bloco já existe)
Depois de rodar, atualize FM.o.cla no index.html com as coordenadas impressas no final."""
import io, os, sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import Color

ARQ = os.path.join(os.path.dirname(__file__), '..', 'docs', 'orientacoes_pos_clareamento.pdf')
NV = Color(0.039216, 0.145098, 0.25098); LN = Color(0.788235, 0.811765, 0.835294)
r = PdfReader(ARQ)
if 'REGISTRO DO PACIENTE' in r.pages[1].extract_text():
    sys.exit('O bloco já existe neste PDF.')
W, H = 595.2756, 841.8898
buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=(W, H))
X0, X1 = 56.69, 538.58
def y(top): return H - top           # converte "medido do topo" para o sistema do PDF
# faixa azul-marinho
c.setFillColor(NV); c.rect(X0, y(678), X1 - X0, 18, stroke=0, fill=1)
c.setFillColor(Color(1, 1, 1)); c.setFont('Helvetica-Bold', 8.5)
c.drawString(X0 + 10, y(672.2), ' '.join('REGISTRO DO PACIENTE'))
def rotulo(t, x, top):
    c.setFillColor(NV); c.setFont('Helvetica-Bold', 9.4); c.drawString(x, y(top), t)
    return x + c.stringWidth(t, 'Helvetica-Bold', 9.4)
def linha(xa, xb, top):
    c.setStrokeColor(LN); c.setLineWidth(.7); c.line(xa, y(top), xb, y(top))
mapa = {}
# linha 1: Paciente / Data (mesmo padrão dos outros guias)
r1 = 708
x = rotulo('Paciente:', X0, r1); linha(x + 4, 385, r1 + 3); mapa['pac'] = (x + 6.5, r1)
x = rotulo('Data:', 391.18, r1); linha(x + 4, X1, r1 + 3); mapa['data'] = (x + 6.5, r1)
# linha 2: Próxima sessão / retorno
r2 = 738
x = rotulo('Próxima sessão:', X0, r2); linha(x + 4, X1, r2 + 3); mapa['ret'] = (x + 6.5, r2)
# linha 3: sessões realizadas (preenchimento à mão)
r3 = 768
x = rotulo('Sessões realizadas:', X0, r3)
c.setFont('Helvetica', 9.4); c.setFillColor(Color(.106, .122, .137))
for i, xs in enumerate((x + 14, x + 134, x + 254)):
    c.drawString(xs, y(r3), f'{i+1}ª'); linha(xs + 16, xs + 112, r3 + 3)
c.save()
ov = PdfReader(io.BytesIO(buf.getvalue())).pages[0]
w = PdfWriter()
for i, p in enumerate(r.pages):
    if i == 1: p.merge_page(ov)
    w.add_page(p)
with open(ARQ, 'wb') as f: w.write(f)
print('FM.o.cla =', [[k, 1, round(a, 1), round(b, 1)] for k, (a, b) in mapa.items()])
