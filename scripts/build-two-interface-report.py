from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
R=Path(__file__).resolve().parent.parent
P=R/'output/pdf/ATIV-EB-ficha-duas-interfaces.pdf'
for name,f in [('Body','Arial.ttf'),('Bold','Arial Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,'/System/Library/Fonts/Supplemental/'+f))
pdfmetrics.registerFont(TTFont('Climate',str(R/'assets/fonts/climate-crisis/ClimateCrisis-1979.ttf')))
c=canvas.Canvas(str(P),pagesize=A4);W,H=A4
c.setTitle('ATIV-EB | Ficha de análise e discussão - duas interfaces')
INK='#292338';PUR='#42135F';LINE='#B8A7C6'
def text(s,x,y,size=10,font='Body',col=INK):
 c.setFillColor(HexColor(col));c.setFont(font,size);c.drawString(x,y,s)
def line(x,y,x2,y2):
 c.setStrokeColor(HexColor(LINE));c.setLineWidth(.55);c.line(x,y,x2,y2)
def check(s,x,y,size=9.5):
 c.setStrokeColor(HexColor(PUR));c.setLineWidth(.65);c.rect(x,y-1,7,7,fill=0,stroke=1);text(s,x+12,y,size)
def star(x,y,r):
 p=c.beginPath();p.moveTo(x,y+r)
 for a,b in [(x+2,y+2),(x+r,y),(x+2,y-2),(x,y-r),(x-2,y-2),(x-r,y),(x-2,y+2)]:p.lineTo(a,b)
 p.close();c.setFillColor(HexColor(PUR));c.drawPath(p,fill=1,stroke=0)
def panel(top,height):
 c.setFillColor(HexColor('#FFFFFF'));c.setStrokeColor(HexColor(LINE));c.setLineWidth(.7);c.roundRect(34,top-height,W-68,height,8,fill=1,stroke=1)
c.setFillColor(HexColor('#F7F0FB'));c.rect(0,H-107,W,107,fill=1,stroke=0)
c.setFillColor(HexColor('#E2A9F1'));c.rect(0,H-5,W,5,fill=1,stroke=0)
text('ATIV-EB',34,H-34,19,'Climate',PUR);star(W-47,H-32,12);star(W-70,H-25,5)
text('Ficha de análise e discussão',34,H-63,21,'Bold',PUR)
text('Na investigação, cada critério vale 1 ponto. A qualidade no topo da carta orienta a análise. Citar seu nome não vale ponto.',34,H-87,10)
y=H-129
text('Grupo:',34,y,10,'Bold');line(70,y-3,294,y-3)
text('Turma:',312,y,10,'Bold');line(350,y-3,420,y-3)
text('Data:',438,y,10,'Bold');line(467,y-3,W-34,y-3)
text('Integrantes:',34,y-22,10,'Bold');line(93,y-25,W-34,y-25)
text('Qualidades da rodada:',34,y-44,10,'Bold');line(143,y-47,W-34,y-47)
text('Persona (opcional):',34,y-66,10,'Bold');line(128,y-69,W-34,y-69)

def interface(n,top):
 panel(top,167)
 text('INTERFACE '+str(n),46,top-21,12,'Bold',PUR)
 text('Tela / detalhe:',230,top-21,10,'Bold');line(302,top-24,W-46,top-24)
 text('Até 3 pontos',130,top-21,9,'Bold',PUR)
 for i,(title,question) in enumerate([
  ('1. Acerto ou problema','Que escolha de design vocês identificaram?'),
  ('2. Evidência','Qual elemento concreto da tela sustenta a análise?'),
  ('3. Efeito','Considerando a qualidade da carta, como essa escolha afeta quem usa?')]):
  y=top-42-46*i
  text(title,46,y,10,'Bold',PUR);text(question,166,y,9)
  line(46,y-22,W-46,y-22)
interface(1,H-214)
interface(2,H-391)
top=H-568;panel(top,207)
text('DEPOIS DA DISCUSSÃO COLETIVA   /   ATÉ 4 PONTOS',46,top-22,11,'Bold',PUR)
text('Nossa análise:',46,top-43,9.5,'Bold')
for s,x in [('Foi mantida',130),('Foi ampliada',253),('Foi revista',389)]:check(s,x,top-43)
text('Por quê? Retomem uma evidência ou argumento da discussão.',46,top-65,10,'Bold')
line(46,top-85,W-46,top-85);line(46,top-105,W-46,top-105)
text('Escolham uma interface: o que mudariam ou manteriam?',46,top-128,10,'Bold',PUR)
text('Interface:',46,top-147,9.5,'Bold');line(90,top-150,147,top-150)
text('Como essa proposta beneficia quem usa a interface?',158,top-147,9)
line(46,top-168,W-46,top-168);line(46,top-190,W-46,top-190)
text('Total do grupo: investigação ____ / 6     +     conclusão ____ / 4     =     ____ / 10 pontos.',34,49,9)
line(34,37,W-34,37)
text('ATIV-EB  /  REGISTRO DO GRUPO',34,24,7.5,'Bold',PUR)
text('1 / 1',W-55,24,8,col=PUR)
c.save()
r=PdfReader(P);assert len(r.pages)==1
s=r.pages[0].extract_text();assert all(v in s for v in ['INTERFACE 1','INTERFACE 2','Foi revista','Persona (opcional):'])
print(P)
