"""Film "kako radim": plan na zemlji -> fasada koja se podigne i podupre -> cijela kuća -> majstor na ljestvama.
kako.py proba u1 u2 ... | sve N    u ide 0..4 (četiri koraka)"""
import sys; sys.path.insert(0,'/home/claude/tri')
from maketa import *
import maketa; maketa.JELA='#25705f'
CILJ='#0d4038'; AMB=lin('#a9cfd0'); AJ=.42
def svijet_ravan(kam):
    """Kamera vidi tačno boju poda, a scenu osvjetljava ravnomjeran ambijent."""
    n=s.S.world.node_tree; n.nodes.clear(); a=n.nodes.new('ShaderNodeBackground'); b=n.nodes.new('ShaderNodeBackground'); l=n.nodes.new('ShaderNodeLightPath'); m=n.nodes.new('ShaderNodeMixShader'); o=n.nodes.new('ShaderNodeOutputWorld')
    a.inputs[0].default_value=(*AMB,1); a.inputs[1].default_value=AJ; b.inputs[0].default_value=(*kam,1); b.inputs[1].default_value=1
    n.links.new(l.outputs['Is Camera Ray'],m.inputs[0]); n.links.new(a.outputs[0],m.inputs[1]); n.links.new(b.outputs[0],m.inputs[2]); n.links.new(m.outputs[0],o.inputs[0])
KAL='/home/claude/tri/kako-pod.json'
def grupa(ime):
    e=bpy.data.objects.new(ime,None); s.S.collection.objects.link(e); return e
def u_grupu(prije,g):
    for o in bpy.data.objects:
        if o not in prije and o is not g and o.parent is None: o.parent=g
def put(tacke,u):
    """Kretanje figure: [(u,x,y,okret)], vraća (x,y,okret,hod|None)"""
    if u<=tacke[0][0]: _,x,y,o=tacke[0]; return x,y,o,None
    for a,b in zip(tacke,tacke[1:]):
        if u<=b[0]:
            t=(u-a[0])/(b[0]-a[0]); d=math.hypot(b[1]-a[1],b[2]-a[2])
            if d<.02: return b[1],b[2],lerp(a[3],b[3],gl(0,1,t)),None
            k=t*t*(3-2*t)*.5+t*.5; sm=math.atan2(-(b[1]-a[1]),b[2]-a[2]); ok=lerp(a[3],sm,gl(0,.18,t)) if t<.5 else lerp(sm,b[3],gl(.86,1,t)); return lerp(a[1],b[1],k),lerp(a[2],b[2],k),ok,(d*k/.92)%1
    _,x,y,o=tacke[-1]; return x,y,o,None
def kljuc(l,u):
    """Glatko između ključeva [(u,vrijednost...)]"""
    if u<=l[0][0]: return l[0][1:]
    for i,(a,b) in enumerate(zip(l,l[1:])):
        if u<=b[0]:
            t=(u-a[0])/(b[0]-a[0]); h=b[0]-a[0]; pa=l[i-1] if i else a; nb=l[i+2] if i+2<len(l) else b; r=[]
            for j in range(1,len(a)):
                ma=(b[j]-pa[j])/(b[0]-pa[0])*h if i else 0; mb=(nb[j]-a[j])/(nb[0]-a[0])*h if i+2<len(l) else 0
                r.append((2*t**3-3*t*t+1)*a[j]+(t**3-2*t*t+t)*ma+(-2*t**3+3*t*t)*b[j]+(t**3-t*t)*mb)
            return tuple(r)
    return l[-1][1:]
def scena(u,w,h,uz,prazno=False):
    s.cisto(uz,w,h); cil=lin(CILJ); al=json.load(open(KAL)) if os.path.exists(KAL) else cil; svijet_ravan(cil)
    sunce('mj',(.62,1,-1.05),'#dbe8ee',1.62,4); kutija('pod',(-90,90),(-90,90),(-.2,0),mat('pod',tuple(al),1,spec=0),0)
    az,vis,mx,my,mz,sir=kljuc([(0,-14,17,.02,-.7,.62,3.5),(.5,-17,17.5,.03,-.55,.7,3.7),(1.08,-33,17,.0,.3,1.1,5.0),(1.6,-62,15,.05,.35,1.16,5.0),(2.0,-50,17,.15,.65,1.18,5.4),(2.6,-24,18,.75,.75,1.18,6.4),(3.15,-8,17,.98,.65,1.2,6.2),(4,9,15.5,.9,.5,1.2,5.7)],u)
    D=17; a=math.radians(az); e=math.radians(vis); poz=(mx+D*math.cos(e)*math.sin(a),my-D*math.cos(e)*math.cos(a),mz+D*math.sin(e)); kamera(poz,(mx,my,mz),zariste=36*D/sir)
    if prazno: return
    up=gl(2.78,2.98,u); m=M(True,1); 
    m.svj=svijetli('svj',tuple(lerp(a_,b_,up) for a_,b_ in zip(lin('#21433f'),lin(SVJ))),lerp(1,1.22,up)); bj=mat('kreda','#e6f4ee',.9); uze=mat('uze','#cfe5dc',.9)
    # plan na zemlji, sa kočićima
    pl=1-gl(1.95,2.35,u)
    if pl>.01:
        dz=.012
        def isp(x0,y0,x1,y1):
            L=math.hypot(x1-x0,y1-y0); n=max(1,round(L/.24)); 
            for i in range(n):
                p,q=(i+.2)/n,(i+.8)/n; X=sorted((lerp(x0,x1,p),lerp(x0,x1,q))); Y=sorted((lerp(y0,y1,p),lerp(y0,y1,q))); kutija('c',(X[0]-.018,X[1]+.018),(Y[0]-.018,Y[1]+.018),(0,dz*pl),bj,0)
        for a_ in((-1,0,1,0),(-1,0,-1,1.9),(1,0,1,1.9),(-1,1.9,1,1.9),(1,.12,3,.12),(3,.12,3,1.72),(1,1.72,3,1.72)): isp(*a_)
        isp(-.3,-.02,.3,-.02)
        for x,y in((-1,0),(1,0),(-1,1.9),(1,1.9),(3,.12),(3,1.72)): cijev('koc',(x,y,0),(x,y,.24*pl),.022,m.drvo,None,10)
    # fasada se podigne sa zemlje, kao zid na gradilištu
    f=gl(.72,1.16,u)
    if u>.7 and u<2.02:
        pr=set(bpy.data.objects); glavna(m,1,True,samo_fasada=True); g=grupa('fas'); u_grupu(pr,g); k=1.9*(1-f)**1.0; ugao=-(math.pi/2)*(1-(1-(1-f)**2.2)); g.rotation_euler=(ugao,0,0); g.location=(0,0,.02+.1*(1-f))
    po=odskok(gl(1.1,1.42,u))*(1-gl(1.86,2.0,u))
    if po>.02:
        for x in(-.72,.72):
            vrh=(x,.12,lerp(.1,1.42,po)); dno=(x,lerp(.3,1.35,po),.02); cijev('pod_',vrh,dno,.045,m.drvo,None,12); kutija('st',(x-.09,x+.09),(dno[1]-.07,dno[1]+.07),(0,.06),m.drvo,.01); cijev('pr_',(x,.12,.3*po+.02),(x,lerp(.3,1.05,po),.42*po+.02),.03,m.drvo,None,10)
        cijev('pop',(-.72,.62,.72*po),(.72,.62,.72*po),.032,m.drvo,None,10)
    # ostatak kuće
    if u>=2.02:
        d=lerp(.12,1.9,odskok(gl(2.0,2.62,u)) if u<2.62 else 1); glavna(m,1,True,dub=max(.12,d)); 
        dm=gl(2.42,2.7,u)
        for o in list(bpy.data.objects):
            if o.name.startswith('dim'):
                if dm<=0: bpy.data.objects.remove(o)
                else: o.location.z+=(1-odskok(dm))*2.2 if dm<1 else 0
        krilo(m,odskok(gl(2.36,2.86,u)) if u<2.86 else 1); kutija('prag',(-.62,.62),(-.3,0),(0,.07*gl(2.3,2.5,u)+.001),m.kr2,.01)
        for i,(x,y,H,r) in enumerate(((-2.0,2.5,2.5,.56),(-2.75,1.4,1.7,.42),(2.6,3.1,2.6,.56),(3.75,1.6,1.8,.42))):
            q=odskok(gl(2.42+i*.09,2.8+i*.09,u)); 
            if q>.03: stablo(m,x,y,H*q,r*min(1.05,q))
        if up>.02:
            for x,y,z,vx,vz,E in((0,-.12,.35,.4,.6,34),(2.0,-.0,.78,1.3,.5,46)): 
                l=povrsina('sv',(x,y,z),(x,y-1.0,-.1),vx,SVJ,E*up,vz)
    ko=mat('kom','#2f6df6',.7); ro=mat('rad','#1a2636',.7); koza=mat('koza','#d9a07a',.6); kac=mat('kac','#ffc62e',.35); jak=mat('jak','#e8ddc9',.75); pan=mat('pan','#5b4a3f',.75); ks=mat('ks','#2a1d17',.8); ci=mat('ci','#0c1218',.5)
    V=.98
    # klijent
    x,y,o,hd=put([(0,.5,-1.35,1.75),(.66,.5,-1.35,1.75),(1.0,.95,-1.55,.35),(2.1,.95,-1.55,.35),(2.45,1.9,-1.45,.6),(2.85,1.9,-1.45,.6),(3.1,.98,-1.0,math.pi+.1),(4,.98,-1.0,math.pi+.1)],u)
    # okret: 0 leđima kameri; klijent u koraku 0 gleda majstora lijevo
    mah=None
    if u>3.02: w_=math.sin((u-3)*9)*.03; mah={1:((.1,0,.785),(.19,.03,.84),(.225+w_,.05,1.0))}
    osoba((x,y,.0 if u<2.9 else 0),V,o,hd,(jak,pan,koza,ci),mah,None,0,ks)
    # majstor
    if u<3.02:
        x,y,o,hd=put([(0,-.5,-1.35,-1.45),(.6,-.5,-1.35,-1.45),(.84,-1.42,-.7,-.3),(1.2,-1.42,1.0,-1.9),(1.98,-1.42,1.0,-1.9),(2.3,-1.75,-.35,math.pi),(2.92,-.62,-1.0,0),(3.1,-.62,-1.0,0)],u)
        pz=None
        if u<.55: q=gl(.0,.12,u); pz={-1:((-.1,0,.785),(-.15,.07,.64),(-.09,.19,.66))}
        osoba((x,y,0),V,o,hd,(ko,ro,koza,ci),pz,kac)
    else:
        q=gl(3.02,3.3,u); osoba((-.52,lerp(-.86,-.64,q),.8*q),V,.0,(q*3)%1 if q<1 else None,(ko,ro,koza,ci),{1:((.1,0,.785),(.2,.08,.9),(.25+.05*math.sin(u*14),.16,1.06)),-1:((-.1,0,.785),(-.16,.09,.68),(-.1,.2,.74))} if q>=1 else None,kac,.12*q)
        if q>=1: dx=.05*math.sin(u*14); kutija('krpa',(-.3+dx,-.12+dx),(-.29,-.22),(1.84,1.97),mat('sund','#f6bf3b',.9),.02)
    if u>2.86: ljestve(m,-.52,-.7,2.05*odskok(gl(2.86,3.04,u)),.58)
if __name__=='__main__':
    if sys.argv[1]=='kal':
        if os.path.exists(KAL): os.remove(KAL)
        scena(0,32,32,64,True); s.snimi('/tmp/kal.png'); im=bpy.data.images.load('/tmp/kal.png'); p=list(im.pixels); 
        def l_(c): return c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4
        L=[l_(sum(p[i::4])/(len(p)//4)) for i in range(3)]; c=lin(CILJ); json.dump([c[i]*c[i]/L[i] for i in range(3)],open(KAL,'w')); print('KAL',L,c)
        scena(0,32,32,64,True); s.snimi('/tmp/kal.png'); im=bpy.data.images.load('/tmp/kal.png',check_existing=False); p=list(im.pixels); print('POSLIJE',[round(255*sum(p[i::4])/(len(p)//4),1) for i in range(3)],[int(CILJ[i:i+2],16) for i in(1,3,5)])
    elif sys.argv[1]=='proba':
        for i,u in enumerate(sys.argv[2:]): scena(float(u),360,360,18); s.snimi(f'/tmp/v/kf{i:02d}.png')
    else:
        N=int(sys.argv[2]); os.makedirs('/home/claude/tri/out/k',exist_ok=True); W=1080
        red=sorted(range(N),key=lambda i:(i%4!=0,i%2!=0,i))
        for i in red:
            f=f'/home/claude/tri/out/k/{i:02d}.png'
            if os.path.exists(f): continue
            t=time.time(); scena(4*i/(N-1),W,W,26); s.snimi(f); print('kadar',i,round(time.time()-t,1),flush=True)
