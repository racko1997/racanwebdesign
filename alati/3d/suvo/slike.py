"""Renderi u webp za sajt. --b koristi probne kadrove tamo gdje finalnih još nema."""
import os,sys
from PIL import Image,ImageEnhance
O='/home/claude/krov/out/'; D='/home/claude/racanwebdesign/public/koncept/suvo/slike/'; B='--b' in sys.argv
def ul(i):
    for s in(['']+(['-b'] if B else [])):
        if os.path.exists(O+i+s+'.png'): return Image.open(O+i+s+'.png')
    print('fali',i)
def iz(im,ime,w,q=80,kut=None):
    if im is None: return
    if kut: W,H=im.size; im=im.crop((int(kut[0]*W),int(kut[1]*H),int(kut[2]*W),int(kut[3]*H)))
    if im.mode=='RGBA' and im.getextrema()[3][0]==255: im=im.convert('RGB')
    if im.width!=w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(D+ime+'.webp',quality=q,method=6,alpha_quality=90)
for d in('kisa','jutro'):
    for k,s,w in(('siroko','',2240),('telefon','-telefon',1080)): iz(ul(f'hero-{d}-{k}'),f'krov-{d}{s}',w,78); iz(ul(f'nebo-{d}-{k}').convert('RGB'),f'nebo-{d}{s}',w,82)
for s in('crijep','letve','folija','daske','rogovi','vuna'): iz(ul('sloj-'+s),'sloj-'+s,1500,80)
for s in('dimnjak','plafon','prozor','strep'): iz(ul('kvar-'+s),'kvar-'+s,1600,80)
for s in('prije','poslije'): im=ul('krov-'+s); iz(im,s,2240,78); iz(im,s+'-telefon',1000,78,(.30,0,.80,1) if 1 else None)
for s in('crijep','lim'): iz(ul('pokrov-'+s),'pokrov-'+s,1920,78)
print(sum(os.path.getsize(D+f) for f in os.listdir(D))//1024,'KB'); [print(f,os.path.getsize(D+f)//1024) for f in sorted(os.listdir(D))]
