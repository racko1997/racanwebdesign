"""Isti krov, ista kamera: prije i poslije."""
import sys; sys.path.insert(0,'/home/claude/krov')
src=open('/home/claude/krov/kvarovi.py').read().split('for s in koji:')[0].replace("koji=","koji_=").replace("or ['dimnjak','plafon','prozor','strep']","")
exec(src)
W0,H0=2000,1250; q=.33 if b else 1
def scena(doba):
    N=doba=='poslije'; k.cisto(20 if b else 44,round(W0*q),round(H0*q),False,eksp=.1); nebo('/home/claude/krov/nebo.hdr',222,.62,'#d3dde6',.7); sunce((-.75,-.35,.62),'#ffdcb4',3.4,1.2)
    RD=13; UV=RD*KOR+.12; g=glina(.12,0) if N else glina(.15,1); ms=crijep_mreze(g); ml=lim('#4d565b',.34,.25) if N else rdja(); DX,DU=1.05,UV-1.15; rupa0=lambda x,u: abs(x-DX)<.47 and abs(u-DU)<.42
    random.seed(77); XL,XR=-4.5,4.515
    fale={(7,8),(7,9),(8,9),(4,27),(2,15),(10,33)}
    spust={}
    for r,i,d in((6,8,-.14),(6,9,-.05),(8,10,-.09),(5,20,-.11),(5,21,-.16),(3,14,-.07),(9,30,-.08),(1,24,-.13),(3,35,-.12),(10,14,-.06)): spust[(r,i)]=d
    def fn(r,i,x,u):
        uleg=-.055*math.exp(-((x+1.6)/1.3)**2-((u-2.4)/1.3)**2)-.03*math.exp(-((x-3)/.9)**2-((u-1.6)/1)**2)
        f=dict(n=uleg)
        if (r,i) in spust: f.update(du=spust[(r,i)],kw=dict(okret=random.uniform(-.14,.14)))
        return f
    polje(ms,XL,XR,-.02,RD,(lambda x,u,r,i: rupa0(x,u)) if N else (lambda x,u,r,i: rupa0(x,u) or (r,i) in fale),.7 if N else 4.2,fn=None if N else fn)
    if not N: # slomljeni komadi
        for (r,i),a_ in(((7,8),1.2),((4,27),.8),((2,15),1.9)): c=presjeci(ms[1],a_,.2,1); postavi(c,XL+i*SIR+.01,-.02+r*KOR-.05,-.01,random.uniform(-.2,.2))
    podloga(XL,XR,UV,'#3a342d' if not N else '#2f5f86'); zadnja(g,XL,XR,UV-.05)
    sljeme(g,XL,XR-.3,UV,.0,nered=1 if N else 3.2)
    x0,x1,y0,y1,p=dimnjak(DX,DU,mc=cigla() if N else cigla(),mm=beton('#a39a8c','#7f776b') if N else beton('#6b645a','#3f3a34'),ml=ml,kapa=N,vis=1.0 if N else .72,sj=5); opsav(x0,x1,DU,y0,y1,ml)
    if not N: # iskrzan vrh
        mc=cigla(); random.seed(5)
        for i in range(9): a=random.uniform(x0,x1-.2); yy=random.choice((y0,y1-.1)); z=max(o.matrix_world.translation.z for o in [bpy.data.objects[0]]) if 0 else p.z+DU*0+.26*math.tan(A)+.72; kutija('cg',(a,a+.2),(yy,yy+.1),(z,z+.06),mc,.006,Matrix.Rotation(random.uniform(-.02,.02),4,'Z'))
    ol=lim('#4d565b',.34,.25) if N else rdja(); cy,cz=oluk(XL,XR,ol,r=.085)
    # vjetar-lajsna na zabatu
    dm=prosto('#e8e4da',.6) if N else drvo('#6d5f50','#3f352b','#8b7d6b',os_=1)
    for x_ in(XL-.045,): kutija('vj',(x_-.03,x_+.0),(-.05,UV+.02),(-.16,.075),dm,.004,ROT)
    kutija('ceona',(XL,XR),(cy+.09,cy+.115),(cz-.18,cz+.05),dm,.003); zd=prosto('#e9e3d6',.92) if N else beton('#a89f90','#7d7467'); kutija('zid',(XL+.25,XR),(cy+.62,cy+.8),(-4,cz+.2),zd,0); kutija('streha',(XL,XR),(cy+.1,cy+.9),(cz-.2,cz-.18),dm,0)
    if not N:
        ls=list_mreze(); random.seed(4)
        for i in range(150): list_(ls,Matrix.Translation((random.uniform(XL,XR),cy+random.uniform(-.06,.07),cz+random.uniform(0,.05))),.09)
        for i in range(46): list_(ls,Matrix.Translation(Q(random.uniform(XL,XR),random.uniform(0,UV),.07))@ROT,.085)
        random.seed(6); t=[]
        while len(t)<150:
            x=random.uniform(XL,XR); u=random.uniform(.1,UV); 
            if noise.noise(Vector((x*.8,u*.9,2)))>.05: r=int((u+.02)/KOR); t.append((Q(x,-.02+r*KOR+random.uniform(-.015,.05),.05),random.uniform(.015,.05)))
        mahovina(t)
    else: prozor_dodaj=None
    kamera((-3.9,-3.5,2.75),(.25,2.15,1.35),30,(0,0))
for d in(koji_ or ['prije','poslije']): scena(d); snimi(f'/home/claude/krov/out/krov-{d}{"-b" if b else ""}.png'); print('GOTOVO',d,flush=True)
