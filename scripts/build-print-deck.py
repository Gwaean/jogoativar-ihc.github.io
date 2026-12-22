from pathlib import Path
import json, math, re, shutil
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
from svglib.svglib import svg2rlg
from reportlab.graphics import renderPDF
from functools import lru_cache
ROOT=Path(__file__).resolve().parent.parent
D=json.loads((ROOT/'tmp/pdfs/deck.json').read_text())
OUT=ROOT/'output/pdf';OUT.mkdir(parents=True,exist_ok=True)
fontdir=Path('/System/Library/Fonts/Supplemental')
pdfmetrics.registerFont(TTFont('Body',str(fontdir/'Arial.ttf')))
pdfmetrics.registerFont(TTFont('Bold',str(fontdir/'Arial Bold.ttf')))
pdfmetrics.registerFont(TTFont('Climate',str(ROOT/'assets/fonts/climate-crisis/ClimateCrisis-1979.ttf')))
pdfmetrics.registerFont(TTFont('Symbols',str(fontdir/'Arial Unicode.ttf')))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold',italic='Body',boldItalic='Bold')
INK='#292338';MUTED='#493D59';PURPLE='#B9A2ED';PAPER='#FFFDF8';LINE='#D4CADF';BLUE='#416FC1';COLORS=['#b4a3e6','#9ddfea','#f0ade6','#a4dfba','#d0a0e3','#f9d77d']
W,H=A4;CW,CH=85*mm,120*mm;GAP=6*mm;OX=(W-2*CW-GAP)/2;OY=(H-2*CH-GAP)/2
MIN_TEXT=8.5
exec(compile((ROOT/'scripts/card-style.py').read_text(), str(ROOT/'scripts/card-style.py'), 'exec'))

def fill(c,col):c.setFillColor(colors.HexColor(col))
def stroke(c,col):c.setStrokeColor(colors.HexColor(col))
def text(c,s,x,y,size=9,font='Body',color=INK):fill(c,color);c.setFont(font,size);c.drawString(x,y,s)
def para(c,s,x,top,width,size=9,leading=None,color=INK,bold=False,draw=True):
 style=ParagraphStyle('x',fontName='Bold' if bold else 'Body',fontSize=size,leading=leading or size*1.32,textColor=colors.HexColor(color))
 p=Paragraph(escape(s).replace('\n','<br/>'),style);_,h=p.wrap(width,1000)
 if draw:p.drawOn(c,x,top-h)
 return h

def rr(c,x,y,w,h,fillcol='#FFFFFF',linecol=LINE,r=5):
 fill(c,fillcol);stroke(c,linecol);c.setLineWidth(.65);c.roundRect(x,y,w,h,r,stroke=1,fill=1)
def ribbon(c,x,y,w):
 for i,col in enumerate(COLORS):fill(c,col);c.rect(x+i*w/6,y,w/6,4,stroke=0,fill=1)
def mark(c,cx,cy,r=23,col=INK):
 stroke(c,col);c.setLineWidth(2)
 for i in range(6):a=math.pi*i/6;c.line(cx-math.cos(a)*r,cy-math.sin(a)*r,cx+math.cos(a)*r,cy+math.sin(a)*r)

SUITS=json.loads((ROOT/'data/quality-backs.json').read_text())
@lru_cache(maxsize=6)
def suit_drawing(quality):
 slug=SUITS[quality]['slug']
 return svg2rlg(str(ROOT/'public/identidade/naipes'/f'{slug}.svg'))
def suit(c,quality,x,y,w,h):
 d=suit_drawing(quality);scale=min(w/d.width,h/d.height)
 c.saveState();c.translate(x+(w-d.width*scale)/2,y+(h-d.height*scale)/2);c.scale(scale,scale)
 name='naipe-'+SUITS[quality]['slug']
 if not c.hasForm(name):
  c.beginForm(name,0,0,d.width,d.height);renderPDF.draw(d,c,0,0);c.endForm()
 c.doForm(name);c.restoreState()

def portrait(c,x,y,w,h,tone):
 skin=['#744A35','#C28C67','#E8BB92'][tone%3];hair=['#292624','#292624','#A47C43'][tone%3]
 rr(c,x,y,w,h,['#E5DDF2','#DCEBE6','#F5E5D8'][tone%3],LINE,5)
 fill(c,['#615287','#46776B','#A2684E'][tone%3]);c.ellipse(x+w*.15,y-3,x+w*.85,y+h*.38,stroke=0,fill=1)
 fill(c,skin);c.ellipse(x+w*.25,y+h*.3,x+w*.75,y+h*.87,stroke=0,fill=1)
 fill(c,hair);c.ellipse(x+w*.23,y+h*.68,x+w*.77,y+h*.95,stroke=0,fill=1)
 if tone%3==0:
  for k in range(5):c.circle(x+w*(.25+k*.12),y+h*.85,w*.09,stroke=0,fill=1)
 fill(c,INK);c.circle(x+w*.4,y+h*.57,.9,stroke=0,fill=1);c.circle(x+w*.6,y+h*.57,.9,stroke=0,fill=1)
 stroke(c,'#603F33');c.setLineWidth(.7);c.line(x+w*.43,y+h*.42,x+w*.57,y+h*.42)

def block(c,b,x,t,w,size=8.5,draw=True):
 k=b['kind'];v=b.get('value','');label=b.get('label','');items=b.get('items',[])
 if k=='researcher':
  px=x+6;tx=x+34;tw=w-40
  nh=para(c,label,tx,t-4,tw,size-.3,bold=True,draw=False)
  dh=para(c,v,tx,t-7-nh,tw,size-.7,leading=9.6,draw=False)
  tags=' · '.join(items);th=para(c,tags,tx,t-10-nh-dh,tw,7,draw=False) if tags else 0
  h=max(42,4+nh+3+dh+(3+th if tags else 0)+4)
  if draw:
   rr(c,x,t-h,w,h,'#FFFFFF',LINE,5)
   portrait(c,px,t-33,22,27,int(b.get('amount',0)))
   para(c,label,tx,t-4,tw,size-.3,bold=True)
   para(c,v,tx,t-7-nh,tw,size-.7,leading=9.6)
   if tags:para(c,tags,tx,t-10-nh-dh,tw,7,color='#315C9D')
  return h+2
 if k=='text':return para(c,v,x,t,w,size,draw=draw)+4
 if k=='field':
  lh=para(c,label,x,t,w,size-0.2,draw=draw)+4
  bh=max(20,para(c,v or 'Preencha aqui',x+7,t-lh-6,w-14,size,draw=False)+12)
  if draw:rr(c,x,t-lh-bh,w,bh);para(c,v or 'Preencha aqui',x+7,t-lh-6,w-14,size,color=MUTED)
  return lh+bh+4
 if k in ('notice','message'):
  content=((label+'\n') if k=='message' else '')+v
  h=para(c,content,x+8,t-7,w-16,size,draw=False)+14
  if draw:rr(c,x,t-h,w,h,'#F8E8BD' if k=='notice' else '#F1F3F7', '#F8E8BD' if k=='notice' else '#E0E4EC',4);para(c,content,x+8,t-7,w-16,size)
  return h+4
 if k=='button':
  h=max(21,para(c,v,x+9,t-7,w-18,size,draw=False)+14)
  if draw:rr(c,x,t-h,w,h,BLUE,BLUE,4);para(c,v,x+9,t-7,w-18,size,color='#FFFFFF',bold=True)
  return h+4
 if k in ('options','tabs'):
  y=t
  if label:y-=para(c,label,x,y,w,size-.2,draw=draw)+4
  cx=x;lineh=18
  for item in items:
   iw=min(w,pdfmetrics.stringWidth(item,'Symbols',size-.4)+17)
   if cx+iw>x+w+.1:cx=x;y-=lineh+4
   if draw:
    rr(c,cx,y-lineh,iw,lineh,'#F8FAF6' if k=='options' else '#E9EEF8',LINE,8 if k=='options' else 3)
    text(c,item,cx+7,y-lineh+7,size-.4,'Symbols')
   cx+=iw+4
  return t-y+lineh+5
 if k=='list':
  y=t
  if label:y-=para(c,label,x,y,w,size,bold=True,draw=draw)+5
  for item in items:
   h=para(c,item,x+4,y-5,w-8,size,draw=draw)+10
   if draw:stroke(c,LINE);c.setLineWidth(.5);c.line(x,y+1,x+w,y+1)
   y-=h
  return t-y+5
 if k=='progress':
  if draw:
   rr(c,x,t-9,w,9,'#E4E8DE','#E4E8DE',4)
   if b['amount']:rr(c,x,t-9,w*b['amount']/100,9,'#618958','#618958',4)
  return 18
 if k=='people':
  cell=(w-14)/3;maxh=0
  for i,item in enumerate(items):
   px=x+i*(cell+7);h=para(c,item,px,t-66,cell,size-1,draw=False);maxh=max(maxh,h)
   if draw:portrait(c,px,t-60,cell,60,2 if v=='uniform' else i);para(c,item,px,t-66,cell,size-1)
  return 70+maxh
 if k=='avatar':
  if draw:portrait(c,x,t-53,45,53,2 if v=='uniform' else 0);para(c,'Prévia do perfil',x+55,t-17,w-55,size)
  return 60
 raise ValueError(k)

layout=[]
def card_base(c,x,y,label,code,bg=PAPER):
 astral_frame(c,x,y,CW,CH)
 text(c,'ATIVar',x+14,y+13,7,'Bold',MUTED)
 astral_spark(c,x+CW-22,y+17,3)

def front_header(c,quality,x,y,label,large=False):
 # Original transparent suit, pastel wash and a consistent readable header.
 c.saveState()
 clip=c.beginPath();clip.roundRect(x+1,y+CH-44,CW-2,43,11);c.clipPath(clip,stroke=0,fill=0)
 fill(c,SUITS[quality]['color']);c.setFillAlpha(.13);c.rect(x+1,y+CH-44,CW-2,43,fill=1,stroke=0);c.restoreState()
 suit(c,quality,x+14,y+CH-37,28,27)
 card_text(c,'QUALIDADE' if large else 'EXEMPLO DE INTERFACE',x+49,y+CH-18,6.5,True,CARD_MUTED)
 card_text(c,quality,x+49,y+CH-35,14,True)
 stroke(c,'#D8C7AE');c.setLineWidth(.5);c.line(x+14,y+CH-43,x+CW-14,y+CH-43)
 c.setLineWidth(.65)

def interface_front(c,e,x,y):
 card_base(c,x,y,'INTERFACE',e['code'])
 quality=D['source'][e['scene']]['quality']
 front_header(c,quality,x,y,'CARTA DE INTERFACE')
 sx=x+11;sy=y+25;sw=CW-22;sh=CH-75
 rr(c,sx,sy,sw,sh,'#FFFFFF',LINE,8)
 text(c,'9:41',sx+9,sy+sh-14,6.5,color=MUTED)
 para(c,e['app'],sx+9,sy+sh-24,sw-18,10.5,bold=True)
 stroke(c,LINE);c.line(sx,sy+sh-37,sx+sw,sy+sh-37)
 bx=sx+9;top=sy+sh-45;bw=sw-18;available=top-sy-8
 heights=[block(c,b,bx,top,bw,MIN_TEXT,False) for b in e['blocks']]
 # Scale only block spacing/components as a group, keeping the design within its frame.
 scale=min(1,available/sum(heights))
 assert MIN_TEXT*scale>=7.4,(e['code'],scale,sum(heights),available)
 c.saveState();c.translate(bx,top);c.scale(scale,scale)
 t=0
 for b in e['blocks']:t-=block(c,b,0,t,bw/scale,MIN_TEXT,True)
 c.restoreState()
 layout.append({'code':e['code'],'min_font':round((MIN_TEXT-1)*scale,2),'scale':round(scale,3)})

def artwork_back(c,x,y,kind,quality):
 # Place the supplied PNG intact, without cropping, at the shared card size.
 from PIL import Image
 slug=json.loads((ROOT/'data/quality-backs.json').read_text())[quality]['slug']
 path=ROOT/'public/identidade/versos'/f'{kind}-{slug}.png'
 im=Image.open(path);rgb=im.convert('RGB').getpixel((im.width//2,20))
 c.setFillColorRGB(*(v/255 for v in rgb));c.rect(x,y,CW,CH,fill=1,stroke=0)
 c.drawImage(str(path),x,y,width=CW,height=CH,preserveAspectRatio=True,anchor='c',mask='auto')

def common_back(c,x,y,quality):
 artwork_back(c,x,y,'exemplos',quality)

def quality_front(c,q,idx,x,y):
 card_base(c,x,y,'QUALIDADE',f'Q{idx+1:02}')
 front_header(c,q['name'],x,y,'QUALIDADE',large=True)
 # The same original vector is the central artwork. Keep the complete definition.
 size=11.5;leading=16.5
 h=card_para(c,q['text'],0,0,CW-36,size,leading,False)
 art_top=y+CH-62
 art_h=min(127,CH-62-h-68)
 assert art_h>=65,(q['name'],art_h)
 suit(c,q['name'],x+26,art_top-art_h,CW-52,art_h)
 body_top=art_top-art_h-18
 card_para(c,q['text'],x+18,body_top,CW-36,size,leading)
 assert body_top-h>=y+48,(q['name'],body_top-h-y)
 astral_cluster(c,x+CW/2,y+36,'#B7A0CD')

def quality_back(c,q,idx,x,y):
 artwork_back(c,x,y,'qualidades',q['name'])

def crop(c,x,y):
 stroke(c,'#A1A79A');c.setLineWidth(.35)
 for px in [x,x+CW]:
  for py in [y,y+CH]:
   dx=-1 if px==x else 1;dy=-1 if py==y else 1
   c.line(px+dx*2,py,px+dx*6,py);c.line(px,py+dy*2,px,py+dy*6)
def slot(i,back=False):
 row=i//2;col=i%2
 if back:col=1-col
 return OX+col*(CW+GAP),OY+(1-row)*(CH+GAP)

def page_header(c,sheet,side,kind):
 text(c,'ATIV / BARALHO PARA IMPRESSÃO',OX,H-13*mm,8,'Bold')
 text(c,f'Folha {sheet:02} / {side} / {kind}',OX,H-18*mm,7,color=MUTED)
 text(c,'A4 · 100% / tamanho real · frente e verso · virar na borda longa',OX,12*mm,7,color=MUTED)
 # 50 mm calibration line outside trim area on every page.
 stroke(c,INK);c.setLineWidth(.6);xx=W-OX-50*mm;yy=18*mm;c.line(xx,yy,xx+50*mm,yy)
 c.line(xx,yy-2,xx,yy+2);c.line(xx+50*mm,yy-2,xx+50*mm,yy+2);text(c,'50 mm',xx+20*mm,yy+4,6,color=MUTED)

def build_deck():
 import subprocess,sys
 subprocess.run([sys.executable,str(ROOT/'scripts/build-organized-deck.py')],check=True)
 p=OUT/'ATIV-baralho-58-cartas-frente-verso.pdf'
 shutil.copyfile(OUT/'ATIV-baralho-por-qualidade-e-pergunta-sem-codigos.pdf',p)
 return p

def location(scene):
 placements=json.loads((ROOT/'tmp/pdfs/organized-placements.json').read_text())
 code=lookup(scene,True)['code']
 entry=next(e for e in placements if e['id']==code)
 return str(entry['sheet']*2-1),('superior' if entry['row']==0 else 'inferior')

def manual_header(c,title,page,kicker='GUIA DE APLICAÇÃO / COM RESPOSTAS'):
 ribbon(c,40,H-34,W-80);text(c,kicker,40,H-53,8,'Bold',MUTED)
 text(c,title,40,H-88,23,'Bold');text(c,'ATIVar / MATERIAL DA PESSOA MEDIADORA',40,24,7,'Bold',MUTED);text(c,str(page),W-50,24,8,color=MUTED)
def section(c,title,body,top):
 text(c,title,40,top,12,'Bold');h=para(c,body,40,top-12,W-80,10,14);return top-12-h-23

def lookup(scene,good):return next(e for e in D['deck'] if e['scene']==scene and e['good']==good)
def build_manual():
 p=OUT/'ATIV-guia-impressao-e-gabarito.pdf';c=canvas.Canvas(str(p),pagesize=A4);c.setTitle('ATIVar - guia de impressão e gabarito separado')
 manual_header(c,'Preparar o baralho',1)
 y=H-127
 y=section(c,'58 cartas no mesmo formato','52 interfaces (26 pares) + 6 qualidades. Todas medem 85 × 120 mm. O baralho tem 34 páginas: 17 folhas A4 frente e verso. Cada qualidade começa em nova folha; os pares ficam juntos por pergunta. Espaços vazios são intencionais.',y)
 y=section(c,'Como imprimir','Imprima o PDF do baralho em A4, escala 100% ou tamanho real. Desative “ajustar à página” e o modo livreto. Ative frente e verso com virada na borda longa. As páginas ímpares são frentes; as pares são seus versos, com colunas espelhadas para alinhar o corte.',y)
 y=section(c,'Antes de imprimir tudo','Teste primeiro as páginas 1–2 e 7–8. Meça a linha de 50 mm e confira o alinhamento contra a luz, especialmente nas cartas de qualidades. O arquivo está alinhado geometricamente; pequenas diferenças podem depender da impressora. Recorte nas marcas, depois de imprimir os dois lados.',y)
 y=section(c,'Papel e montagem','Use papel opaco compatível com a impressora para evitar que o verso apareça através da frente. Se a impressão duplex não estiver disponível, imprima em folhas separadas e monte frente e verso em um mesmo suporte. Confira o posicionamento pelo teste; a orientação de reinserção do papel varia por impressora.',y)
 y=section(c,'O que chega às pessoas jogadoras','Cartas sem códigos. A cor do verso e o naipe indicam a qualidade de referência, mas não se a escolha favorece ou prejudica essa qualidade. Os dois exemplos do par têm o mesmo verso. Outras relações são possíveis, desde que justificadas. As perguntas ficam fora do recorte.',y)
 y=section(c,'Como usar este guia','Mantenha o gabarito separado durante a investigação. A avaliação considera a percepção da planilha, não toda a interface. Aceite outras relações com as qualidades quando justificadas por elementos da tela. As regras e a pontuação do jogo continuam em elaboração.',y)
 assert y>45,y
 c.showPage();manual_header(c,'Mapa dos 26 pares',2)
 text(c,'No PDF: exemplo favorável à esquerda; problemático à direita. Recorte e embaralhe.',40,H-114,9,color=MUTED)
 y=H-143
 for label,x in [('EXEMPLO',40),('PÁGINA',97),('LINHA',143),('CONTEXTO DA INTERFACE',197)]:text(c,label,x,y,8,'Bold')
 y-=21
 for i,s in enumerate(D['scenes']):
  if i%2==0:fill(c,'#F0F2EA');c.rect(36,y-5,W-72,21,stroke=0,fill=1)
  text(c,f'{i+1:02}',42,y,8.5);text(c,location(i)[0],99,y,8.5,'Bold');text(c,location(i)[1],145,y,7,'Bold');text(c,s['app'],199,y,8.5)
  y-=22
 c.showPage()
 for i,(scene,src) in enumerate(zip(D['scenes'],D['source'])):
  good,bad=lookup(i,True),lookup(i,False)
  manual_header(c,f'{i+1:02} / {scene["app"]}',i+3)
  y=H-112
  y-=para(c,src['quality']+' · '+src['perception'],40,y,W-80,11,bold=True)+17
  text(c,'PERGUNTA ORIGINAL',40,y,8,'Bold',MUTED);y-=12
  y-=para(c,src['question'],40,y,W-80,10,14)+16
  text(c,'EXEMPLO DA PLANILHA',40,y,8,'Bold',MUTED);y-=12
  y-=para(c,src['example'],40,y,W-80,9,12)+15
  scale=.76;pw=CW*scale;ph=CH*scale;left=40;right=W-40-pw
  # Fixed lower card area leaves predictable space for source text above.
  cy=150
  assert y>cy+ph+25,(i,y,cy+ph)
  for e,xx,verdict in [(good,left,'BOM EXEMPLO'),(bad,right,'EXEMPLO RUIM')]:
   text(c,verdict,xx,cy+ph+12,9,'Bold')
   c.saveState();c.translate(xx,cy);c.scale(scale,scale);interface_front(c,e,0,0);c.restoreState()
   note=scene['good' if e['good'] else 'bad']['note'];h=para(c,note,xx,cy-13,pw,9,12)
   assert cy-13-h>47,(i,e['code'],h)
  text(c,('Fonte: planilha, linha 3; par visual substituído pela referência enviada pela autora.' if i==0 else f'Fonte: ATIV_Exemplos.xlsx · Página1 · linha {src["row"]}. Telas: adaptação visual.'),40,42,7,color=MUTED)
  c.showPage()
 c.save();return p

import sys
p1=build_deck();p2=(OUT/'ATIV-guia-impressao-e-gabarito.pdf') if '--deck-only' in sys.argv else build_manual()
assert len(PdfReader(p1).pages)==34
assert len(PdfReader(p2).pages)==28
alltext=' '.join(page.extract_text() for page in PdfReader(p1).pages)
assert not re.search(r'\b[IQ]\d{2}\b',alltext)
assert not any(s in alltext for s in ['BOM EXEMPLO','EXEMPLO RUIM','Bom exemplo','Exemplo ruim','Percepção de'])
for q in D['qualities']:
 assert ' '.join(q['text'].split()) in ' '.join(alltext.split()),q['name']
for p in (p1,p2,OUT/'ATIV-baralho-por-qualidade-e-pergunta-sem-codigos.pdf'):shutil.copy2(p,ROOT/'public/impressao'/p.name)
(ROOT/'tmp/pdfs/layout-check.json').write_text(json.dumps(layout,indent=2))
print(json.dumps({'deck_pages':34,'manual_pages':28,'cards':58,'size_mm':[85,120],'min_scale':min(x['scale'] for x in layout),'files':[str(p1),str(p2)]},ensure_ascii=False))
