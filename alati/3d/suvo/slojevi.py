"""Slojevi krova: svaki sloj posebna providna slika iz iste ortografske kamere, pa se u pregledniku razdvajaju bez gubitka oštrine."""
import sys; sys.path.insert(0,'/home/claude/krov')
import krov as k; from krov import *
b='--brzo' in sys.argv; koji=[a for a in sys.argv[1:] if not a.startswith('--')] or ['crijep','letve','folija','daske','rogovi','vuna']
W0,H0=2000,1300; q=.32 if b else 1; X=2.15; UD=6*KOR+.02
def baza(uz): k.cisto(uz,round(W0*q),round(H0*q),True,eksp=.15,look='AgX - Medium High Contrast'); nebo('/home/claude/krov/studio.hdr',150,1.1,sat=0); povrs((-5,-4,7),(0,1,.6),3.2,'#fff1df',420); povrs((5,3,6),(0,1,.6),4,'#dfe9f5',170)
NIV={'crijep':.125,'letve':.075,'folija':.040,'daske':.018,'rogovi':0,'vuna':-.03,'plafon':-.21}
def sloj(s):
    random.seed(9)
    if s=='crijep':
        g=glina(.0); ms=crijep_mreze(g); polje(ms,-X,X-.001,0,6,None,1.0,.03)
    if s=='letve':
        d=drvo(os_=0); x=-X+.12
        for r in range(6): u=.265+r*KOR; kutija('l',(-X-random.uniform(0,.05),X+random.uniform(0,.05)),(u,u+.045),(.025,.052),d,.002,ROT)
        d2=drvo(os_=1)
        for i in range(6): kutija('kl',(x,x+.05),(0-.02,UD+random.uniform(-.01,.03)),(0,.025),d2,.002,ROT); x+=(2*X-.29)/5
    if s=='folija':
        c=Cv('fol'); o=c.koord('Object'); f=c.sum(o,2.2,4,.5,.6); c.ul('Base Color','#2b4a63').ul('Roughness',.42).ul('Specular IOR Level',.5); n=c.bump(f,.35,.03); n=c.bump(c.sum(o,420,2),.12,.001,n); c.L(n,c.b.inputs['Normal'])
        for j,(a,b_) in enumerate(((0,1.12),(1.0,UD))):
            N=90;Mx=20;V=[];F=[]
            for m in range(Mx+1):
                for i in range(N+1):
                    x=-X+2*X*i/N; u=a+(b_-a)*m/Mx; sag=.012*math.sin(x*5.8)**2; V.append((x,u,j*.004+.004*noise.noise(Vector((x*2.3,u*2.7,j)))-sag*.5+.01))
            for m in range(Mx):
                for i in range(N): q_=m*(N+1)+i; F.append((q_,q_+1,q_+N+2,q_+N+1))
            o_=mreza('f',V,F,c.m,True,mat_=ROT); o_.modifiers.new('s','SOLIDIFY').thickness=.0015
    if s=='daske':
        d=drvo('#b98a58','#7d5532','#d2a873',os_=0); u=0
        while u<UD-.02: h=min(.118,UD-u); kutija('d',(-X+random.uniform(-.03,.0),X+random.uniform(0,.03)),(u+.0015,u+h-.0015),(-.011,.011),d,.0018,ROT); u+=.12
    if s=='rogovi':
        d=drvo('#a5784a','#6b4627','#c59c68',os_=1)
        for i in range(6): x=-X+.05+i*(2*X-.2)/5; kutija('r',(x,x+.1),(-.05,UD+.05),(-.17,0),d,.005,ROT)
    if s=='vuna':
        c=Cv('vuna'); o=c.koord('Object',(1,1,3)); v1=c.sum(o,16,9,.75,.8); v2=c.sum(c.koord('Object',(1,1,9)),7,6,.7,.5); c.ul('Base Color',c.mix(.5,c.rampa(v1,(.28,'#8c6a33'),(.5,'#c9a259'),(.75,'#e8cd90')),c.rampa(v2,(.3,'#a98646'),(.7,'#ead29b')))).ul('Roughness',1).ul('Specular IOR Level',.05); n=c.bump(v1,1,.03); c.L(n,c.b.inputs['Normal'])
        for i in range(5):
            a=-X+.15+i*(2*X-.2)/5+.006; b_=-X+.05+(i+1)*(2*X-.2)/5-.006; Nx,Ny=26,60; V=[];F=[]
            def P(x,u,z): e=.012*noise.noise(Vector((x*14,u*14,z*20+i)))+.006*noise.noise(Vector((x*45,u*45,z*50))); return (x+e*.6,u+e*.6,z+e)
            for zt in(0,1):
                for m in range(Ny+1):
                    for l in range(Nx+1): V.append(P(a+(b_-a)*l/Nx,UD*m/Ny,-.155+.15*zt))
            L=Nx+1; T=L*(Ny+1)
            for m in range(Ny):
                for l in range(Nx): q_=m*L+l; F.append((T+q_,T+q_+1,T+q_+L+1,T+q_+L)); F.append((q_+L,q_+L+1,q_+1,q_))
            for l in range(Nx): F.append((l,l+1,T+l+1,T+l)); q_=Ny*L+l; F.append((q_+1,q_,T+q_,T+q_+1))
            for m in range(Ny): q_=m*L; F.append((q_+L,q_,T+q_,T+q_+L)); q_+=Nx; F.append((q_,q_+L,T+q_+L,T+q_))
            mreza('v',V,F,c.m,True,mat_=ROT)
    if s=='plafon': kutija('p',(-X,X),(0,UD),(-.0125,.0125),prosto('#e9e6df',.92),.003,ROT)
J={}
for s in koji:
    baza(20 if b else 80); sloj(s)
    for o in k.S.collection.objects:
        if o.type=='MESH': o.matrix_world=Matrix.Translation(Q(0,0,NIV[s]))@o.matrix_world
    sr=Q(0,UD/2,0); smj=Vector((-.62,-1,.50)).normalized(); kamera(sr+smj*14,sr,50,(0,0),orto=5.35)
    snimi(f'/home/claude/krov/out/sloj-{s}{"-b" if b else ""}.png'); print('GOTOVO',s,flush=True)
ex=[tacka(Q(0,UD/2,n)) for n in(0,1)]; json.dump({'normala':[ex[1][0]-ex[0][0],ex[1][1]-ex[0][1]],'gore':[a-b_ for a,b_ in zip(tacka(sr+Vector((0,0,1))),tacka(sr))]},open('/home/claude/krov/out/slojevi.json','w')); print(open('/home/claude/krov/out/slojevi.json').read())
