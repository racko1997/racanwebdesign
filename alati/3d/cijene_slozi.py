"""out/c -> public/cijene. Sjenka dobije plavi ton papira, da ne djeluje sivo."""
from PIL import Image
import numpy as np,os,glob
O='/home/claude/tri/out/c/'; D='/home/claude/app/public/cijene/'; os.makedirs(D,exist_ok=True); uk=0
for f in sorted(glob.glob(O+'*.png')):
    n=os.path.basename(f)[:-4]; i=np.asarray(Image.open(f).convert('RGBA')).astype(np.float32).copy(); a=i[...,3:]/255; mx=i[...,:3].max(2,keepdims=True)
    sj=((a<.985)&(mx<26)).astype(np.float32); i[...,:3]=i[...,:3]*(1-sj)+np.array([0x1c,0x3d,0x57],np.float32)*sj; i[...,3:]=np.where(sj>0,i[...,3:]*.92,i[...,3:]); i[...,3][i[...,3]<3]=0
    glavni=n in('00','08','16') or not n.isdigit(); p=D+n+'.webp'; Image.fromarray(i.clip(0,255).astype(np.uint8)).save(p,quality=82 if glavni else 72,alpha_quality=95 if glavni else 85,method=6); uk+=os.path.getsize(p); print(n,i.shape[1],os.path.getsize(p)//1024,end=' | ')
print('\nukupno',uk//1024,'KB')
