"""Maketa kuće koja raste: cijene (dan) i film "kako radim" (noć). Isti dijelovi, dvije scene."""
import sys,math,random,os,json,time; sys.path.insert(0,'/home/claude/tri')
import svijet as s
from svijet import *
SVJ='#ffd287'; JELA='#1d6153'
def lerp(a,b,t): return a+(b-a)*t
def gl(a,b,t): t=max(0,min(1,(t-a)/(b-a))); return t*t*(3-2*t)
def odskok(t):
    """Raste i lagano prebaci, kao kad se dio maketice spusti na mjesto."""
    t=max(0,min(1,t)); return 1-math.exp(-6.2*t)*math.cos(9.0*t)*(1-t)

class M:
    """Materijali makete."""
    def __init__(m,noc=False,grad=1.0):
        m.kr=mat('krec','#f3f1ea',.8); m.kr2=mat('krec2','#dfe6e3',.82); m.jz=mat('jez','#0f4a40',.55); m.jz2=mat('jez2','#0b362f',.6); m.ti=mat('tinta','#131c26',.55)
        if noc: m.jz=mat('jez','#2e8b76',.6)
        m.drvo=mat('drvo','#b7844f',.7); m.cr=mat('crv','#e0503a',.55); m.cigla=mat('cigla','#8a4231',.8); m.trava=mat('trava','#7fae8d',.9); m.staza=mat('staza','#e4ddcf',.85)
        m.svj=svijetli('svj',SVJ,(1.25 if noc else 1.0)*grad); m.staklo=mat('staklo','#2a3a44',.2); m.plavo=mat('plavo','#2f6df6',.5); m.zuto=mat('zuto','#f6bf3b',.5)

def glavna(m,h=1,upaljeno=True,dub=1.9,samo_fasada=False,rupa=True):
    """Glavna kuća: zid Λ, krov, vrata Λ, okrugli prozor. h = visina 0..1 (izrasta iz zemlje)."""
    if h<=.002: return
    Z=lambda z:z*h; W=1.0; z0=1.62; vrh=2.72
    ps=[(-W,0),(W,0),(W,Z(z0)),(0,Z(vrh)),(-W,Z(z0))]
    prednja=(0,.09) if samo_fasada else (0,dub)
    f=profil('zid',ps,prednja,m.kr,.012)
    k=(vrh-z0)/W; p=.2; d=.15
    for z in(-1,1): profil('krov',[(z*(W+p),Z(z0-k*p)),(z*(W+p),Z(z0-k*p)+d*1.4*h),(0,Z(vrh)+d*1.4*h),(0,Z(vrh))],(-.16,.1 if samo_fasada else dub+.12),m.jz,.012)
    # vrata Λ
    a=svj=m.svj if upaljeno else m.staklo
    profil('okv',[(-.46,0),(.46,0),(0,Z(1.2))],(-.05,.02),m.ti,.008)
    profil('vrata',[(-.3,0),(.3,0),(0,Z(.79))],(-.062,-.052),a,0)
    # okrugli prozor
    if h>.6:
        o=cijev('oo',(0,.02,Z(1.86)),(0,-.045,Z(1.86)),.23,m.jz,.23,40); cijev('op',(0,-.04,Z(1.86)),(0,-.052,Z(1.86)),.165,a,.165,40)
        kutija('o1',(-.012,.012),(-.07,-.05),(Z(1.86)-.17,Z(1.86)+.17),m.jz,0); kutija('o2',(-.17,.17),(-.07,-.05),(Z(1.86)-.012,Z(1.86)+.012),m.jz,0)
    if not samo_fasada: kutija('dimnjak',(.42,.68),(.95,1.21),(Z(1.9),Z(2.86)),m.cigla,.012); kutija('dimk',(.38,.72),(.91,1.25),(Z(2.86),Z(2.86)+.07),m.jz,.008)

def krilo(m,t=1,upaljeno=True,dub=1.6):
    """Desno krilo: Business."""
    if t<=.002: return
    a=m.svj if upaljeno else m.staklo; x0,x1=1.0,1.0+2.0*t; H=1.42
    kutija('krilo',(x0-.05,x1),(.12,.12+dub),(0,H),m.kr2,.012); kutija('kkrov',(x0-.05,x1+.1*t),(-.02,.12+dub+.12),(H,H+.16),m.jz,.02)
    for i in range(3):
        c=x0+(.42+i*.58)*t; w=.19*t
        if w>.02:
            kutija('po',(c-w-.03*t,c+w+.03*t),(.09,.13),(.42,1.1),m.jz,.006); kutija('ps',(c-w,c+w),(.075,.088),(.45,1.07),a,0); kutija('pk',(c-.011,c+.011),(.06,.08),(.45,1.07),m.jz,0); kutija('pk2',(c-w,c+w),(.06,.08),(.8,.825),m.jz,0)

def prodavnica(m,t=1,upaljeno=True,dub=1.6):
    """Lijevo krilo: Webshop, sa izlogom i tendom."""
    if t<=.002: return
    x1,x0=-1.0,-1.0-2.05*t; H=1.52; a=m.svj if upaljeno else m.staklo; L=x1-x0
    kutija('sh',(x0,x1+.05),(.12,.12+dub),(0,H),m.kr2,.012); kutija('shk',(x0-.1*t,x1+.05),(-.02,.12+dub+.12),(H,H+.17),m.jz,.02)
    if t<.55: return
    q=(t-.55)/.45
    kutija('izo',(x0+.12,x0+.12+1.25*t),(.09,.13),(.24,1.02),m.jz,.006); kutija('iz',(x0+.16,x0+.08+1.25*t),(.078,.088),(.28,.98),a,0); kutija('izp',(x0+.12,x0+.12+1.25*t),(-.06,.1),(.2,.25),m.drvo,.008)
    kutija('vo',(x1-.52,x1-.12),(.085,.13),(0,1.02),m.ti,.008); kutija('vs',(x1-.46,x1-.18),(.074,.084),(.12,.94),a,0)
    if q>.05:
        kutija('r1',(x0+.3,x0+.46),(-.03,.07),(.25,.25+.4*q),m.plavo,.012); kugla('r2',(x0+.72,.0,.25+.13*q),.13*q,m.cr); cijev('r3',(x0+1.06,.0,.25),(x0+1.06,.0,.25+.42*q),.14*q,m.jz,.0)
        n=9; w=(L-.02)/n
        for i in range(n):
            x=x0+i*w; mm=m.cr if i%2==0 else m.kr; zz=1.16; iz=.42*q
            profil('te',[(.11,1.42),(.11-iz,zz+.05),(.11-iz,zz+.02),(.11,1.38)],(x,x+w),mm,0,os='x')
            r=w/2; pts=[(x,zz+.06),(x+w,zz+.06)]+[(x+r+r*math.cos(math.pi*k/8),zz+.02-r*.6*math.sin(math.pi*k/8)) for k in range(9)]
            profil('tr',pts,(.11-iz-.01,.11-iz+.01),mm,0)

def covjek(m,x,y,s_=1.0,maha=True,okrenut=0,boja=None,hod=None,ruka=None):
    """Figura od makete: glava, trup, noge. Noge i ruke su zaobljene."""
    b=boja or m.ti; O=[]
    def P(a): return (x+a[0]*s_*math.cos(okrenut)-a[1]*s_*math.sin(okrenut),y+a[0]*s_*math.sin(okrenut)+a[1]*s_*math.cos(okrenut),a[2]*s_)
    def ud(a,c,r,r2): cijev('ud',P(a),P(c),r*s_,b,r2*s_,16); kugla('zg',P(a),r*s_,b,seg=16); kugla('zg',P(c),r2*s_,b,seg=16)
    f=0 if hod is None else math.sin(hod*2*math.pi); g=0 if hod is None else math.cos(hod*2*math.pi)
    for sg in(-1,1):
        q=f*sg; ko=(sg*.055,-.13*q,.23+.02*max(0,-q*g)); st=(sg*.06,-.24*q+(.08 if hod is not None and g*sg<0 else 0),.035+(.07*max(0,-g*sg) if hod is not None else 0))
        ud((sg*.05,0,.45),ko,.052,.042); ud(ko,st,.042,.034); kugla('stopa',P((st[0],st[1]-.03,.03+st[2]-.035)),.045*s_,b,(1,1.7,.6),16)
    cijev('trup',P((0,0,.43)),P((0,0,.76)),.095*s_,b,.125*s_,24); kugla('ram',P((0,0,.765)),.125*s_,b,(1,.78,.5),24); kugla('kuk',P((0,0,.44)),.096*s_,b,(1,.85,.6),24)
    kugla('glava',P((0,0,.975)),.092*s_,b,(1,1,1.14),24); cijev('vrat',P((0,0,.78)),P((0,0,.92)),.042*s_,b,None,14)
    for sg in(-1,1):
        if maha and sg==1: l=(sg*.23,-.02,.84); sk=(sg*.27,-.03,1.06)
        elif ruka and sg==1: l,sk=ruka
        else: q=-f*sg; l=(sg*.165,.0-.07*q,.6); sk=(sg*.15,-.02-.2*q,.45+.03*abs(q))
        ud((sg*.125,0,.76),l,.04,.034); ud(l,sk,.034,.028)
def ljestve(m,x,y,h=2.0,nagib=.5):
    for sg in(-1,1): cijev('lj',(x+sg*.13,y,0),(x+sg*.11,y+nagib,h),.022,m.drvo,None,10)
    n=int(h/.2)
    for i in range(1,n): t=i/n; cijev('pr',(x-.13,y+nagib*t,h*t),(x+.13,y+nagib*t,h*t),.016,m.drvo,None,8)
def stablo(m,x,y,h=1.6,r=.42):
    cijev('st',(x,y,0),(x,y,.3),.05,m.drvo)
    for k in range(3): cijev('kr',(x,y,.22+k*h*.25),(x,y,.22+k*h*.25+h*.5),r*(1-k*.22),mat('je',JELA,.9),.0,28)
def grm(m,x,y,r): kugla('gr',(x,y,r*.7),r,mat('gm','#3d8b6b',.92),(1,1,.85),24)

import bmesh
from mathutils import Matrix
def tijelo(ime,dijelovi,m,vox=.011,gl=9):
    """Meko tijelo: kapsule ('k',a,b,ra,rb) i elipsoidi ('e',c,(rx,ry,rz)) stopljeni u jednu glatku površinu."""
    bm=bmesh.new()
    for d in dijelovi:
        if d[0]=='e':
            c,r=d[1],d[2]; bmesh.ops.create_uvsphere(bm,u_segments=28,v_segments=16,radius=1,matrix=Matrix.Translation(c)@(d[3] if len(d)>3 else Matrix())@Matrix.Diagonal((*r,1)))
        else:
            a,b,ra,rb=Vector(d[1]),Vector(d[2]),d[3],d[4]; q=(b-a); 
            if q.length>1e-6: bmesh.ops.create_cone(bm,cap_ends=True,segments=24,radius1=ra,radius2=rb,depth=q.length,matrix=Matrix.Translation((a+b)/2)@q.to_track_quat('Z','Y').to_matrix().to_4x4())
            for c,r in((a,ra),(b,rb)): bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=14,radius=r,matrix=Matrix.Translation(c))
    me=bpy.data.meshes.new(ime); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(ime,me); s.S.collection.objects.link(o); me.materials.append(m)
    q=o.modifiers.new('r','REMESH'); q.mode='VOXEL'; q.voxel_size=vox; q.use_smooth_shade=True
    if gl: w=o.modifiers.new('g','SMOOTH'); w.factor=.5; w.iterations=gl
    return o
def osoba(poz,vis=1.0,okret=0,hod=None,mt=None,poza=None,kaciga=None,nagib=0,kosa=None):
    """Figura visine vis. okret 0 = leđima kameri (gleda u +y). hod 0..1 = faza koraka. mt=(gore,dolje,koža,cipele)."""
    gore,dolje,ko_,ci=mt; c,sn=math.cos(okret),math.sin(okret); R3=Matrix.Rotation(okret,4,'Z')
    def T(p):
        x,y,z=p; y+=nagib*z; return (poz[0]+vis*(x*c-y*sn),poz[1]+vis*(x*sn+y*c),poz[2]+vis*z)
    k_=lambda a,b,ra,rb: ('k',T(a),T(b),ra*vis,rb*vis); e_=lambda p,r: ('e',T(p),tuple(q*vis for q in r),R3)
    def noga(sg,f):
        if f is None: return (sg*.046,0,.49),(sg*.056,.014,.265),(sg*.06,-.004,.05),(sg*.07,.07,.022)
        a=2*math.pi*f; zamah=.46*math.sin(a); sav=1.0*max(0,math.sin(a+2.2))**1.4+.06; L=.232
        kuk=(sg*.046,0,.49+.011*math.cos(2*a)); kl=(sg*.05,L*math.sin(zamah),kuk[2]-L*math.cos(zamah)); g=zamah-sav; gz=(sg*.05,kl[1]+(L-.01)*math.sin(g),kl[2]-(L-.01)*math.cos(g))
        ng=g+math.pi/2-.05 if sav>.3 else math.pi/2+min(.35,max(0,zamah*.7)); return kuk,kl,gz,(sg*.058,gz[1]+.08*math.sin(ng),max(.02,gz[2]-.08*math.cos(ng)-.024))
    def ruka(sg,f):
        if poza and sg in poza: return poza[sg]
        r=(sg*.1,0,.785)
        if f is None: return r,(sg*.142,-.014,.625),(sg*.15,.026,.475)
        a=2*math.pi*f; z=.4*math.sin(a); l=(sg*.144,.16*math.sin(z),r[2]-.16*math.cos(z)); q=z+.4; return r,l,(sg*.142,l[1]+.15*math.sin(q),l[2]-.15*math.cos(q))
    b=0 if hod is None else .011*math.cos(4*math.pi*hod); N=[]
    for sg,f in((-1,hod),(1,None if hod is None else (hod+.5)%1)):
        k,kl,g,p=noga(sg,f); N+=[k_(k,kl,.056,.04),k_(kl,g,.04,.031)]
        tijelo('cipela',[k_((g[0],g[1]-.014,max(.03,g[2]-.012)),(g[0],g[1]+.01,max(.028,g[2]-.014)),.031,.03),k_((g[0],g[1],max(.026,g[2]-.02)),p,.029,.021)],ci,.008*vis,5)
    tijelo('noge',N+[e_((0,0,.505+b),(.092,.07,.062))],dolje,.0105*vis)
    G=[e_((0,-.002,.705+b),(.104,.069,.12)),e_((0,0,.58+b),(.086,.066,.1)),k_((-.092,0,.79+b),(.092,0,.79+b),.041,.041),e_((0,.0,.525+b),(.09,.071,.04))]
    S_=[]
    for sg,f in((-1,None if hod is None else (hod+.5)%1),(1,hod)):
        r,l,sk=ruka(sg,f); u=lambda q:(q[0],q[1],q[2]+b); G+=[k_(u(r),u(l),.041,.033),k_(u(l),u(sk),.033,.026)]; d=Vector(sk)-Vector(l); d=d/ (d.length or 1); S_.append(k_(u(sk),tuple(Vector(u(sk))+d*.042),.021,.019))
    tijelo('jakna',G,gore,.0105*vis); tijelo('sake',S_,ko_,.008*vis,4)
    tijelo('glava',[k_((0,.004,.8+b),(0,.012,.9+b),.033,.031),e_((0,.016,.935+b),(.054,.063,.07)),e_((0,.03,.905+b),(.042,.045,.045))],ko_,.008*vis,6)
    if kaciga:
        tijelo('kac',[e_((0,.012,.966+b),(.069,.08,.056)),('k',T((0,.03,.957+b)),T((0,.05,.957+b)),.012*vis,.012*vis)],kaciga,.008*vis,3); cijev('obod',T((0,.022,.952+b)),T((0,.022,.958+b)),.088*vis,kaciga,None,40)
    elif kosa: tijelo('kosa',[e_((0,.004,.952+b),(.06,.064,.065)),e_((0,-.012,.925+b),(.054,.05,.06))],kosa,.008*vis,4)
