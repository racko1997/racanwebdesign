"""Zgrade -> public/ulica/<ime>-{on,off}.webp: zgrada je neprozirna, a zid i pod oko nje se kao sjaj stope u stranicu.
Boje podloge za "Probajte svoj" upiše u src/app/stil.css (blok /* podloge */)."""
from PIL import Image
import cv2,numpy as np,json,os,sys,re
O='/home/claude/tri/out/'; D='/home/claude/app/public/ulica/'; os.makedirs(D,exist_ok=True)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
SVE='rokovnik jove useljivo hrast kazamat stanica restoran salon smjestaj servis prodavnica'.split()
def alfa(x,y,tlo=.877,sr=.5,p=2.4):
    r=(np.abs((x-.5)/.5)**p+np.abs((y-sr)/.5)**p)**(1/p); a=1-sm(.42,1,r)
    q=np.sqrt(((x-.5)/.5)**2+(np.where(y<tlo,(tlo-y)/.42,(y-tlo)/(.995-tlo)))**2); return np.maximum(a,1-sm(.3,1,q))
if __name__=='__main__':
    im=[i for i in SVE if os.path.exists(O+i+'-maska.png') and os.path.exists(O+i+'-off.png')]
    if len(sys.argv)>1: im=[i for i in im if i in sys.argv[1:]]
    J=json.load(open(O+'boje.json')) if os.path.exists(O+'boje.json') else {}
    for n in im:
        on=cv2.imread(O+n+'-on.png')[:,:,:3]; h,w=on.shape[:2]; mk=cv2.imread(O+n+'-maska.png',-1)[:,:,3].astype(np.float32)/255
        y,x=np.mgrid[0:h,0:w].astype(np.float32); x=(x+.5)/w; y=(y+.5)/h; a=np.maximum(mk,alfa(x,y))
        r=[]
        for yy in(.02,.12,.3,.5,.66,.8,.86,.9,.94,.985):
            t=int(yy*h); b=on[max(0,t-8):t+8]; m=mk[max(0,t-8):t+8]; ok=(m<.01)&((x[0]<.1)|(x[0]>.9)); c=b[ok].mean(0)[::-1]; r.append((yy,[float(v) for v in c]))
        for st,W,q in(('on',960,80),('off',480,74)):
            i=cv2.imread(O+n+f'-{st}.png')[:,:,:3]; H=round(h*W/w)
            if i.shape[1]!=W: i=cv2.resize(i,(W,H),interpolation=cv2.INTER_AREA)
            A=cv2.resize(a,(i.shape[1],i.shape[0]),interpolation=cv2.INTER_AREA); s_=Image.fromarray(np.dstack([i[:,:,::-1],(A*255).round().astype(np.uint8)])); s_.save(D+f'{n}-{st}.webp',quality=q-3,alpha_quality=100,method=6); s_.save(D+f'{n}-{st}.avif',quality=74 if st=='on' else 62,speed=3)
        J[n]=r; print(n,[os.path.getsize(D+f'{n}-{s}.{e}')//1024 for e in('avif','webp') for s in('on','off')])
    json.dump(J,open(O+'boje.json','w'))
    # podloge: zid i pod u boji slike, a gore i dolje utihnu u boju odjeljka
    p='/home/claude/app/src/app/stil.css'; t=open(p).read(); red=[]
    for n in SVE[6:]:
        if n not in J: continue
        r=J[n]; hx=lambda c:'#%02x%02x%02x'%tuple(int(round(v)) for v in c); d=np.array(r[4][1]); g=np.array(r[1][1]); dno=d*.86; vrh=dno*.55+g*.35
        st=[(0,dno),(.18,g*.42+dno*.58),(.34,np.array(r[2][1])*.5+dno*.5),(.52,np.array(r[3][1])*.6+dno*.4),(.68,d),(.8,np.array(r[5][1])),(.87,np.array(r[6][1])*.6+np.array(r[7][1])*.4),(.93,np.array(r[8][1])*.62+dno*.38),(1,dno)]
        red.append(f'.proba[data-tema={n}]{{--b2:{hx(dno)}}}.proba-pod [data-kuca={n}]{{background:linear-gradient('+','.join(f'{hx(c)} {round(100*s)}%' for s,c in st)+')}')
    blok='/* podloge */\n'+'\n'.join(red)+'\n/* kraj podloga */'
    t=re.sub(r'/\* podloge \*/.*?/\* kraj podloga \*/',lambda m:blok,t,flags=re.S) if '/* podloge */' in t else t.replace('.proba-unos{display:grid;',blok+'\n.proba-unos{display:grid;',1); open(p,'w').write(t)
