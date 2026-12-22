"""Approved pastel card frame; does not alter the UI inside example cards."""
from pathlib import Path
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from xml.sax.saxutils import escape
ROOT_STYLE=Path(__file__).resolve().parent.parent
for name,file in [('CardBody','Nunito-Regular.ttf'),('CardTitle','Nunito-ExtraBold.ttf')]:
 pdfmetrics.registerFont(TTFont(name,str(ROOT_STYLE/'assets/fonts/nunito'/file)))
CARD_PAPER='#FFFAF0';CARD_INK='#423B55';CARD_MUTED='#706478'
def card_text(c,s,x,y,size=10,title=False,color=CARD_INK):
 c.setFillColor(colors.HexColor(color));c.setFont('CardTitle' if title else 'CardBody',size);c.drawString(x,y,s)
def card_para(c,s,x,top,w,size=11,leading=16,draw=True):
 p=Paragraph(escape(s),ParagraphStyle('card',fontName='CardBody',fontSize=size,leading=leading,textColor=colors.HexColor(CARD_INK)))
 _,h=p.wrap(w,1000)
 if draw:p.drawOn(c,x,top-h)
 return h
def astral_frame(c,x,y,w,h,tint='#DDD1F5'):
 c.saveState();c.setFillColor(colors.HexColor(CARD_PAPER));c.setStrokeColor(colors.HexColor('#B6A2C9'));c.setLineWidth(.9)
 c.roundRect(x,y,w,h,13,fill=1,stroke=1)
 clip=c.beginPath();clip.roundRect(x+1,y+1,w-2,h-2,12);c.clipPath(clip,stroke=0,fill=0)
 c.setFillColor(colors.HexColor(tint))
 # Translucent broad washes, restrained to the header and outer edge.
 for k in range(8):
  c.setFillAlpha(.026);r=62+k*10;c.ellipse(x+w-r,y+h-r,x+w+r,y+h+r,fill=1,stroke=0)
 c.setFillAlpha(1);c.setStrokeColor(colors.HexColor('#D3C2DF'));c.setLineWidth(.5)
 p=c.beginPath();p.moveTo(x+18,y+h-6);p.curveTo(x+w*.36,y+h-4,x+w*.68,y+h-8,x+w-17,y+h-6)
 p.curveTo(x+w-7,y+h-6,x+w-5,y+h-13,x+w-6,y+h-21)
 p.curveTo(x+w-4,y+h*.65,x+w-8,y+h*.32,x+w-6,y+19)
 p.curveTo(x+w-6,y+8,x+w-11,y+5,x+w-20,y+6)
 p.curveTo(x+w*.68,y+8,x+w*.3,y+4,x+18,y+6)
 p.curveTo(x+7,y+5,x+5,y+11,x+6,y+20)
 p.curveTo(x+8,y+h*.35,x+4,y+h*.68,x+6,y+h-20)
 p.curveTo(x+5,y+h-10,x+10,y+h-6,x+18,y+h-6);c.drawPath(p,stroke=1,fill=0);c.restoreState()
def astral_spark(c,x,y,r=3,color='#BAA1D5'):
 c.saveState();c.setStrokeColor(colors.HexColor(color));c.setLineWidth(.65)
 p=c.beginPath();p.moveTo(x,y+r);p.curveTo(x+.5,y+.7,x+1,y+.4,x+r*.7,y);p.curveTo(x+1,y-.4,x+.4,y-1,x,y-r);p.curveTo(x-.4,y-1,x-1,y-.3,x-r*.7,y);p.curveTo(x-1,y+.4,x-.4,y+1,x,y+r);c.drawPath(p,stroke=1,fill=0);c.restoreState()
def astral_cluster(c,cx,cy,color='#BAA1D5'):
 c.saveState();c.setStrokeColor(colors.HexColor(color));c.setLineWidth(.65)
 # Open crescent and tiny stars; never printed over interface content.
 p=c.beginPath();p.moveTo(cx+1,cy+5);p.curveTo(cx-7,cy+5,cx-7,cy-5,cx+1,cy-5);p.curveTo(cx-3,cy-3,cx-3,cy+3,cx+1,cy+5);c.drawPath(p,stroke=1,fill=0)
 for dx,r in [(-27,3.2),(28,3.7)]:astral_spark(c,cx+dx,cy,r,color)
 c.setFillColor(colors.HexColor(color))
 for dx,dy in [(-15,1),(15,-1),(-42,-1),(44,1)]:c.circle(cx+dx,cy+dy,.7,fill=1,stroke=0)
 c.restoreState()
