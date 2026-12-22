from pathlib import Path
from PIL import Image
R=Path(__file__).resolve().parent.parent
P=R/'public/impressao/personas'
def crop(page,slot,name,back=False):
 im=Image.open(R/f'tmp/pdfs/personas-{page}.png');w,h=im.size
 row,col=divmod(slot,2)
 if back:col=1-col
 x=17+col*91;y=25.5+row*126
 im.crop((round(x/210*w),round(y/297*h),round((x+85)/210*w),round((y+120)/297*h))).save(P/name)
for i in range(5):crop(1 if i<4 else 3,i%4,f'P{i+1:02}.png')
crop(2,0,'verso.png',True)
preview=Image.new('RGB',(1020,490),'#eee7fa')
for i,name in enumerate(['P01','P05','verso']):
 im=Image.open(P/(name+'.png'));im.thumbnail((310,450));preview.paste(im,(20+i*340,20))
preview.save(R/'output/pdf/previa-personas.png')
