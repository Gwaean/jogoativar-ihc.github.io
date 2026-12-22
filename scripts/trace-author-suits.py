from pathlib import Path
from PIL import Image
import numpy as np,vtracer,re,json,shutil
R=Path(__file__).resolve().parent.parent;O=R/'public/identidade/naipes';O.mkdir(parents=True,exist_ok=True)
T=R/'tmp/naipes';T.mkdir(parents=True,exist_ok=True)
names=[('Ativismo','ativismo'),('Autorrevela','autorrevelacao'),('Corporifica','corporificacao'),('Ecologia','ecologia'),('Participa','participacao'),('Pluralidade','pluralidade')]
for prefix,slug in names:
 p=next(p for p in Path('/Users/afonsohildebrand/Downloads').glob('*.png') if p.name.startswith(prefix))
 im=Image.open(p).convert('RGBA');a=np.array(im);rgb=a[:,:,:3].astype(int);sat=rgb.max(2)-rgb.min(2)
 # Remove white canvas and very faint glow; preserve saturated original strokes.
 mask=(sat>22)&(rgb.min(2)<240);ys,xs=np.where(mask);box=(max(0,int(xs.min())-18),max(0,int(ys.min())-18),min(im.width,int(xs.max())+19),min(im.height,int(ys.max())+19))
 a[:,:,3]=np.where(mask,a[:,:,3],0);im=Image.fromarray(a).crop(box);im.save(T/f'{slug}.png')
 cfg=vtracer.Config(filter_speckle=10,color_precision=5,layer_difference=24,corner_threshold=60,length_threshold=3.5,path_precision=2)
 cfg.convert_file(str(T/f'{slug}.png'),str(O/f'{slug}.svg'))
 s=(O/f'{slug}.svg').read_text();s=s.replace('<svg ','<svg role="img" ',1);s=s.replace('>', '>',1)
 (O/f'{slug}.svg').write_text(s)
 print(slug,im.size,len(s),s.count('<path'),flush=True)

