from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from pypdf import PdfReader
R=Path(__file__).resolve().parent.parent
P=R/'output/pdf/ATIV-EB-manual-regras-e-pontuacao.pdf'
for n,f in [('Body','Arial.ttf'),('Bold','Arial Bold.ttf')]:pdfmetrics.registerFont(TTFont(n,'/System/Library/Fonts/Supplemental/'+f))
pdfmetrics.registerFontFamily('Body',normal='Body',bold='Bold')
W,H=A4;c=canvas.Canvas(str(P),pagesize=A4);c.setTitle('ATIV-EB | Regras e pontuação');c.setAuthor('ATIV-EB')
PUR='#42135F';VIO='#6014E8';BG='#E2A9F1';PAPER='#FFF9EF';INK='#292338'
def fill(v):c.setFillColor(HexColor(v))
def stroke(v=PUR,w=1):c.setStrokeColor(HexColor(v));c.setLineWidth(w)
def text(s,x,y,z=11,font='Body',col=INK):fill(col);c.setFont(font,z);c.drawString(x,y,s)
def para(s,x,top,w,z=11,lead=15,col=INK):
 p=Paragraph(s,ParagraphStyle('p',fontName='Body',fontSize=z,leading=lead,textColor=HexColor(col)));_,h=p.wrap(w,1000);p.drawOn(c,x,top-h);return h

def star(x,y,r=9,col=PUR):
 p=c.beginPath();p.moveTo(x,y+r)
 for xx,yy in [(x+2,y+2),(x+r,y),(x+2,y-2),(x,y-r),(x-2,y-2),(x-r,y),(x-2,y+2)]:p.lineTo(xx,yy)
 p.close();fill(col);c.drawPath(p,fill=1,stroke=0)
def page(title,section,num):
 fill(BG);c.rect(0,0,W,H,fill=1,stroke=0);stroke();c.rect(19,21,W-38,H-42,fill=0,stroke=1)
 fill(PUR);c.rect(28,H-107,W-56,65,fill=1,stroke=0)
 p=c.beginPath();p.moveTo(38,H-28);p.lineTo(W-38,H-28);p.lineTo(W-53,H-61);p.lineTo(W-38,H-94);p.lineTo(38,H-94);p.lineTo(53,H-61);p.close();fill(VIO);c.drawPath(p,fill=1,stroke=1)
 text(title,67,H-72,27,'Bold','#FFFFFF');star(W-67,H-62,9,'#FFFFFF')
 text('ATIV-EB',34,H-128,9,'Bold',PUR);text(section,205,H-128,9,'Bold',PUR)
 stroke(PUR,.7);c.line(34,44,W-34,44);text('MANUAL  /  REGRAS E PONTUAÇÃO',34,30,8,'Bold',PUR);text(f'{num:02} / 04',W-77,30,8,'Bold',PUR)
def box(title,body,top,height,z=11):
 fill(PUR);c.roundRect(37,top-height-3,W-68,height,5,fill=1,stroke=0)
 fill(PAPER);stroke(PUR,1.1);c.roundRect(34,top-height,W-68,height,5,fill=1,stroke=1)
 text(title,48,top-26,14,'Bold',PUR)
 used=para(body,48,top-40,W-96,z,15)
 assert used<=height-52,(title,used,height)
def note(s,top,height=53):
 fill(PUR);c.roundRect(34,top-height,W-68,height,5,fill=1,stroke=0)
 used=para(s,48,top-13,W-96,10.5,14,'#FFFFFF');assert used<=height-22
# Page 1
page('Prepare a partida','OBJETIVO E ORGANIZAÇÃO',1)
box('O objetivo do jogo','Investigar interfaces, reconhecer escolhas que favorecem ou prejudicam as qualidades apresentadas e defender interpretações com evidências.<br/><br/>Os grupos acumulam pontos pela análise, pela conclusão coletiva e pelas propostas. <b>Vence quem somar mais pontos.</b>',681,139)
box('O papel do narrador','Organiza a rodada, conduz a conversa, consulta o gabarito e pontua as justificativas, não a rapidez ou a quantidade de falas. Na primeira aplicação, esse papel pode ficar com o professor ou a professora.',528,100)
box('Antes de começar','<b>1.</b> Organizem os participantes em grupos e combinem quantas rodadas jogarão.<br/><br/><b>2.</b> O narrador seleciona <b>duas qualidades e quatro interfaces</b>, misturando exemplos bons e ruins. Cada interface deve se relacionar a pelo menos uma das qualidades.<br/><br/><b>3.</b> O narrador confere as relações no gabarito, sem revelar as respostas.<br/><br/><b>4.</b> Entrega uma ficha por grupo e indica as <b>duas interfaces</b> que cada grupo registrará. Sempre que possível, cada interface será registrada por mais de um grupo.',414,254)
note('Todos devem conseguir observar as quatro interfaces: usem projeção, cópias ou consulta organizada. As duas qualidades ficam disponíveis durante toda a rodada.',144,70)
c.showPage()
# Page 2
page('Investiguem','ETAPAS 1 E 2',2)
box('01  Justifiquem as relações • todos juntos','A cor do verso identifica a qualidade de referência. Observem as quatro interfaces e expliquem: <b>“Esta escolha favorece ou prejudica a qualidade… porque…”</b><br/><br/>Apontem uma evidência da tela. A cor não revela essa avaliação nem impede relações com outras qualidades. O narrador ainda não revela o gabarito.',681,160)
# Three spaces
for i,label in enumerate(['ACERTO OU PROBLEMA','EVIDÊNCIA','EFEITO']):
 x=34+i*179;fill(PAPER);stroke();c.roundRect(x,459,169,47,4,fill=1,stroke=1);text(label,x+15,478,11,'Bold',PUR)
note('<b>Esta etapa não vale pontos.</b> A qualidade no topo da carta orienta a análise.',444,49)
box('02  Investiguem em grupos','Agora, cada grupo conversa separadamente. Observem as quatro interfaces e preencham os dois blocos da ficha referentes às cartas indicadas pelo narrador.<br/><br/><b>Para cada carta, discutam:</b><br/>• Que acerto ou problema de design vocês identificaram?<br/>• Qual elemento da tela sustenta essa interpretação?<br/>• Considerando a qualidade da carta, quem é afetado e de que maneira?<br/><br/>Classifiquem o aspecto analisado como favorável ou problemático e expliquem por quê. Uma interface pode apresentar <b>acertos e problemas</b>.',380,242)
note('Não basta dizer “é boa” ou “é ruim”: mostrem a evidência. Deixem as respostas iniciais registradas antes da conversa coletiva; as revisões entram na parte final da ficha.',122,62)
c.showPage()
# Page 3
page('Comparem os olhares','ETAPAS 3 E 4',3)
box('03  Comparem as investigações','Todos se reúnem novamente. O narrador conduz a conversa <b>uma interface por vez</b>.<br/><br/><b>1.</b> Um grupo apresenta sua análise e uma evidência.<br/><b>2.</b> Outro grupo complementa ou apresenta uma interpretação diferente.<br/><b>3.</b> O narrador consulta o gabarito e compara as justificativas.<br/><b>4.</b> A turma revisita as justificativas: o que mudou? A interface também se relaciona a outra qualidade?<br/><br/>O narrador alterna os grupos que falam primeiro para distribuir as oportunidades de participação.',681,232)
note('Uma interpretação diferente do gabarito pode ser aceita quando estiver relacionada às qualidades da rodada e sustentada por elementos da interface.',435,65)
box('04  Consolid em as conclusões'.replace('Consolid em','Consolidem'),'Cada grupo completa a parte final da ficha:<br/>• A análise foi mantida, ampliada ou revista?<br/>• O que mudou ou permaneceu em dúvida?<br/>• O que deveria ser modificado ou mantido em uma das interfaces?<br/><br/>Rever uma interpretação com base em evidências faz parte da investigação. <b>Não é necessário mudar de opinião para pontuar</b>, mas é preciso justificar a conclusão.',356,173)
box('Personas • uso opcional','O narrador pode apresentar uma persona pertinente às interfaces escolhidas. Os grupos consideram sua situação ao discutir os efeitos do design.<br/><br/><b>Não há pontos extras por usar personas:</b> elas ajudam a fundamentar a análise.',169,114,10.5)
c.showPage()
# Page 4
page('Pontuação','ATÉ 10 PONTOS POR GRUPO / RODADA',4)
box('Investigação inicial • até 6 pontos','Para <b>cada uma das duas interfaces registradas</b>, atribuam 1 ponto por critério atendido:',681,82)
rows=[('Identifica um acerto ou problema de design.','1 ponto'),('Aponta uma evidência concreta na tela que sustenta a análise.','1 ponto'),('Explica como essa escolha afeta quem usa a interface, considerando a qualidade apresentada.','1 ponto')]
y=587
for desc,points in rows:
 fill(PAPER);stroke(PUR,.7);c.rect(34,y-45,W-68,45,fill=1,stroke=1);para(desc,47,y-11,390,10.5,13);text(points,489,y-27,10,'Bold',PUR);y-=45
text('3 pontos por interface × 2 interfaces = até 6 pontos.',46,436,10,'Bold',PUR)
box('Conclusão final • até 4 pontos','<b>+1</b> Registra se manteve, ampliou ou reviu a análise e explica por quê.<br/><br/><b>+1</b> Retoma uma evidência ou argumento discutido coletivamente para sustentar a conclusão.<br/><br/><b>+1</b> Propõe uma mudança específica ou identifica uma escolha específica a manter.<br/><br/><b>+1</b> Explica como a proposta favorece quem usa a interface.',416,192)
note('A qualidade já aparece na carta. Citar seu nome ou sua cor não vale ponto. Avaliem o registro inicial antes da discussão (até 6) e a conclusão do grupo depois dela (até 4).',210,60)
box('Quem ganha?','<b>Vence o grupo com mais pontos</b> nas rodadas combinadas. Empates têm vitória compartilhada. Para começar, joguem uma rodada.',136,85,10)
# Footer note belongs on page 4 as accessible PDF text in metadata instead of crowding page.
c.showPage();c.save()
r=PdfReader(P);assert len(r.pages)==4
print(P)
