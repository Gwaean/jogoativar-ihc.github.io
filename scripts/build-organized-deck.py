"""Print by quality/question; keep all organizational labels outside trim."""
from pathlib import Path
source = Path(__file__).with_name('build-print-deck.py')
exec(compile(source.read_text().split('\nimport sys\n')[0], str(source), 'exec'))
original_base = card_base
def card_base(c,x,y,label,code,bg='#FFFFFF'):
 original_base(c,x,y,label,'',bg)

sheets=[]
for qi,q in enumerate(D['qualities']):
 scenes=[i for i,s in enumerate(D['source']) if s['quality']==q['name']]
 rows=[{'quality':(qi,q)}]+[{'scene':i} for i in scenes]
 for n in range(0,len(rows),2):sheets.append((q,rows[n:n+2]))

p=OUT/'ATIV-baralho-por-qualidade-e-pergunta-sem-codigos.pdf'
c=canvas.Canvas(str(p),pagesize=A4)
c.setTitle('ATIVar - cartas sem códigos, por qualidade e pergunta')
c.setAuthor('ATIVar')
placements=[]
for sheet,(q,rows) in enumerate(sheets,1):
 for back in [False,True]:
  text(c,f'ATIVar / {q["name"].upper()}',OX,H-10*mm,9,'Bold')
  c.setFont('Body',7);c.drawRightString(W-OX,H-10*mm,f'Folha {sheet} de {len(sheets)} / '+('VERSO' if back else 'FRENTE'))
  for row,item in enumerate(rows):
   top=H-15*mm if row==0 else OY+CH+GAP-1.5
   label='Carta de qualidade: '+q['name'] if 'quality' in item else D['source'][item['scene']]['question']
   if back:label='Verso da carta de qualidade' if 'quality' in item else 'Versos do par da pergunta na frente desta folha'
   height=para(c,label,OX+8,top,2*CW+GAP-16,7.3,7.4,bold=True)
   assert height <= (26 if row==0 else GAP-2), (sheet,row,height,label)
   entries=[('quality',item['quality'])] if 'quality' in item else [('interface',lookup(item['scene'],good)) for good in [True,False]]
   for col,(kind,e) in enumerate(entries):
    x,y=slot(row*2+col,back)
    if kind=='quality':
     qi,quality=e
     quality_back(c,quality,qi,x,y) if back else quality_front(c,quality,qi,x,y)
    else:
     common_back(c,x,y,q['name']) if back else interface_front(c,e,x,y)
    crop(c,x,y)
    if not back:placements.append({'sheet':sheet,'row':row,'col':col,'kind':kind,'id':e['code'] if kind=='interface' else e[1]['name']})
  text(c,'A4 / 100% / frente e verso / virar na borda longa',OX,12*mm,7,color=MUTED)
  text(c,'Recorte nas marcas. Os títulos e as perguntas ficam fora das cartas.',OX,8*mm,7,color=MUTED)
  xx=W-OX-50*mm;yy=18*mm
  stroke(c,INK);c.setLineWidth(.6);c.line(xx,yy,xx+50*mm,yy);c.line(xx,yy-2,xx,yy+2);c.line(xx+50*mm,yy-2,xx+50*mm,yy+2);text(c,'50 mm',xx+20*mm,yy+4,6)
  c.showPage()
c.save()
reader=PdfReader(p)
assert len(reader.pages)==2*len(sheets)==34
assert len(placements)==58
assert len({e['id'] for e in placements if e['kind']=='interface'})==52
alltext=' '.join(page.extract_text() for page in reader.pages)
assert not re.search(r'\b[IQ]\d{2}\b',alltext)
for src in D['source']:assert ' '.join(src['question'].split()) in ' '.join(alltext.split())
for q in D['qualities']:assert ' '.join(q['text'].split()) in ' '.join(alltext.split())
(ROOT/'tmp/pdfs/organized-placements.json').write_text(json.dumps(placements,ensure_ascii=False,indent=2))
print(json.dumps({'file':str(p),'pages':len(reader.pages),'sheets':len(sheets),'cards':len(placements)},ensure_ascii=False))
