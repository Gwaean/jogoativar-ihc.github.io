"""Suplemento independente: não grava o baralho base nem seu guia."""
from pathlib import Path
import json, shutil
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pypdf import PdfReader
R=Path(__file__).resolve().parent.parent
D=json.loads((R/'data/personas.json').read_text())
exec(compile((R/'scripts/card-style.py').read_text(),str(R/'scripts/card-style.py'),'exec'))
for name,file in [('Body','Arial.ttf'),('Bold','Arial Bold.ttf')]:pdfmetrics.registerFont(TTFont(name,'/System/Library/Fonts/Supplemental/'+file))
pdfmetrics.registerFont(TTFont('Climate',str(R/'assets/fonts/climate-crisis/ClimateCrisis-1979.ttf')))
W,H=A4;CW,CH=85*mm,120*mm;G=6*mm;OX=(W-2*CW-G)/2;OY=(H-2*CH-G)/2
INK='#292338';MUTED='#493D59';LINE='#AA97C5';PAPER='#FFFDF8';LILAC='#E4D8F6'
def fill(c,col):c.setFillColor(colors.HexColor(col))
def stroke(c,col):c.setStrokeColor(colors.HexColor(col))
def text(c,s,x,y,size=9,bold=False,col=INK):fill(c,col);c.setFont('Bold' if bold else 'Body',size);c.drawString(x,y,s)
def para(c,s,x,top,w,size=10,leading=14):
 p=Paragraph(escape(s),ParagraphStyle('p',fontName='Body',fontSize=size,leading=leading,textColor=colors.HexColor(INK)))
 _,h=p.wrap(w,1000);p.drawOn(c,x,top-h);return h

def base(c,x,y,bg=PAPER):
 astral_frame(c,x,y,CW,CH)
 text(c,'ATIVar',x+14,y+13,7,True,MUTED)
 card_text(c,'Personagem fictícia',x+CW-86,y+13,6.5,color=CARD_MUTED)
def front(c,p,x,y):
 base(c,x,y)
 card_text(c,'PERSONA',x+18,y+CH-23,6.5,True,CARD_MUTED)
 card_text(c,p['name'],x+18,y+CH-49,23,True)
 card_text(c,str(p['age'])+' anos',x+CW-57,y+CH-43,10,color=CARD_MUTED)
 stroke(c,'#D8C7AE');c.setLineWidth(.5);c.line(x+18,y+CH-60,x+CW-18,y+CH-60)
 astral_cluster(c,x+CW/2,y+CH-78)
 t=y+CH-104
 for label,value in [('Contexto',p['context']),('Objetivo',p['goal']),('Para considerar',p['need'])]:
  card_text(c,label,x+18,t,10.5,True);t-=7
  t-=card_para(c,value,x+18,t,CW-36,10,13.5);t-=17
 assert t>y+24,(p['code'],t-y)

def back(c,x,y):
 from PIL import Image
 path=R/'public/identidade/versos/personas.png'
 im=Image.open(path);rgb=im.convert('RGB').getpixel((im.width//2,20))
 c.setFillColorRGB(*(v/255 for v in rgb));c.rect(x,y,CW,CH,fill=1,stroke=0)
 c.drawImage(str(path),x,y,width=CW,height=CH,preserveAspectRatio=True,anchor='c',mask='auto')
def slot(i,back=False):
 row,col=divmod(i,2)
 return OX+(1-col if back else col)*(CW+G),OY+(1-row)*(CH+G)
def crop(c,x,y):
 stroke(c,'#A1A79A');c.setLineWidth(.35)
 for xx in [x,x+CW]:
  for yy in [y,y+CH]:
   dx=-1 if xx==x else 1;dy=-1 if yy==y else 1
   c.line(xx+dx*2,yy,xx+dx*6,yy);c.line(xx,yy+dy*2,xx,yy+dy*6)
p=R/'output/pdf/ATIV-EB-personas-opcionais-5-cartas.pdf';c=canvas.Canvas(str(p),pagesize=A4);c.setTitle('ATIV-EB - 5 personas opcionais - protótipo para teste')
for sheet,chunk in enumerate([D[:4],D[4:]],1):
 for reverse in [False,True]:
  text(c,'ATIV-EB / PERSONAS OPCIONAIS / PROTÓTIPO',OX,H-13*mm,8,True)
  text(c,f'Folha {sheet} / '+('VERSOS' if reverse else 'FRENTES'),OX,H-18*mm,7)
  text(c,'A4 / 100% / frente e verso / virar na borda longa',OX,12*mm,7)
  xx=W-OX-50*mm;yy=18*mm;stroke(c,INK);c.line(xx,yy,xx+50*mm,yy);c.line(xx,yy-2,xx,yy+2);c.line(xx+50*mm,yy-2,xx+50*mm,yy+2);text(c,'50 mm',xx+20*mm,yy+4,6)
  for i,persona in enumerate(chunk):
   x,y=slot(i,reverse);back(c,x,y) if reverse else front(c,persona,x,y);crop(c,x,y)
  c.showPage()
c.save();reader=PdfReader(p);assert len(reader.pages)==4
alltext=' '.join(' '.join(page.extract_text().split()) for page in reader.pages)
for persona in D:
 for k in ['name','context','goal','need']:assert ' '.join(persona[k].split()) in alltext,(persona['code'],k)
shutil.copy2(p,R/'public/impressao'/p.name)
print('5 personas; 4 páginas A4; 85 x 120 mm; textos completos; versos espelhados para duplex.')
