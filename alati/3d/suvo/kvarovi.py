"""Četiri mjesta na kojima krov najčešće popusti, izbliza i poslije kiše."""
import sys; sys.path.insert(0,'/home/claude/krov')
import krov as k; from krov import *
import bmesh
b='--brzo' in sys.argv; koji=[a for a in sys.argv[1:] if not a.startswith('--')] or ['dimnjak','plafon','prozor','strep']
W0,H0=1440,1080; q=.42 if b else 1
def baza(): k.cisto(20 if b else 44,round(W0*q),round(H0*q),False,eksp=.35); nebo('/home/claude/krov/nebo.hdr',222,.62,'#c6d3de',.55)
def povrs(*a,**kw):
    o=k.povrs(*a,**kw); o.visible_glossy=a[3]!='#ffd9ae'; return o
def rdja():
    c=Cv('rdja'); g=c.koord('Object'); f=c.sum(g,7,9,.7,.5); r=c.rampa(f,(.46,0.0),(.58,1.0)); s_=c.sum(g,38,6,.7); b_=c.mix(r,c.rampa(s_,(.3,'#6f787d'),(.7,'#949da1')),c.rampa(s_,(.3,'#4a2413'),(.5,'#7d3f1e'),(.7,'#a65f2c')))
    c.ul('Base Color',b_).ul('Metallic',c.rampa(f,(.46,.9),(.56,.05))).ul('Roughness',c.rampa(f,(.46,.3),(.56,.85))); n=c.bump(c.sum(g,60,6,.7),.35,.003); n=c.bump(c.sum(g,3,3,.5),.25,.012,n); c.L(n,c.b.inputs['Normal']); return c.m
def list_mreze():
    """Jesenje lišće: pet oblika, svaki malo uvijen."""
    izl=[]
    for v in range(6):
        random.seed(40+v); L=1; W=random.uniform(.30,.44); N=14; M=6; V=[];F=[]
        for i in range(N+1):
            t=i/N; w=W*math.sin(math.pi*min(1,t**.72))**.85*(1+.10*math.sin(t*34)*(t*(1-t)*4))+.004; kr=random.uniform(.25,.6)
            for j in range(-M,M+1):
                s_=j/M; x=s_*w; y=t*L; z=.20*abs(s_)**1.4*W+.16*math.sin(t*2.6+v)-.05*math.sin(t*9+v)*abs(s_)+.05*noise.noise(Vector((x*5,y*4,v))); V.append((x,y,z))
        X=2*M+1; F=[(i*X+j,i*X+j+1,(i+1)*X+j+1,(i+1)*X+j) for i in range(N) for j in range(X-1)]
        o0=len(V); [V.extend([(-.008,-.28*(1-t_),.03*math.sin(t_*3)),(.008,-.28*(1-t_),.03*math.sin(t_*3))]) for t_ in(0,.33,.66,1.04)]; F+=[(o0+2*i,o0+2*i+1,o0+2*i+3,o0+2*i+2) for i in range(3)]
        c=Cv('list'); o=c.koord('Object'); w_=c.mat('MULTIPLY',c.N('ShaderNodeObjectInfo').outputs['Random'],40.0); inf=c.N('ShaderNodeObjectInfo').outputs['Random']
        bo=c.rampa(inf,(0,'#4b2b14'),(.25,'#8a4a18'),(.45,'#b9741f'),(.62,'#5d3418'),(.8,'#a3401a'),(1,'#7b6a25')); bo=c.mix(c.rampa(c.sum(o,5,7,.7,.4,w_),(.45,0.0),(.7,.8)),bo,'#2a170c'); c.ul('Base Color',bo).ul('Roughness',.34).ul('Specular IOR Level',.55).ul('Coat Weight',.5); c.b.inputs['Coat Roughness'].default_value=.12
        n=c.bump(c.sum(c.koord('Object',(9,3,3)),2,5,.6),.4,.03); c.L(n,c.b.inputs['Normal'])
        me=bpy.data.meshes.new('list'); me.from_pydata(V,[],F); me.update(); me.materials.append(c.m); [setattr(p,'use_smooth',True) for p in me.polygons]; izl.append(me)
    return izl
def list_(ms,M,vel):
    o=bpy.data.objects.new('l',random.choice(ms)); S_=k.S; S_.collection.objects.link(o); o.matrix_world=M@Matrix.Rotation(random.uniform(0,6.28),4,'Z')@Matrix.Rotation(random.gauss(0,.35),4,'X')@Matrix.Rotation(random.gauss(0,.35)+(math.pi if random.random()<.4 else 0),4,'Y')@Matrix.Scale(vel*random.uniform(.75,1.3),4)
def presjeci(me,ugao,pomak,strana,am=.018):
    """Prelomi crijep po nazubljenoj liniji: iskrivi, presijeci ravno, ispravi nazad."""
    m=me.copy(); bm=bmesh.new(); bm.from_mesh(m); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>.012],cuts=2,use_grid_fill=True)
    d=Vector((math.cos(ugao),math.sin(ugao),0)); t=Vector((-d.y,d.x,0)); f=lambda p:(am*noise.noise(Vector((p.dot(t)*28,1.7,p.z*20)))+am*.45*noise.noise(Vector((p.dot(t)*90,4.1,p.z*60))))
    for v in bm.verts: v.co+=d*f(v.co)
    g=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=d*pomak,plane_no=d,clear_outer=strana>0,clear_inner=strana<0); ed=[e for e in g['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]
    try: bmesh.ops.triangle_fill(bm,edges=ed,use_beauty=True)
    except Exception as e: print(e)
    for v in bm.verts: v.co-=d*f(v.co)
    bm.normal_update(); bm.to_mesh(m); bm.free(); [setattr(p,'use_smooth',True) for p in m.polygons]; m.set_sharp_from_angle(angle=math.radians(35)); return m
def podloga(x0,x1,u1,folija='#2f5f86'):
    c=Cv('fol'); o=c.koord('Object'); f=c.sum(o,2.6,4,.5,.6); c.ul('Base Color',folija).ul('Roughness',.35); n=c.bump(f,.4,.02); c.L(n,c.b.inputs['Normal']); kutija('fo',(x0,x1),(-.05,u1),(-.075,-.07),c.m,0,ROT)
    d=drvo('#7f6242','#4c3522','#9a7a54',os_=0); r=0
    while .265+r*KOR<u1: kutija('le',(x0,x1),(.265+r*KOR,.31+r*KOR),(-.045,-.018),d,.002,ROT); r+=1
def mahovina(tac,vel=1):
    """Busenčići mahovine: sitne neravne kugle."""
    c=Cv('mah'); o=c.koord('svijet'); f=c.sum(o,170,5,.8); c.ul('Base Color',c.rampa(f,(.3,'#1d260c'),(.5,'#465520'),(.72,'#8a9440'))).ul('Roughness',.95); n=c.bump(f,1,.012); c.L(n,c.b.inputs['Normal'])
    for i,(p,r) in enumerate(tac):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4,radius=1,location=p); o=bpy.context.object; o.data.materials.append(c.m); r*=vel; s_=random.uniform(.7,1.4)
        for v in o.data.vertices: v.co=v.co*(1+.34*noise.noise(v.co*1.8+Vector((i,0,0)))+.16*noise.noise(v.co*5+Vector((i,3,0))))
        o.matrix_world=Matrix.Translation(p)@ROT@Matrix.Rotation(random.uniform(0,6),4,'Z')@Matrix.Diagonal((r*s_,r/s_,r*.42,1)); [setattr(z,'use_smooth',True) for z in o.data.polygons]
def sc_dimnjak():
    baza(); g=glina(.95); ms=crijep_mreze(g); ml=rdja(); DX,DU=0,3.05; rupa=lambda x,u,r,i: abs(x-DX)<.47 and abs(u-DU)<.42
    polje(ms,-3.01,3.01,-.02,15,rupa,1.3); tp=prosto('#1a1310',.9); kutija('pod',(-3,3),(-.05,5),(-.09,-.06),tp,0,ROT)
    x0,x1,y0,y1,p=dimnjak(DX,DU,mc=cigla(),mm=beton('#8d857a','#5f5850'),ml=ml,kapa=False,vis=1.6); opsav(x0,x1,DU,y0,y1,ml)
    for o in list(k.S.collection.objects):
        if o.name.startswith('pr'): bpy.data.objects.remove(o)
    # prednji lim se odlijepio i povio, iza njega je crna rupa
    N,Mz=60,16; V=[];F=[]; z0=y0*math.tan(A)
    for j in range(Mz+1):
        for i in range(N+1):
            t=i/N; h=j/Mz; od=.115*max(0,(t-.22)/.78)**1.7*h**1.35+.012*math.sin(t*19)*h; V.append((x0-.015+(x1-x0+.03)*t,y0-.008-od,z0+.03+.235*h-.045*(od/.115)*h+.006*noise.noise(Vector((t*9,h*3,0)))))
    F=[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(Mz) for i in range(N)]; o=mreza('kr',V,F,ml,True); o.modifiers.new('s','SOLIDIFY').thickness=.0035
    crn=prosto('#050404',1); kutija('pukotina',(x0+.17,x1-.06),(y0-.0035,y0+.02),(z0+.03,z0+.205),crn,.001)
    if 0: mahovina([(Q(random.uniform(-.75,.75),random.uniform(2.28,2.5),.03+random.uniform(0,.02)),random.uniform(.012,.034)) for _ in range(26)])
    povrs((-3.5,-1,4.5),(0,2.4,2),2.4,'#ffd9ae',150); povrs((4,1,5),(0,2.4,2),3,'#bcd4ea',160)
    kamera((-1.12,.45,2.66),(.05,2.20,1.93),44,(.02,-.15),otvor=5.6,fokus=2.15)
def sc_plafon():
    baza(); g=glina(.95); ms=crijep_mreze(g); X0=-3.01; R_,I_=4,13; ox,ou=X0+I_*SIR,-.02+R_*KOR
    def fn(r,i,x,u):
        if (r,i)==(R_+1,I_+1): return dict(du=-.085,dx=.012,kw=dict(okret=-.075))
        if (r,i)==(R_,I_-1): return dict(kw=dict(okret=.02))
    polje(ms,X0,3.01,-.02,12,lambda x,u,r,i:(r,i)==(R_,I_),1.4,fn=fn); podloga(-3,3,4.2)
    a=presjeci(ms[1],1.12,.235,1); c=presjeci(ms[1],1.12,.235,-1)
    o=postavi(a,ox-.012,ou-.055,.004,.10,.0); o.name='p1'
    o=postavi(c,ox+.03,ou-.005,.012,-.16,-.015); o.name='p2'
    random.seed(8)
    for i in range(16): # krhotine
        d=presjeci(ms[2],random.uniform(0,3),random.uniform(.03,.12),1,.01) if i<0 else None
        x,u=ox+random.uniform(-.05,.26),ou+random.uniform(-.42,.12); r=random.uniform(.004,.014); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=r,location=Q(x,u,.038+r*.3)); o=bpy.context.object; o.data.materials.append(g); o.rotation_euler=(random.random()*6,random.random()*6,0); o.scale=(1,random.uniform(.5,1.2),random.uniform(.3,.7))
    povrs((-3,-1.5,3.5),(ox,1.3,1),2,'#ffd9ae',120); povrs((3.5,2,4.5),(ox,1.3,1),3,'#bcd4ea',150)
    m=Q(ox+.10,ou+.10,.0); kamera(m+Vector((-.62,-1.18,.98)),m,42,(0,-.04),otvor=5.6)
def sc_prozor():
    baza(); g=glina(.95); ms=crijep_mreze(g); ml=lim('#5a6267',.36); PX,PU=0,1.55; rupa=lambda x,u,r,i: abs(x-PX)<.49 and PU-.1<u<PU+1.22
    polje(ms,-3.01,3.01,-.02,14,rupa,1.2); tp=prosto('#1a1310',.9)
    for a,b_,c_,d_ in((-3,-.4,-.05,4.6),(.4,3,-.05,4.6),(-.4,.4,-.05,PU),(-.4,.4,PU+1.2,4.6)): kutija('pod',(a,b_),(c_,d_),(-.09,-.06),tp,0,ROT)
    prozor(PX,PU,ram=prosto('#1c2124',.35),sj=ml,stk=staklo(),jac=.8,svjetlo='#ff9d45')
    for o in list(k.S.collection.objects):
        if o.name.startswith('dno'): bpy.data.objects.remove(o)
    m=Q(.03,PU+1.03,.1); kam=m+Vector((-.98,-1.12,1.42)); zf=Q(0,PU,0).z-1.15; cilj=Q(-.10,PU+.60,.1); t_=(zf-kam.z)/(cilj.z-kam.z); kp=kam+(cilj-kam)*t_
    kutija('pod2',(-3,4),(kp.y-3,kp.y+3),(zf-.02,zf),drvo('#8a5f3a','#5a3a22','#a97c50',os_=0,hr=.4),0); kutija('zd',(-3,4),(kp.y+1.0,kp.y+1.1),(zf,zf+3),prosto('#d9cdb8',.9),0)
    for i in range(30): kutija('fuga',(-3,4),(kp.y-2+i*.13,kp.y-1.996+i*.13),(zf,zf+.0006),prosto('#24170e',.9),0)
    pl=lim('#aab3b7',.28,.2); r0,r1,hk=.125,.165,.27; N=48; V=[(kp.x+rr*math.cos(6.2832*i/N),kp.y+rr*math.sin(6.2832*i/N),zz) for rr,zz in((r0,zf+.003),(r0*1.02,zf+.02),(r1,zf+hk),(r1+.006,zf+hk+.004),(r1+.006,zf+hk-.006)) for i in range(N)]
    ko=mreza('kanta',V,[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(4) for i in range(N)]+[tuple(range(N))[::-1]],pl,True); ko.modifiers.new('s','SOLIDIFY').thickness=.002
    vd=Cv('voda'); vd.ul('Base Color','#33424a').ul('Roughness',.02); rg=vd.N('ShaderNodeTexWave'); rg.wave_type='RINGS'; rg.rings_direction='SPHERICAL'; rg.inputs['Scale'].default_value=14; vd.L(vd.koord('Object'),rg.inputs[0]); vd.L(vd.bump(rg.outputs[0],.35,.004),vd.b.inputs['Normal']); kr=r0+(r1-r0)*.72; w_=mreza('vod',[(kr*math.cos(6.2832*i/N),kr*math.sin(6.2832*i/N),0) for i in range(N)],[tuple(range(N))],vd.m); w_.location=(kp.x,kp.y,zf+hk*.72)
    for i,(dx,dy,rr) in enumerate(((-.20,.05,.05),(.21,-.12,.035),(.05,-.24,.06),(-.12,-.2,.02))): bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=1,location=(kp.x+dx,kp.y+dy,zf)); o=bpy.context.object; o.scale=(rr,rr*.8,.004); o.data.materials.append(vd.m); [setattr(z,'use_smooth',True) for z in o.data.polygons]
    k.povrs((kp.x-.9,kp.y-.6,zf+1.0),(kp.x,kp.y,zf),.5,'#ffb365',26)
    ls=list_mreze(); random.seed(12)
    for i in range(170): # čep iznad prozora
        x=random.gauss(0,.24); 
        if abs(x)>.52: continue
        u=PU+1.21+abs(random.gauss(0,.075)); list_(ls,Matrix.Translation(Q(x,u,.095+random.uniform(0,.075)*math.exp(-(x/.3)**2)))@ROT,.105)
    for i in range(16): list_(ls,Matrix.Translation(Q(random.uniform(-1.1,1.1),random.uniform(1.0,3.4),.075))@ROT,.095)
    for x_,u_ in((.20,2.36),(-.27,1.78)): list_(ls,Matrix.Translation(Q(x_,u_,.112))@ROT,.09)
    povrs((-3.5,0,5),(0,2.4,2),2.2,'#ffd9ae',130); povrs((3.5,3,6),(0,2.4,2),3,'#bcd4ea',210)
    m=Q(.03,PU+1.03,.1); kamera(m+Vector((-.98,-1.12,1.42)),m,37,(0,-.09),otvor=6.3)
def sc_strep():
    baza(); g=glina(.95); ms=crijep_mreze(g); ml=lim('#7d878c',.3); polje(ms,-3.01,3.01,-.02,9,None,1.2); kutija('pod',(-3,3),(-.02,3),(-.09,-.06),prosto('#1a1310',.9),0,ROT); r=.085
    cy,cz=oluk(-3,3,ml,r=r); kutija('ceona',(-3,3),(cy+r+.004,cy+r+.03),(cz-.16,cz+.06),drvo('#6b4a2c','#3d2816','#86603b',os_=0),.003)
    c=Cv('voda'); o=c.koord('svijet'); c.ul('Base Color','#2a2114').ul('Roughness',.03).ul('Specular IOR Level',.6); n=c.bump(c.sum(o,26,3,.5,.3),.12,.004); c.L(n,c.b.inputs['Normal']); mreza('vo',[(-3,cy-r+.003,cz-.006),(3,cy-r+.003,cz-.006),(3,cy+r-.003,cz-.006),(-3,cy+r-.003,cz-.006)],[(0,1,2,3)],c.m)
    ls=list_mreze(); random.seed(21)
    for i in range(520):
        x=random.uniform(-1.5,2.8); gus=.62+.5*noise.noise(Vector((x*2.1,0,0)))
        if random.random()>gus: continue
        y=cy+random.uniform(-.8,.8)*r; list_(ls,Matrix.Translation((x,y,cz+.004+random.uniform(0,.055)*gus)),.092)
    for i in range(22): list_(ls,Matrix.Translation(Q(random.uniform(-1.3,2),random.uniform(.0,.7),.07))@ROT,.09)
    sta=staklo()
    for i in range(34): # voda se preliva: kapi po rubu
        x=random.uniform(-1.4,1.9); h=random.uniform(.004,.010); y=cy-r-.012; bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=h,location=(x,y-.002,cz-.02-random.random()*.02)); o=bpy.context.object; o.scale=(1,1,1.5); o.data.materials.append(sta); [setattr(p,'use_smooth',True) for p in o.data.polygons]
    t=Cv('trava'); o=t.koord('svijet'); t.ul('Base Color',t.rampa(t.sum(o,1.3,6,.7),(.3,'#18220f'),(.7,'#3d4a24'))).ul('Roughness',.9); mreza('tr',[(-40,-40,-4),(40,-40,-4),(40,20,-4),(-40,20,-4)],[(0,1,2,3)],t.m); kutija('zid',(-3,3),(cy+.5,cy+.6),(-4,cz),prosto('#d9d2c4',.9),0)
    povrs((-3,-2.5,3.5),(0,0,0),2.2,'#ffd9ae',150); povrs((3,1,4.5),(0,0,0),3,'#bcd4ea',150)
    kamera((-1.02,-.62,.62),(.16,.02,.03),38,(.02,-.05),otvor=5.6,fokus=1.35)
for s in koji: globals()['sc_'+s](); snimi(f'/home/claude/krov/out/kvar-{s}{"-b" if b else ""}.png'); print('GOTOVO',s,flush=True)
