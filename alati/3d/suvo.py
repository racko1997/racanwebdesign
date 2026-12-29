"""Suvo: kuća u presjeku, po kiši i po suncu. suvo.py {kisa|sunce} {siroko|telefon} [--brzo]  -> out/suvo-*.png i out/suvo-*.json (mjesta mrlja i put vode)"""
import sys,json,math,random; sys.path.insert(0,'/home/claude/tri')
import svijet as s
from svijet import *
doba,kadar=sys.argv[1],sys.argv[2]; brzo='--brzo' in sys.argv; K=doba=='kisa'
RES={'siroko':(2400,1400),'telefon':(1200,1600),'slojevi':(1800,1300)}[kadar]
q=.36 if brzo else 1
s.cisto(20 if brzo else 110,round(RES[0]*q),round(RES[1]*q)); S=s.S
S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast' if K else 'AgX - Medium High Contrast'; S.view_settings.exposure=.35 if K else .1
random.seed(4)
W,D=8.6,6.0; A=math.radians(38); ca,sa,ta=math.cos(A),math.sin(A),math.tan(A)
F2,ZK=2.85,3.85; OV=.6; XE=W/2+OV; ZE=ZK+.2-OV*ta; LS=XE/ca; RZ=ZE+LS*sa
def P(k,u,y,n): return (k*(XE-u*ca+n*sa),y,ZE+u*sa+n*ca)
def kos(ime,k,u,y,n,m,bevel=.0):
    v=[P(k,a,b,c) for c in n for a,b in((u[0],y[0]),(u[1],y[0]),(u[1],y[1]),(u[0],y[1]))]
    f=[(0,1,2,3),(7,6,5,4),(4,5,1,0),(5,6,2,1),(6,7,3,2),(7,4,0,3)]
    if k<0: f=[t[::-1] for t in f]
    o=obj(ime,v,f,m,bevel); return o
def sum_mat(ime,b1,b2,skala,hrap,bump=.0,razvuci=(1,1,1),spec=.35,det=6):
    m=mat(ime,b1,hrap,spec=spec); t=m.node_tree; b=t.nodes['Principled BSDF']
    c=t.nodes.new('ShaderNodeTexCoord'); mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=razvuci; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=skala; n.inputs['Detail'].default_value=det
    r=t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.34; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=(*lin(b1),1); r.color_ramp.elements[1].color=(*lin(b2),1)
    t.links.new(c.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],n.inputs['Vector']); t.links.new(n.outputs[0],r.inputs[0]); t.links.new(r.outputs[0],b.inputs['Base Color'])
    if bump: bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=bump; bu.inputs['Distance'].default_value=.02; t.links.new(n.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal'])
    return m
mokro=.28 if K else .62
fas=sum_mat('fas','#e7e2d6','#d8d2c4',3,.85,.12); unut=mat('unut','#efe6d6',.9); unut2=mat('unut2','#5f8580',.9); pla=mat('pla','#f1ebdf',.92)
drvo=sum_mat('drvo','#b98552','#96653a',6,.6,.1,(1,9,9)); daska=sum_mat('daska','#c99a63','#a97743',5,.65,.1,(9,1,9)); pod=sum_mat('pod','#9a6b43','#7b5232',4,.42,.05,(1,7,7))
vuna=sum_mat('vuna','#e3b84a','#c99a2c',14,.95,.8); folija=mat('fol','#1c5fd0',.32 if K else .45,spec=.5); beton=sum_mat('bet','#9da0a0','#83878a',8,.85,.2)
lim=mat('lim','#7d8a92',.28,metal=.9); blok=sum_mat('blok','#b5603d','#9c4b2d',9,.85,.25); malter=mat('malt','#c9c2b4',.9); ta_=mat('tam','#20303a',.5); bij=mat('bij','#f4f1ea',.5)
# crijep: jedan komad, umnožen
def crijep_mat():
    m=mat('crijep','#b04a2c',mokro,spec=.55); t=m.node_tree; b=t.nodes['Principled BSDF']; o=t.nodes.new('ShaderNodeObjectInfo'); r=t.nodes.new('ShaderNodeValToRGB')
    e=r.color_ramp.elements; e[0].color=(*lin('#8f3520'),1); e[1].color=(*lin('#c8603a'),1); x=e.new(.5); x.color=(*lin('#ad472a'),1); t.links.new(o.outputs['Random'],r.inputs[0])
    c=t.nodes.new('ShaderNodeTexCoord'); n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=5; mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=.45
    t.links.new(c.outputs['Object'],n.inputs['Vector']); t.links.new(r.outputs[0],mx.inputs[6]); t.links.new(n.outputs[0],mx.inputs[7]); t.links.new(mx.outputs[2],b.inputs['Base Color']); return m
cr=crijep_mat(); TW,TL,KOR=.24,.44,.345
def crijep_mesh():
    N=12; pr=[]
    for i in range(N+1):
        t=i/N; x=(t-.5)*TW*1.12; z=.036*math.sin(t*2*math.pi-math.pi*.15)+.02; pr.append((x,z))
    v=[]; f=[]
    for yk,dz in((0,0),(TL,-.0)):
        for d in(0,-.016): v+=[(x,yk,z+d+dz) for x,z in pr]
    n=N+1
    for i in range(N):
        f+=[(i,i+1,2*n+i+1,2*n+i),(n+i+1,n+i,3*n+i,3*n+i+1),(n+i,n+i+1,i+1,i)]
    f+=[(0,2*n,3*n,n),(N,n+N,3*n+N,2*n+N)]
    me=bpy.data.meshes.new('crijep'); me.from_pydata(v,[],f); me.update(); me.materials.append(cr)
    for p in me.polygons: p.use_smooth=len(p.vertices)==4
    return me
cm=crijep_mesh()
from mathutils import Matrix
def crijep(k,u,y,du=0,dy=0,rot=0,dn=0):
    o=bpy.data.objects.new('c',cm); S.collection.objects.link(o)
    ex=Vector((0,k*-1,0)) ; ey=Vector((-k*ca,0,sa)); ez=Vector((k*sa,0,ca)); ex=ey.cross(ez)
    M=Matrix((ex,ey,ez)).transposed().to_4x4(); M.translation=Vector(P(k,u+du,y+dy,.155+dn)); o.matrix_world=M@Matrix.Rotation(math.radians(3.2),4,'X')@Matrix.Rotation(rot,4,'Z')
# --- zidovi
def zid_blok(x0,x1,z0,z1):
    kutija('z',(x0,x1),(0.02,D),(z0,z1),fas,0)
    z=z0; r=0
    while z<z1-.02:
        h=min(.24,z1-z); kutija('b',(x0+.035,x1-.02 if x0>0 else x1-.02),(-.012,.05),(z+.008,z+h-.008),blok,.008)
        for j in range(3): xx=x0+.06+j*(x1-x0-.1)/3; kutija('sup',(xx,xx+.05),(-.0135,-.01),(z+.05,z+h-.05),mat('su','#5c2716',.95),0)
        z+=.24
    kutija('ml',(x0,x1),(-.004,.02),(z0,z1),malter,0)
zid_blok(-W/2,-W/2+.32,0,ZK+.05); kutija('nadz',(-W/2,-W/2+.3),(.03,D),(ZK,ZK+.14),fas,0); kutija('nadz',(W/2-.3,W/2),(.03,D),(ZK,ZK+.14),fas,0); zid_blok(W/2-.32,W/2,0,ZK+.05)
# zadnji zid (zabat) i obloge
profil('zab',[(-W/2,0),(W/2,0),(W/2,ZK+.1),(0,ZK+.1+W/2*ta),(-W/2,ZK+.1)],(D-.3,D),fas,0)
profil('zabu',[(-W/2+.3,F2),(W/2-.3,F2),(W/2-.3,ZK),(0,ZK+(W/2-.3)*ta),(-W/2+.3,ZK)],(D-.33,D-.3),mat('zabu','#c9dada',.9),0)
kutija('zp',(-W/2+.3,W/2-.3),(D-.33,D-.3),(0,F2-.25),unut,0)
for x0,x1 in((-W/2+.32,-W/2+.34),(W/2-.34,W/2-.32)): kutija('ob',(x0,x1),(.0,D-.3),(0,F2-.25),unut,0); kutija('ob2',(x0,x1),(0,D-.3),(F2,ZK+.1),pla,0)
# ploče
kutija('tem',(-W/2-.12,W/2+.12),(-.02,D+.1),(-.45,-.02),beton,.01); kutija('pod0',(-W/2+.32,W/2-.32),(-.015,D-.3),(-.02,.06),pod,.006)
kutija('ploca',(-W/2+.02,W/2-.02),(-.02,D-.3),(F2-.24,F2-.05),beton,.01); kutija('pod1',(-W/2+.32,W/2-.32),(-.025,D-.3),(F2-.05,F2),pod,.006); kutija('plaf',(-W/2+.32,W/2-.32),(-.01,D-.3),(F2-.262,F2-.24),pla,0)
kutija('preg',(.55,.7),(2.5,D-.3),(.06,F2-.25),mat('preg','#e9dfcc',.9),.006); 
# --- krov, slojevi. lijeva strana se ljušti prema naprijed
Y1=D+.35
for k in(-1,1):
    st=dict(r=0,d=.3,f=.72,l=1.12,c=1.5) if k<0 else dict(r=0,d=0,f=0,l=0,c=0)
    y=0.0
    while y<D: kos('rog',k,(-.0,LS),(y,y+.12),(-.18,0),drvo,.006); y+=.84
    kos('vuna',k,(OV/ca+.1,LS-.1),(.03,D-.3),(-.165,-.02),vuna,0)
    kos('plafk',k,(OV/ca+.25,LS-.12),(.0,D-.3),(-.215,-.19),pla,0)
    kos('das',k,(-.02,LS),(st['d'],Y1),(.0,.024),daska,.003)
    kos('fol',k,(-.02,LS),(st['f'],Y1),(.024,.032),folija,0)
    y=st['f']+.05
    while y<Y1: kos('klet',k,(0,LS),(y,y+.05),(.032,.07),drvo,.003); y+=.84
    u=.02; 
    while u<LS-.05: kos('letva',k,(u+.26,u+.31),(st['l'],Y1),(.07,.105),drvo,.004); u+=KOR
    i=0; u=-.07
    while u<LS-.18:
        y=st['c']+.12
        # stepenasti rub crijepa sprijeda
        j=0
        while y<Y1:
            skok=(k<0 and j==0 and i%2==1)
            dim=k<0 and abs((P(k,u+.2,0,0)[0])+1.55)<.42 and 2.62<y<3.5
            fali=False
            if not skok and not dim: crijep(k,u,y,random.uniform(-.006,.006),0,random.uniform(-.012,.012),random.uniform(0,.004))
            y+=TW; j+=1
        u+=KOR; i+=1
# sljeme
y=1.5
while y<Y1:
    o=obj('sl',[(.17*math.cos(math.pi*i/10)*(1+.12*e),y+e*.42,RZ+.1+.15*math.sin(math.pi*i/10)*(1+.12*e)+.0) for e in(0,1) for i in range(11)],[(i+1,i,11+i,12+i) for i in range(10)],cr,0,True); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.018; y+=.38
kutija('slg',(-.05,.05),(0,Y1),(RZ-.2,RZ-.02),drvo,.006)
for y in(.84,2.52,4.2): kutija('paj',(-1.75,1.75),(y+.13,y+.21),(RZ-1.62,RZ-1.46),drvo,.008)
# oluci
for k in(-1,1):
    cx,cz=k*(XE+.09),ZE+.02; n=12; pr=[(cx+.085*math.cos(math.pi+math.pi*i/n),cz+.085*math.sin(math.pi+math.pi*i/n)) for i in range(n+1)]+[(cx+.076*math.cos(-math.pi*i/n),cz+.076*math.sin(-math.pi*i/n)) for i in range(n+1)]
    profil('oluk',pr,(-.02 if k>0 else .72,Y1),lim,0); kos('ceo',k,(-.05,-.02),(.0,Y1),(-.2,.02),drvo,.004)
    yy=5.6; cijev('os',(cx,yy,cz-.08),(k*(W/2+.07),yy,cz-.55),.045,lim); cijev('os2',(k*(W/2+.07),yy,cz-.55),(k*(W/2+.07),yy,.15),.045,lim)
cijev('os3',(XE+.09,.1,ZE-.06),(W/2+.08,.1,ZE-.5),.045,lim); cijev('os4',(W/2+.08,.1,ZE-.5),(W/2+.08,.1,.12),.045,lim)
# dimnjak
dx0,dx1,dy0,dy1=-1.88,-1.22,2.75,3.4
kutija('dimu',(dx0,dx1),(dy0,dy1),(F2,RZ-.2),mat('dimu','#efe9dc',.9),.008)
z=RZ-1.9; r=0
cig=sum_mat('cig','#a5492e','#7d3320',7,.8 if not K else .45,.3)
while z<RZ+.75:
    for a in range(3):
        xx=dx0+a*.22; kutija('ci',(xx+.006,xx+.214),(dy0-.006,dy1+.006),(z+.006,z+.074),cig,.006)
    for a in range(3):
        yy=dy0+a*.2167; kutija('ci2',(dx0-.006,dx0+.1),(yy+.006,yy+.21),(z+.006,z+.074),cig,.006)
    z+=.08
kutija('dmal',(dx0+.01,dx1-.01),(dy0+.01,dy1-.01),(RZ-2,RZ+.75),malter,0); kutija('kapa',(dx0-.09,dx1+.09),(dy0-.09,dy1+.09),(RZ+.75,RZ+.85),beton,.012)
for a in((-.17),(.17)): cijev('cv',((dx0+dx1)/2+a*.8,(dy0+dy1)/2,RZ+.85),((dx0+dx1)/2+a*.8,(dy0+dy1)/2,RZ+1.08),.1,cig,.085)
ud=lambda x:(XE+x)/ca
kos('ops',-1,(ud(dx0)-.2,ud(dx1)+.2),(dy0-.16,dy1+.16),(.205,.215),lim,0)
kos('ops2',-1,(ud(dx0)-.42,ud(dx0)+.05),(dy0-.16,dy1+.16),(.225,.235),lim,0)
kutija('ops3',(dx0-.018,dx1+.018),(dy0-.018,dy1+.018),(RZ-2,ZE+ud(dx1)*sa+.32),lim,0)
# krovni prozor, desna strana, gledan iznutra
kp=(2.5,3.72); ky=(3.35,4.35)
kos('kpo',1,(kp[0]-.09,kp[1]+.09),(ky[0]-.09,ky[1]+.09),(-.25,-.21),drvo,.01)
kos('kps',1,kp,ky,(-.262,-.24),svijetli('nebo','#3c6790' if K else '#cfe6f5',.35 if K else 2.2),0); kos('kpr',1,((kp[0]+kp[1])/2-.02,(kp[0]+kp[1])/2+.02),ky,(-.275,-.25),drvo,0)
# --- mrlje
def mrlja(tacke,jac=.85,boja='#7a5a2e',sj=0):
    o=obj('mrlja',tacke,[(0,1,2,3)]); uv=o.data.uv_layers.new()
    for l,c in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=c
    m=bpy.data.materials.new('mr'); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); N=t.nodes.new
    c=N('ShaderNodeTexCoord'); mp=N('ShaderNodeMapping'); mp.inputs['Location'].default_value=(-.5,-.5,0); n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.2; n.inputs['Detail'].default_value=5; n.noise_dimensions='4D'; n.inputs['W'].default_value=sj
    l=N('ShaderNodeVectorMath'); l.operation='LENGTH'; a=N('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.42; r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements
    e[0].position=.0; e[0].color=(.3,.3,.3,1); e[1].position=.66; e[1].color=(0,0,0,1); x=e.new(.52); x.color=(.36,.36,.36,1); x=e.new(.6); x.color=(.72,.72,.72,1)
    d=N('ShaderNodeBsdfPrincipled'); d.inputs['Base Color'].default_value=(*lin(boja),1); d.inputs['Roughness'].default_value=.5; tr=N('ShaderNodeBsdfTransparent'); mx=N('ShaderNodeMixShader'); o_=N('ShaderNodeOutputMaterial'); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=jac
    L=t.links.new; L(c.outputs['UV'],mp.inputs[0]); L(mp.outputs[0],l.inputs[0]); L(c.outputs['UV'],n.inputs['Vector']); L(n.outputs[0],a.inputs[0]); L(l.outputs['Value'],a.inputs[2]); L(a.outputs[0],r.inputs[0]); L(r.outputs[0],mu.inputs[0]); L(mu.outputs[0],mx.inputs[0]); L(tr.outputs[0],mx.inputs[1]); L(d.outputs[0],mx.inputs[2]); L(mx.outputs[0],o_.inputs[0]); o.data.materials.append(m)
def mk(u0,u1,y0,y1,**a): mrlja([P(1,u0,y0,-.222),P(1,u0,y1,-.222),P(1,u1,y1,-.222),P(1,u1,y0,-.222)],**a)
zc=ZE+ud(-1.55)*sa-.25
if K:
    mrlja([(dx0,dy0-.014,3.15),(dx1,dy0-.014,3.15),(dx1,dy0-.014,5.6),(dx0,dy0-.014,5.6)],sj=1,jac=.95); mrlja([(dx0-.014,dy1,3.3),(dx0-.014,dy0,3.3),(dx0-.014,dy0,5.5),(dx0-.014,dy1,5.5)],sj=2)
    mk(2.35,3.75,.5,2.2,sj=3); mk(1.35,2.55,3.1,4.7,sj=4)
    xr=W/2-.342; mrlja([(xr,1.7,F2+.1),(xr,.1,F2+.1),(xr,.1,ZK+.15),(xr,1.7,ZK+.15)],sj=5)
    mrlja([(xr,3.3,-.35),(xr,.0,-.35),(xr,.0,1.15),(xr,3.3,1.15)],jac=.8,boja='#6d6242',sj=6)
# --- sprat: krevet, kanta, lampa, tepih, polica
def krevet(x,y):
    kutija('kr',(x,x+1.5),(y,y+2.1),(F2+.12,F2+.32),drvo,.02); kutija('du',(x+.03,x+1.47),(y+.03,y+2.05),(F2+.32,F2+.54),bij,.07); kutija('pok',(x,x+1.5),(y,y+1.35),(F2+.36,F2+.6),mat('pok','#d0573a',.95),.07)
    for a in(.12,.8): kutija('ja',(x+a,x+a+.58),(y+1.55,y+1.98),(F2+.54,F2+.7),mat('ja','#fbf7ee',.95),.08)
    kutija('uz',(x-.03,x+1.53),(y+2.08,y+2.16),(F2,F2+1.0),drvo,.02)
krevet(-.45,3.3)
kutija('tep',(-.9,1.75),(1.0,2.7),(F2,F2+.022),mat('tep','#2f6f8c',.98),.01); 
kutija('orm',(-3.75,-2.75),(4.6,5.6),(F2,F2+1.35),mat('orm','#e4d8c2',.6),.012); kutija('orl',(-3.26,-3.24),(4.585,4.6),(F2+.05,F2+1.3),ta_,0)
kutija('noc',(1.2,1.62),(4.95,5.4),(F2,F2+.45),drvo,.012); cijev('ln',(1.41,5.17,F2+.45),(1.41,5.17,F2+.65),.02,ta_); cijev('ls',(1.41,5.17,F2+.62),(1.41,5.17,F2+.88),.16,svijetli('ls','#ffcf8a',5 if K else 1.2),.1)
if K:
    kx,ky_=2.02,1.35; cijev('kan',(kx,ky_,F2),(kx,ky_,F2+.34),.14,mat('kan','#1c62d8',.35,spec=.6),.19,32); cijev('vod',(kx,ky_,F2+.29),(kx,ky_,F2+.3),.17,mat('vod','#8fb3c9',.05,spec=.9),.17,32)
    r_=bpy.ops.mesh.primitive_torus_add(major_radius=.19,minor_radius=.012,location=(kx,ky_,F2+.34)); bpy.context.object.data.materials.append(mat('kr','#1c62d8',.35))
    cijev('lok',(kx+.25,ky_-.45,F2+.001),(kx+.25,ky_-.45,F2+.006),.3,mat('lok','#3b2a1c',.03,spec=.9),.28,32)
# --- prizemlje: kuhinja lijevo, soba desno
for i in range(4): kutija('ku',(-3.9+i*.62,-3.9+i*.62+.6),(D-.95,D-.34),(.14,.92),mat('ku%d'%i,'#26566b',.5),.01)
kutija('rad',(-3.95,-1.38),(D-1.0,D-.34),(.92,.97),drvo,.008); kutija('vis',(-3.9,-2.0),(D-.72,D-.34),(1.6,2.25),bij,.01); kutija('fri',(-1.3,-.62),(D-1.0,D-.34),(.06,1.95),mat('fri','#dfe4e6',.35),.03)
kutija('sto',(-2.9,-1.2),(1.7,2.7),(.78,.83),drvo,.012)
for x in(-2.8,-1.35):
    for y in(1.8,2.55): cijev('nog',(x,y,.06),(x,y,.78),.03,drvo)
for x,y,r in((-2.5,1.25,1),(-1.65,1.25,1),(-2.5,3.05,-1),(-1.65,3.05,-1)):
    kutija('sj',(x-.21,x+.21),(y-.2,y+.2),(.46,.51),ta_,.015); kutija('na',(x-.21,x+.21),(y-r*.2-.015,y-r*.2+.015),(.55,.98),ta_,.015)
    for a in(-.18,.18):
        for b in(-.17,.17): cijev('ns',(x+a,y+b,.06),(x+a,y+b,.47),.013,ta_)
cijev('vis',(-2.05,2.2,F2-.26),(-2.05,2.2,1.85),.008,ta_); cijev('sj',(-2.05,2.2,1.62),(-2.05,2.2,1.87),.26,mat('abz','#d0573a',.5),.07,40); kugla('zar',(-2.05,2.2,1.65),.08,svijetli('zar','#ffd9a0',22 if K else 3))
sof=mat('sof','#c98d3a',.95); kutija('s1',(1.1,3.2),(4.4,5.45),(.16,.5),sof,.07); kutija('s2',(1.1,3.2),(5.15,5.55),(.3,1.0),sof,.09); kutija('s3',(1.0,1.25),(4.4,5.5),(.16,.68),sof,.07); kutija('s4',(3.05,3.3),(4.4,5.5),(.16,.68),sof,.07); kutija('jas',(1.4,1.85),(4.95,5.2),(.5,.9),mat('j2','#2f6f8c',.95),.09)
kutija('t2',(1.1,3.4),(2.2,4.2),(.06,.08),mat('te2','#e6dac2',.98),.008); cijev('klub',(2.1,3.2,.08),(2.1,3.2,.42),.36,drvo,.36,40)
cijev('st',(3.5,5.2,.06),(3.5,5.2,1.6),.018,ta_); cijev('sl',(3.5,5.2,1.5),(3.5,5.2,1.85),.24,svijetli('sl','#ffcf8a',4 if K else 1),.15,40)
for x0,x1 in((-3.1,-2.2),(1.5,2.9)): pass
# --- napolju
trava=sum_mat('trava','#2f4a2c' if K else '#6f9a4c','#22381f' if K else '#5a8440',1.2,.9,.5); 
obj('tlo',[(-90,-30,-.3),(90,-30,-.3),(90,160,-.3),(-90,160,-.3)],[(0,1,2,3)],trava)
pl=sum_mat('plo','#4b545a' if K else '#a9a79f','#363f45' if K else '#94928a',2.2,.16 if K else .85,.08,spec=.7)
kutija('staza',(-W/2-1.5,W/2+1.4),(-1.5,D+1.2),(-.34,-.2),pl,.03)
for i in range(7): kutija('sp',(-7.9-i*1.05,-7.0-i*1.05),(-.6+.08*math.sin(i*2),.35+.08*math.sin(i*2)),(-.34,-.24),pl,.03)
if K:
    for x,y,r in((-5.15,-.6,.38),(-3.2,-.95,.6),(2.6,-.9,.7),(5.1,.3,.35),(-5.2,2.9,.33)): cijev('lokv',(x,y,-.2),(x,y,-.194),r,mat('lv','#22303a',.02,spec=1),r,40)
brs=mat('brs','#1f3a2b' if K else '#3f6b45',.95); brt=mat('brt','#274734' if K else '#558055',.95)
jm=[]
for v in range(3):
    pts=[];fc=[]; bpy.ops.object.select_all(action='DESELECT'); ds=[]
    for l in range(7):
        r=1.35*(1-l/7.6)*random.uniform(.92,1.06); z=.7+l*.72; ds.append(cijev('jj',(0,0,z),(0,0,z+1.25),r,(brs,brt,brs)[v],.05,11))
    ds.append(cijev('jd',(0,0,-.4),(0,0,1),.14,drvo))
    for o in ds: o.select_set(True)
    bpy.context.view_layer.objects.active=ds[0]; bpy.ops.object.join(); o=bpy.context.object; o.location=(0,-200,0); jm.append(o.data); bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
def jela(x,y,k,i): o=bpy.data.objects.new('jela',jm[i%3]); S.collection.objects.link(o); o.location=(x,y,-.3+k*0); o.scale=(k,k,k*random.uniform(.95,1.25)); o.rotation_euler=(0,0,random.uniform(0,6))
for i in range(150):
    x=random.uniform(-34,60); y=random.uniform(15,44); 
    if y<20 and -7<x<9: continue
    jela(x,y,random.uniform(.85,1.7),i)
for x,y,k in((9.6,9.5,1.0),(12.4,8.6,.9),(14.5,12,1.2),(-9.5,13.5,.9),(-11.8,14.6,1.05),(17,9,1.1)): jela(x,y,k,int(k*10))
gr=mat('grm','#27432c' if K else '#4f7d44',.95)
for i in range(0):
    x=-W/2-1.9+random.uniform(-.25,.25); y=random.uniform(2.2,7.5); kugla('g',(x,y,.1+random.uniform(0,.3)),random.uniform(.26,.42),gr,seg=14)
for i in range(3):
    n=240; v=[];yy=60+i*22; 
    for j in range(n+1): w=j*44/n; x=-110+j*400/n; h=5+i*5+4*math.sin(w*.7+i*2)+1.7*math.sin(w*1.7+i)+.5*math.sin(w*5+i); v+=[(x,yy,-3),(x,yy,h)]
    obj('brdo',v,[(2*j,2*j+2,2*j+3,2*j+1) for j in range(n)],svijetli('br%d'%i,(['#16242f','#1d2f3d','#253a4a'] if K else ['#7fa08b','#9ab7ab','#b7cdca'])[i],1),0,True)
# --- nebo
t=S.world.node_tree; N=t.nodes.new; L=t.links.new; bg=t.nodes.get('Background') or t.nodes[0]
c=N('ShaderNodeTexCoord'); sx=N('ShaderNodeSeparateXYZ'); r=N('ShaderNodeValToRGB'); e=r.color_ramp.elements
if K: e[0].position=.0; e[0].color=(*lin('#5a7488'),1); e[1].position=.55; e[1].color=(*lin('#152634'),1); x=e.new(.16); x.color=(*lin('#35505f'),1)
else: e[0].position=.0; e[0].color=(*lin('#f4eede'),1); e[1].position=.6; e[1].color=(*lin('#4b92d0'),1); x=e.new(.14); x.color=(*lin('#a9d0ea'),1)
n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3.4; n.inputs['Detail'].default_value=9; n.inputs['Roughness'].default_value=.6; mp=N('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,3.4); r2=N('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position=.4; r2.color_ramp.elements[1].position=.72
mx=N('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[7].default_value=(*lin('#6f8796' if K else '#ffffff'),1); mu=N('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.55 if K else .55
L(c.outputs['Generated'],sx.inputs[0]); L(sx.outputs['Z'],r.inputs[0]); L(c.outputs['Generated'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(n.outputs[0],r2.inputs[0]); L(r2.outputs[0],mu.inputs[0]); L(mu.outputs[0],mx.inputs[0]); L(r.outputs[0],mx.inputs[6]); L(mx.outputs[2],bg.inputs[0]); bg.inputs[1].default_value=.8 if K else .85
# --- svjetla
if K:
    povrsina('l1',(-2.05,2.2,1.55),(-2.05,2.2,0),.6,'#ffc27a',95); povrsina('l1b',(-1.9,.6,2.45),(-1.9,3.5,.6),2.6,'#ffcb8e',60,.5)
    povrsina('l2',(2.3,1.2,2.45),(2.4,4,.5),2.4,'#ffca8c',80,.6); povrsina('l3',(1.41,5.0,F2+.95),(1.2,3,F2+1.6),.4,'#ffbf74',45); povrsina('l4',(-.3,1.0,RZ-1.7),(.9,3.2,F2+.6),1.6,'#ffd09a',150,1.0)
    povrsina('mj',(-14,-3,15),(-2,3,5),5,'#a9cdec',2600); povrsina('mj2',(-6,16,13),(-1,3,6),6,'#8fbfe6',2400)
else:
    sunce('sun',(.62,.62,-.62),'#ffe9c8',4.4,1.2); povrsina('l4',(-.3,1.0,RZ-1.7),(.9,3.2,F2+.6),1.6,'#fff0dc',70,1.0); povrsina('l2',(0,.2,2.4),(0,4,.5),6,'#fff0dc',90,.5)
if kadar=='slojevi': kamera((-9.6,-4.6,8.4),(-2.35,1.25,5.35),zariste=46)
elif kadar=='siroko': kamera((-12.6,-15.6,5.4),(-1.0,3.0,3.75),zariste=34.5,pomak=(-.182,.045))
else: kamera((-13.4,-16.6,5.6),(0,3.0,3.75),zariste=59,pomak=(.02,.13))
# --- put vode: ulaz -> mrlja, tačke u 3D
u=lambda k,a,y,n=.03:P(k,a,y,n)
put={
 'dimnjak':{'tacka':(-1.55,dy0,4.1),'put':[(dx0-.02,dy0-.02,ZE+ud(dx0)*sa+.42),(dx0-.02,dy0-.02,ZE+ud(dx0)*sa+.05),(-1.55,dy0-.02,4.1)]},
 'plafon':{'tacka':P(1,3.0,1.3,-.23),'put':[P(1,LS-.7,.0,.2),P(1,LS-.95,.0,.03),P(1,4.1,.0,.03),P(1,3.35,.1,-.1),P(1,3.0,1.3,-.23)]},
 'prozor':{'tacka':P(1,1.95,3.85,-.23),'put':[P(1,3.85,3.85,-.24),P(1,3.72,3.32,-.25),P(1,2.45,3.3,-.25),P(1,1.95,3.85,-.23)]},
 'strep':{'tacka':(W/2-.35,.9,ZK-.45),'put':[(XE+.09,-.02,ZE+.1),P(1,.9,0,-.05),(W/2-.35,.9,ZK-.45)]},
 'zid':{'tacka':(W/2-.35,1.3,.55),'put':[(W/2+.5,-.02,-.25),(W/2-.17,-.02,.25),(W/2-.35,1.3,.55)]},
}
slo={'crijep':P(-1,3.2,1.75,.2),'letve':P(-1,3.2,1.3,.1),'folija':P(-1,3.2,.92,.03),'daske':P(-1,3.2,.5,.02),'vuna':P(-1,3.2,.0,-.09),'kapa':(-1.55,2.75,RZ+.5)}
J={'velicina':RES,'mjesta':{k:{'t':tacka(v['tacka']),'p':[tacka(a) for a in v['put']]} for k,v in put.items()},'slojevi':{k:tacka(v) for k,v in slo.items()},'kap':[tacka(P(1,3.0,1.3,-.25)),tacka((2.02,1.35,F2+.3))]}
J['unutra']=[tacka(a) for a in((-W/2+.32,0,.06),(W/2-.32,0,.06),(W/2-.32,0,ZK),(0,0,RZ-.45),(-W/2+.32,0,ZK))]
J['pin']=[tacka(a) for a in(P(-1,2.3,2.9,.2),P(-1,4.31,1.3,.1),P(-1,2.65,1.0,.03),P(-1,3.5,.5,.02),P(-1,2.35,.0,-.09))]
json.dump(J,open(f'/home/claude/tri/out/suvo-{kadar}.json','w'))
import time; t0=time.time(); '--mjesta' in sys.argv or snimi(f'/home/claude/tri/out/suvo-{doba}-{kadar}{"-brzo" if brzo else ""}.png'); print('GOTOVO',round(time.time()-t0),'s')
