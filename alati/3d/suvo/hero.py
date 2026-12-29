import sys; sys.path.insert(0,'/home/claude/krov')
import krov as k; from krov import *
doba,kadar=sys.argv[1:3]; b='--brzo' in sys.argv; K=doba=='kisa'
R={'siroko':(2240,1260),'telefon':(1080,1500)}[kadar]; q=.35 if b else 1
k.cisto(24 if b else 96,round(R[0]*q),round(R[1]*q),True,eksp=.0)
RD=17; UV=RD*KOR+.12
gl=glina(1.0 if K else .85); ms=crijep_mreze(gl); ml=lim(); ram=prosto('#1c2124',.35)
DX,DU=1.75,UV-.95; PX,PU=3.05,2.25
def rupa(x,u,r,i): return (abs(x-DX)<.47 and abs(u-DU)<.42) or (abs(x-PX)<.49 and PU-.1<u<PU+1.22)
polje(ms,-9.03,9.03,-.02,RD,rupa,1.0)
sljeme(gl,-9,9,UV,.0); zadnja(gl,-9,9,UV-.05)
tp=prosto('#2a1d16',.9)
for a,b_ in((-9,PX-.4),(PX+.4,9)): kutija('pod',(a,b_),(-.05,UV),(-.09,-.06),tp,0,ROT)
for c_,d_ in((-.05,PU),(PU+1.2,UV)): kutija('pod',(PX-.4,PX+.4),(c_,d_),(-.09,-.06),tp,0,ROT)
x0,x1,y0,y1,p=dimnjak(DX,DU,mc=cigla(),mm=beton('#a39a8c','#7f776b'),ml=ml); opsav(x0,x1,DU,y0,y1,ml)
prozor(PX,PU,ram=ram,sj=ml,stk=staklo(),jac=3.2 if K else 2.0,svjetlo='#ffae5c')
if K: nebo('/home/claude/krov/nebo.hdr',222,.30,'#a9bccb',.5); povrs((-8,9,8),(0,4,3),9,'#b9cfe2',620); povrs((7,11,8),(1,4,3),8,'#a4bace',520)
else: nebo('/home/claude/krov/nebo.hdr',222,.5); sunce((-.9,.30,.30),'#ffae66',7.5,.7)
V_=Q(0,UV)
KAD={'siroko':((-2.5,-1.75,1.5),(1.6,4.6,2.9),24.5,(0,.125),None),'telefon':((-1.0,-2.6,1.6),(2.0,4.6,2.8),29,(.02,.30),None)}
if '--nebo' in sys.argv:
    a,c_,f,s_,o_=KAD[kadar]
    for o in list(bpy.data.objects): o.hide_render=True
    k.S.render.film_transparent=False; k.S.cycles.samples=4; k.S.cycles.use_denoising=False; k.S.view_settings.exposure=-.6 if K else -.55; kamera(a,c_,f,s_); k.S.camera.hide_render=False; snimi(f'/home/claude/krov/out/nebo-{doba}-{kadar}.png'); sys.exit()
if '--probe' in sys.argv:
    for j,(a,c_,f,s_) in enumerate((((-1.5,-2.3,1.75),(.75,4.6,2.95),24,(0,.03)),((-2.6,-1.6,1.55),(1.6,4.6,2.9),24,(0,.04)),((-1.2,-3.6,1.3),(.9,4.6,3.3),30,(0,.04)),((-3.4,-1.2,2.0),(2.2,4.4,2.75),27,(0,.05)))):
        kamera(a,c_,f,s_); snimi(f'/home/claude/krov/out/p{j}.png')
    sys.exit()
a,c_,f,s_,o_=KAD[kadar]; kamera(a,c_,f,s_)
snimi(f'/home/claude/krov/out/hero-{doba}-{kadar}{"-b" if b else ""}.png'); print('GOTOVO',tacka((DX,p.y,V_.z)))
