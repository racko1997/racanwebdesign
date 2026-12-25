"""Slike za male sajtove u izlogu: tanjir, kosa, točak, vaza. mini.py [ime...] [--brzo]"""
import sys,random; sys.path.insert(0,'/home/claude/tri')
from maketa import *
def tok(ime,pr,c,m,seg=96,glatko=True,uvrni=None):
    """Tijelo koje nastaje okretanjem profila [(r,z)] oko ose z."""
    v=[];f=[];n=len(pr)
    for i in range(seg):
        a=2*math.pi*i/seg
        for r,z in pr: v.append((c[0]+r*math.cos(a),c[1]+r*math.sin(a),c[2]+z))
    for i in range(seg):
        for j in range(n-1): k=(i+1)%seg; f.append((i*n+j,k*n+j,k*n+j+1,i*n+j+1))
    o=obj(ime,v,f,m,0,glatko); return o
def kriva(ime,tacke,r,m,sp=False,taper=None):
    c=bpy.data.curves.new(ime,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.resolution_u=24; c.use_fill_caps=True; p=c.splines.new('NURBS' if not sp else 'POLY'); p.points.add(len(tacke)-1)
    for q,t in zip(p.points,tacke): q.co=(*t[:3],1); q.radius=t[3] if len(t)>3 else 1
    if not sp: p.order_u=4; p.use_endpoint_u=True
    o=bpy.data.objects.new(ime,c); s.S.collection.objects.link(o); c.materials.append(m); return o
def lak(ime,b,h=.35,coat=.0,spec=.5,metal=0):
    m=mat(ime,b,h,metal=metal,spec=spec); m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=coat; return m
def sum_(m,vel=12,jac=.25,dub=.02):
    """Neravna površina: šum na boji i reljefu."""
    t=m.node_tree; b=t.nodes['Principled BSDF']; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=vel; n.inputs['Detail'].default_value=6; bu=t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=jac; bu.inputs['Distance'].default_value=dub
    t.links.new(n.outputs['Fac'],bu.inputs['Height']); t.links.new(bu.outputs[0],b.inputs['Normal']); r=t.nodes.new('ShaderNodeMix'); r.data_type='RGBA'; c=b.inputs['Base Color'].default_value; r.inputs['A'].default_value=(c[0]*.55,c[1]*.5,c[2]*.45,1); r.inputs['B'].default_value=(min(1,c[0]*1.25),min(1,c[1]*1.2),min(1,c[2]*1.15),1); t.links.new(n.outputs['Fac'],r.inputs['Factor']); t.links.new(r.outputs['Result'],b.inputs['Base Color']); return m
def restoran():
    random.seed(4); svijet(lin('#f3e6d2'),.38); povrsina('k',(-3.2,-2.4,5.5),(0,0,0),1.7,'#fff1dc',370); povrsina('f',(3.5,2.5,3),(0,0,0),2.5,'#ffd9a8',90)
    t=lak('tanj','#f8f4ec',.22,.6); tok('tanjir',[(0,.04),(1.05,.04),(1.18,.1),(1.5,.2),(1.57,.25),(1.56,.28),(1.48,.26),(1.16,.15),(1.03,.09),(0,.085)],(0,0,0),t)
    tok('rub',[(1.42,.238),(1.442,.25),(1.462,.258)],(0,0,.006),lak('plava','#2a5c4b',.3,.4))
    so=sum_(mat('somun','#d9a45f',.75),7,.35,.03); tok('somun',[(0,.36),(.35,.35),(.62,.29),(.78,.18),(.8,.1),(.74,.06),(0,.05)],(-.52,.42,.08),so,72)
    me=sum_(mat('meso','#7a3c20',.5,spec=.6),16,.6,.03)
    P=[(-.15,-.62,20),(.12,-.36,24),(.4,-.1,18),(-.42,-.3,26),(-.12,-.05,20),(.2,.2,22),(.66,-.42,30),(.5,.42,14)]
    for i,(x,y,u) in enumerate(P):
        a=math.radians(u+random.uniform(-5,5)); L=.34; z=.21 if i<7 else .2; dx,dy=math.cos(a)*L,math.sin(a)*L; cijev('cev',(x-dx,y-dy,z),(x+dx,y+dy,z),.115,me,None,28)
        for q in(-1,1): kugla('kr',(x+q*dx,y+q*dy,z),.115,me,(1,1,1),24)
    for (x,y,u) in((.02,-.32,80),(.3,.0,74)):
        a=math.radians(u); dx,dy=math.cos(a)*.33,math.sin(a)*.33; cijev('cev',(x-dx,y-dy,.42),(x+dx,y+dy,.42),.112,me,None,28)
        for q in(-1,1): kugla('kr',(x+q*dx,y+q*dy,.42),.112,me,(1,1,1),24)
    lu=mat('luk','#fbf6f3',.45); 
    for i in range(80):
        a=random.uniform(0,6.28); r=.3*math.sqrt(random.random()); x,y=.98+r*math.cos(a),-.05+r*math.sin(a); o=kutija('lu',(-.034,.034),(-.03,.03),(-.022,.022),lu,.008); o.location=(x,y,.14+random.uniform(0,.13)*(1-r/.33)); o.rotation_euler=(random.uniform(-.6,.6),random.uniform(-.6,.6),random.uniform(0,3))
    aj=lak('ajvar','#c4321c',.28,.5); kugla('aj',(.72,.72,.13),.27,sum_(aj,9,.3,.03),(1.1,.95,.42),40); ka=lak('kajmak','#fff8e6',.4,.2); kugla('ka',(-.98,-.55,.14),.25,sum_(ka,6,.3,.04),(1.1,1,.5),40)
    ze=mat('persun','#3f8a3a',.7)
    for i in range(16):
        a=random.uniform(0,6.28); r=random.uniform(.1,.95); o=kugla('ze',(r*math.cos(a)*.8,r*math.sin(a)*.7,.33),.04,ze,(1,.5,.18),10); o.rotation_euler=(random.uniform(-.5,.5),0,random.uniform(0,3))
    kamera((-.9,-4.4,7.2),(0,0,.1),zariste=36*8.5/3.6)
def salon():
    svijet(lin('#ffe9ee'),.7); povrsina('k',(-3,-5,4),(0,0,0),1.4,'#ffffff',520,4); povrsina('d',(3.2,-3,-1),(0,0,0),.8,'#ffd6de',160,4); random.seed(2)
    B=['#5a1730','#7d2342','#a43a58','#c65c77','#e08fa0','#8c2948']
    for i in range(40):
        u=i/39; x0=-1.0+u*2.0+random.uniform(-.03,.03); y0=random.uniform(-.25,.25); m=lak('ko%d'%i,B[(i*5)%6],.3,.35,.6); T=[]
        for k in range(15):
            t=k/14; z=3.1-t*6.2; w=.52*math.sin(t*5.6+.5+u*.7)*(1-.15*u); T.append((x0*(1-.25*math.sin(t*3.1))+w,y0+.3*math.cos(t*5.6+u*1.6),z,1.15-.5*t*t))
        kriva('pramen',T,random.uniform(.035,.085),m)
    kamera((0,-9,0),zariste=36*9/3.4)
def servis():
    svijet(lin('#ffe7b0'),.5); povrsina('k',(-3.4,-5,4.2),(0,0,0),2.4,'#fff6e6',760); povrsina('d',(3.8,-4,-2),(0,0,0),1.6,'#ffd98a',170); R=math.pi/2
    def okreni(o): o.rotation_euler=(R,0,0); return o
    gu=mat('guma','#17191c',.62,spec=.5); okreni(tok('guma',[(1.12,.32),(1.2,.36),(1.45,.4),(1.66,.36),(1.74,.28),(1.76,0),(1.74,-.28),(1.66,-.36),(1.2,-.36),(1.12,-.32)],(0,0,0),gu,128))
    for i in range(44):
        a=2*math.pi*i/44; o=kutija('sara',(-.05,.05),(-.31,.31),(1.735,1.79),gu,.01); o.rotation_euler=(0,a,0)
    fe=lak('felna','#c9ced4',.24,.4,.6,.85); okreni(tok('fel',[(1.14,.33),(1.1,.34),(1.03,.3),(1.0,.1),(.98,-.2),(1.13,-.3)],(0,0,0),fe,128))
    ds=lak('disk','#8b9097',.35,0,.5,.8); okreni(tok('disk',[(0,-.02),(.78,-.02),(.78,-.08),(0,-.08)],(0,0,0),ds,96)); kl=lak('klj','#d8321f',.35,.4); profil('kl',[(.42,.35),(.78,.2),(.86,.52),(.52,.72)],(-.16,.1),kl,.04)
    okreni(tok('iza',[(0,-.14),(1.12,-.14)],(0,0,0),mat('iza','#101215',.8),64))
    for i in range(5):
        a=2*math.pi*i/5; pr=set(bpy.data.objects)
        for sg in(-1,1): profil('krak',[(sg*.05,.2),(sg*.19,.24),(sg*.27,1.04),(sg*.12,1.05)],(-.3,-.17),fe,.03)
        for o in bpy.data.objects:
            if o not in pr: o.rotation_euler=(0,a,0)
        x,z=math.sin(a+.63)*.2,math.cos(a+.63)*.2; cijev('sr',(x,-.36,z),(x,-.28,z),.038,mat('s','#4a4f55',.4,metal=.8),None,6)
    okreni(tok('glav',[(0,.36),(.1,.36),(.12,.33),(.3,.31),(.32,.15)],(0,0,0),fe,64)); okreni(tok('kap',[(0,.4),(.09,.39),(.1,.35)],(0,0,0),mat('ka','#22252a',.4),48))
    kamera((-2.0,-9.5,.6),(0,0,0),zariste=36*9.7/3.75)
def prodavnica():
    svijet(lin('#fff0c4'),.6); povrsina('k',(-3.4,-4.6,5),(0,0,1),2,'#fff6e2',620); povrsina('d',(3.6,-1.5,2),(0,0,1),2,'#b9c8ff',110); p=kutija('pod',(-20,20),(-20,20),(-.1,0),mat('pod','#2b48c9',.8),0); p.is_shadow_catcher=True
    va=sum_(lak('vaza','#f0704c',.42,.35),5,.08,.02); pr=[(0,.02),(.5,.02),(.62,.08),(.86,.5),(.95,.95),(.86,1.4),(.6,1.78),(.36,2.02),(.3,2.2),(.32,2.36),(.42,2.48),(.4,2.5),(.27,2.4),(.23,2.2),(.3,2.0)]
    fin=[]; 
    for a,b in zip(pr,pr[1:]): fin+=[(lerp(a[0],b[0],k/4),lerp(a[1],b[1],k/4)) for k in range(4)]
    o=tok('vaza',fin+[pr[-1]],(-.55,.1,0),va,96); q=o.modifiers.new('g','SMOOTH'); q.factor=.5; q.iterations=6
    for z,r in((.78,.942),(.9,.962)): tok('sara',[(r-.006,z-.02),(r+.008,z),(r-.004,z+.02)],(-.55,.1,0),lak('bj','#fff3dc',.4,.3),96)
    sl=lak('solja','#fff4dc',.35,.5); tok('solja',[(0,.02),(.36,.02),(.44,.08),(.47,.7),(.49,.86),(.47,.88),(.44,.84),(.42,.7),(.4,.12),(0,.1)],(.95,-.5,0),sl,80); tok('kafa',[(0,.72),(.43,.72)],(.95,-.5,0),lak('kafa','#4a2614',.15,.6),64)
    kriva('rucka',[(.95+.44,-.5,.7),(.95+.72,-.52,.74),(.95+.8,-.52,.45),(.95+.66,-.52,.2),(.95+.42,-.5,.22)],.06,sl)
    ze=lak('list','#2f8a55',.45,.3); 
    for (dx,dy,h,sx,rz) in((-.35,.0,1.15,.34,.5),(.12,.05,1.45,.3,-.25),(.5,-.05,.95,.32,-.8),(-.05,-.1,.85,.26,.9)):
        B=(-.55,.1,2.3); V=(B[0]+dx,B[1]+dy,B[2]+h); kriva('st',[B,(B[0]+dx*.2,B[1],B[2]+h*.5),V],.018,ze)
        for k in range(5):
            t=.35+k*.16; px,py,pz=B[0]+dx*t*t,B[1]+dy*t,B[2]+h*t
            for sg in(-1,1): o=kugla('li',(px+sg*.13,py-.02,pz+.05),.17,ze,(1,.12,.42),20); o.rotation_euler=(0,-sg*.6,sg*.3)
    kamera((-1.1,-9.5,2.5),(.12,0,1.62),zariste=36*9.7/4.25)
V={'restoran':(700,620),'salon':(560,860),'servis':(640,640),'prodavnica':(640,640)}
if __name__=='__main__':
    brzo='--brzo' in sys.argv; ims=[a for a in sys.argv[1:] if not a.startswith('--')] or list(V)
    for n in ims:
        w,h=V[n]; k=.5 if brzo else 1; s.cisto(20 if brzo else 72,int(w*k),int(h*k)); s.S.cycles.max_bounces=6; globals()[n](); s.snimi(f'/home/claude/tri/out/mini-{n}.png',True); print('mini',n,flush=True)
