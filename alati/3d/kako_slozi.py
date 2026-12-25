"""out/k -> public/kako"""
from PIL import Image
import glob,os
O='/home/claude/tri/out/k/'; D='/home/claude/app/public/kako/'; os.makedirs(D,exist_ok=True); uk=0
for f in glob.glob(D+'*.webp'): os.remove(f)
for f in sorted(glob.glob(O+'*.png')):
    p=D+os.path.basename(f)[:-4]+'.webp'; Image.open(f).convert('RGB').save(p,quality=80,method=6); uk+=os.path.getsize(p)
g=sorted(glob.glob(D+'*.webp')); print(len(g),'kadrova',uk//1024,'KB', [Image.open(q).convert('RGB').getpixel((5,5)) for q in g[::14]])
