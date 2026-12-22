from pathlib import Path
from PIL import Image
import json,subprocess,shutil
R=Path(__file__).resolve().parent.parent
P=R/'public/impressao/cartas'
subprocess.run(['pdftoppm','-scale-to','1600','-png',str(R/'output/pdf/ATIV-baralho-58-cartas-frente-verso.pdf'),str(R/'tmp/pdfs/colored')],check=True)
d=json.loads((R/'tmp/pdfs/deck.json').read_text());mapping=json.loads((R/'data/quality-backs.json').read_text())
for e in json.loads((R/'tmp/pdfs/organized-placements.json').read_text()):
 im=Image.open(R/f'tmp/pdfs/colored-{e["sheet"]*2-1:02}.png');w,h=im.size
 x=17+e['col']*91;y=25.5+e['row']*126
 if e['kind']=='interface':
  code=e['id'];card=next(c for c in d['deck'] if c['code']==code);name=d['source'][card['scene']]['quality'];kind='exemplos'
 else:
  name=e['id'];code=f'Q{next(i for i,q in enumerate(d["qualities"]) if q["name"]==name)+1:02}';kind='qualidades'
 im.crop((round(x/210*w),round(y/297*h),round((x+85)/210*w),round((y+120)/297*h))).save(P/f'{code}.png')
 back=Image.open(R/f'tmp/pdfs/colored-{e["sheet"]*2:02}.png');bx=17+(1-e['col'])*91
 back.crop((round(bx/210*w),round(y/297*h),round((bx+85)/210*w),round((y+120)/297*h))).save(P/f'{code}-verso.png')
print('58 fronts and matching colored backs exported')
