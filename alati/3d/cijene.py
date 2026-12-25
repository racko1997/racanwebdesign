"""Cijene: maketa po danu. cijene.py proba | sve   Izlaz: out/c/<br>.png (niz rasta) i out/c/{jezik,zakazivanje,google,odrzavanje}.png, sve sa providnom podlogom i sjenkom."""
import sys,json; sys.path.insert(0,'/home/claude/tri')
from maketa import *
NT='/home/claude/tri/natpisi/'
def scena(w,h,uz):
    S_=s.cisto(uz,w,h); s.S.cycles.max_bounces=5; svijet(lin('#cfe2ee'),.62)
    sunce('sun',(-.62,1,-1.18),'#fff0d6',3.3,3.2); p=kutija('pod',(-60,60),(-60,60),(-.2,0),mat('pod','#bfd6e4',.9),0); p.is_shadow_catcher=True
    kamera((-3.3,-14.5,4.6),(-.02,.35,1.2),zariste=36*15.2/7.75,pomak=(0,.055)); return p
def ploca_tekst(ime,tekst_png,x,y,z,w,h,ugao,boja,bt,m):
    pass
def tekst(t,vel,poz,m,rot=0,deb=.01,font=None):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=vel; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=deb
    if font: c.font=bpy.data.fonts.load(font)
    o=bpy.data.objects.new('t',c); s.S.collection.objects.link(o); o.location=poz; o.rotation_euler=(math.pi/2,0,rot); o.data.materials.append(m); return o
FONT='/home/claude/tri/mona.ttf'
def osnova(k,p,holdout=False):
    """k: 0..1 krilo, 1..2 prodavnica"""
    m=M(); glavna(m,1,True); a=odskok(min(1,k)**1.6) if k<1 else 1; b=odskok((k-1)**1.6) if k>1 else 0
    if k>0: krilo(m,a)
    if k>1: prodavnica(m,b)
    kutija('staza',(-.42,.42),(-4,0),(0,.012),m.staza,0) if False else None
    stablo(m,-2.75,2.6,2.9,.62); stablo(m,-1.75,3.3,2.2,.5); stablo(m,3.15,2.7,2.5,.56); grm(m,1.28,-.12,.24) if k==0 else None
    kutija('prag',(-.62,.62),(-.3,0),(0,.07),m.kr2,.012); return m
def dodatak(ime,jezik='nas'):
    m=M(); f=FONT
    if ime=='jezik':
        x,y=-2.55,-2.05; cijev('st',(x,y,0),(x,y,1.3),.035,m.drvo); kugla('vr',(x,y,1.32),.055,m.drvo)
        def strela(z,sm,b,bt,t,rot):
            L=.62; pts=[(-L*.8,-.15),(L*.62,-.15),(L*.85,0),(L*.62,.15),(-L*.8,.15)] ; pts=[(a*sm,c) for a,c in pts]
            o=profil('str',pts,(-.03,.03),b,.01); o.location=(x+sm*.12,y-.05,z); o.rotation_euler=(0,0,rot)
            q=tekst(t,.19,(x+sm*.12+math.sin(rot)*.035,y-.05-.034*math.cos(rot),z-.005),bt,rot,.002,f)
        strela(1.06,1,m.ti,mat('b','#ffffff',.6),'Hello',-.12); strela(.7,-1,mat('bj','#ffffff',.6),m.ti,'Dobro došli' if False else 'Zdravo',.12)
    if ime=='zakazivanje':
        x,y=2.62,-1.15
        for q in(-.36,.36): cijev('no',(x+q,y+.03,0),(x+q,y+.03,.42),.03,m.ti)
        kutija('kal',(x-.56,x+.56),(y-.03,y+.05),(.36,1.36),mat('bj','#ffffff',.6),.03); kutija('kg',(x-.565,x+.565),(y-.045,y+.055),(1.14,1.375),m.cr,.03)
        for q in(-.3,.3): cijev('pr',(x+q,y-.0,1.3),(x+q,y-.0,1.5),.025,m.ti)
        for i in range(12):
            r,k=divmod(i,4); a=x-.36+k*.24; b=1.0-r*.21; kutija('d',(a-.075,a+.075),(y-.048,y-.03),(b-.06,b+.06),m.jz if i==6 else mat('sv','#cbd8d4',.8),.012)
    if ime=='google':
        x,y=1.18,-1.75; r=.33; z=1.02
        kugla('pin',(x,y,z),r,m.cr,seg=48); cijev('vrh',(x,y,.1),(x,y,z-.17),.012,m.cr,r*.88,48); d=Vector((-3.3-x,-14.5-y,4.6-z)).normalized(); c0=Vector((x,y,z)); cijev('ok',tuple(c0+d*(r+.004)),tuple(c0+d*.1),.14,mat('bj','#ffffff',.5),None,40)
        kugla('sj',(x,y,.0),.3,mat('kr','#e0503a',.8),(1,1,.03),40)
    if ime=='odrzavanje':
        ljestve(m,-.5,-.66,2.05,.56); ko=mat('kom','#2f6df6',.7); ro=mat('rad','#22324a',.7); koza=mat('koza','#d9a07a',.6); zu=mat('kac','#ffc62e',.35)
        osoba((-.5,-.62,.8),1.0,.0,None,(ko,ro,koza,m.ti),{1:((.118,0,.79),(.2,.08,.9),(.25,.16,1.06)),-1:((-.118,0,.79),(-.16,.09,.68),(-.1,.2,.74))},zu,.12)
        cijev('dr',(-.225,-.36,1.8),(-.2,-.24,1.98),.014,m.drvo); kutija('krpa',(-.29,-.11),(-.26,-.2),(1.95,2.08),mat('sund','#f6bf3b',.9),.02)
    return m
def radi(sta,w,h,uz,put):
    p=scena(w,h,uz)
    if isinstance(sta,(int,float)): osnova(sta,p); s.snimi(put,True)
    else:
        # kuća zaklanja dodatak i prima njegovu sjenku, ali se sama ne vidi
        dodatak(sta); prije=set(bpy.data.objects); 
        s.snimi(put,True)
if __name__=='__main__':
    import subprocess
    if sys.argv[1]=='proba':
        for k,n in((0,'c0'),(1,'c1'),(2,'c2'),('jezik','cj'),('zakazivanje','cz'),('google','cg'),('odrzavanje','co')): radi(k,540,420,20,f'/tmp/v/{n}.png')
    elif sys.argv[1]=='sredina':
        for i in range(1,16):
            if i!=8: radi(i/8,720,560,30,f'/home/claude/tri/out/c/{i:02d}.png')
        print('SREDINA GOTOVA',flush=True)
    else:
        os.makedirs('/home/claude/tri/out/c',exist_ok=True); N=8
        for i in [0,N,2*N]+[k for k in range(2*N) if k%N]:
            t=time.time(); radi(i/N,*((1080,840,44) if i%N==0 else (720,560,26)),f'/home/claude/tri/out/c/{i:02d}.png'); print('kadar',i,round(time.time()-t,1),flush=True)
        for k in('jezik','zakazivanje','google','odrzavanje'): radi(k,1080,840,44,f'/home/claude/tri/out/c/{k}.png'); print(k,flush=True)
