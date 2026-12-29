"""Ulica: šest radova i pet djelatnosti. kuce.py ime... [--brzo]  Izlaz: out/<ime>-{on,off,maska}.png i out/kuce.json"""
import sys,time,json,math,random; sys.path.insert(0,'/home/claude/tri')
import svijet as s
from svijet import *
R='/home/claude/app/public/radovi/'; NT='/home/claude/tri/natpisi/'
SVJ='#ffd287'
def natpis(ime,put,cx,cz,h,y,boja,jac,maxw=2.5):
    im=bpy.data.images.load(put); w=h*im.size[0]/im.size[1]
    if w>maxw: h*=maxw/w; w=maxw
    m=bpy.data.materials.new(ime); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    i=t.nodes.new('ShaderNodeTexImage'); i.image=im; i.extension='CLIP'; e=t.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*lin(boja),1); e.inputs[1].default_value=jac
    tr=t.nodes.new('ShaderNodeBsdfTransparent'); mx=t.nodes.new('ShaderNodeMixShader'); o=t.nodes.new('ShaderNodeOutputMaterial')
    t.links.new(i.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(e.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],o.inputs[0])
    return ploca(ime,(cx-w/2,y,cz-h/2),w,h,m)
def tenda(a,b,z0,z1,izb,boje,n=9):
    """Prugasta tenda nad izlogom, od z1 uz zid do z0 na ivici."""
    ms=[mat('t%d'%i,c,.8) for i,c in enumerate(boje)]; w=(b-a)/n
    for i in range(n):
        x=a+i*w; m=ms[i%2]
        profil('tenda',[(0,z1),(-izb,z0+.06),(-izb,z0+.03),(0,z1-.04)],(x,x+w),m,0,os='x')
        N=10; r=w/2; pts=[(x,z0+.07),(x+w,z0+.07)]+[(x+r+r*math.cos(t),z0+.03-r*.62*math.sin(t)) for t in [math.pi*k/N for k in range(N+1)]]
        profil('res',pts,(-izb-.012,-izb+.012),m,0)
def lampa(x,z,m,on):
    cijev('l',(x,0,z+.22),(x,-.3,z+.3),.018,m); cijev('l2',(x,-.3,z+.31),(x,-.36,z+.2),.03,m,.1)
    kugla('sij',(x,-.365,z+.2),.045,svijetli('sij',SVJ,14 if on else .05))
    if on: 
        l=povrsina('lw',(x,-.34,z+.17),(x,.05,z-.35),.12,SVJ,5.5)
def luk(cx,cz,r,n=40,od=0,do=math.pi): return [(cx+r*math.cos(od+(do-od)*k/n),cz+r*math.sin(od+(do-od)*k/n)) for k in range(n+1)]
def krov_dvo(W,z0,vrh,m,prep=.2,deb=.17,y=(-.16,2.7)):
    k=(vrh-z0)/(W/2)
    for z in(-1,1): profil('krov',[(z*(W/2+prep),z0-k*prep),(z*(W/2+prep),z0-k*prep+deb*1.25),(0,vrh+deb*1.25),(0,vrh)],y,m,.014)
def drvo_hrast(x,y,z,r,m,mt,sj=3):
    random.seed(sj); cijev('deblo',(x,y,0),(x+.1,y,z),.16,mt,.1)
    for i in range(26):
        a=random.uniform(0,6.283); h=random.uniform(-.75,1); q=math.sqrt(max(0,1-h*h))*random.uniform(.55,1)
        kugla('kr',(x+math.cos(a)*q*r,y+math.sin(a)*q*r*.7,z+r*.55+h*r*.85),r*random.uniform(.34,.52),m,seg=20)

def zgrada(ime,on):
    """Vraća (prozor z0,z1), (natpis z0,z1) za HTML sloj."""
    W=3.0; wx=1.22; y0=0
    B={'suvo':'#e3e8ea','rokovnik':'#b0194e','jove':'#1c4a3b','useljivo':'#1a6340','hrast':'#3d4a2c','jelkici':'#2a7360','fizio':'#6b3f2e','kazamat':'#6d5a45','stanica':'#d3df45','restoran':'#2a7d62','salon':'#efc4c9','smjestaj':'#e2d3b6','servis':'#f2b300','prodavnica':'#3f60f2'}[ime]
    T={'suvo':'#1a4fae','rokovnik':'#74103a','jove':'#0f2a22','useljivo':'#0f3d27','hrast':'#232b18','jelkici':'#16463a','fizio':'#3d221a','kazamat':'#33281d','stanica':'#17352f','restoran':'#17483a','salon':'#7a2140','smjestaj':'#8a5f3c','servis':'#22252a','prodavnica':'#1f33a0'}[ime]
    fb,tb=mat('fas',B,.66),mat('tam',T,.7); tr=mat('trupac','#5a3a24',.8)
    proba=ime in('restoran','salon','smjestaj','servis','prodavnica'); zt=3.35 if proba else 2.95; zr=(.1,zt)
    dub=2.5; dep=(0,.34); tijelo=(.42,dub)
    def tijela(vani,rupa=True):
        okvir('fasada',vani,(-wx,wx,*zr),dep,fb,.018)
        cx=0; cz=1.8; profil('tijelo',[((x-cx)*.985+cx,z*.997) for x,z in vani],tijelo,tb,.01)
    sig=None
    if ime=='rokovnik':
        tijela([(-W/2,0),(W/2,0),(W/2,4.2),(0,5.35),(-W/2,4.2)]); krov_dvo(W,4.2,5.35,tb)
        tenda(-1.42,1.42,3.03,3.4,.46,['#f3eef4',B]); sig=(3.78,.4,'#ffd9e6'); c=kugla('oko',(0,.0,4.72),.2,svijetli('p',SVJ,1.12 if on else .03),(1,.12,1)); cijev('okv',(0,.02,4.72),(0,-.05,4.72),.27,tb,.27,40)
        kugla('oko2',(0,-.05,4.72),.2,svijetli('p2',SVJ,1.12 if on else .03),(1,.1,1))
    elif ime=='jove':
        vrh=5.62; tijela([(-W/2,0),(W/2,0),(W/2,3.12),(0,vrh),(-W/2,3.12)]); krov_dvo(W,3.12,vrh,mat('kr','#a92a2a' if False else '#c03a34',.6),.2,.15)
        for k in range(13):
            z=3.2+k*.2; h=(vrh-z)/(vrh-3.12)*1.5
            if h>.1: kutija('daska',(-h+.04,h-.04),(-.03,0),(z,z+.17),fb,.008)
        sig=(3.5,.36,'#ffffff'); profil('pr',[(-.4,4.1),(.4,4.1),(0,4.86)],(-.05,-.035),svijetli('p',SVJ,1.12 if on else .03),0)
        profil('prv',[(-.52,4.03),(.52,4.03),(0,5.02)],(-.045,-.03),tb,.006)
    elif ime=='useljivo':
        H=5.05; tijela([(-W/2,0),(W/2,0),(W/2,H),(-W/2,H)]); kutija('vijenac',(-W/2-.1,W/2+.1),(-.12,2.6),(H,H+.13),tb,.02); kutija('traka',(-W/2-.04,W/2+.04),(-.05,.02),(3.72,3.8),tb,.01)
        random.seed(5)
        for r in range(2):
            for k in range(4):
                x=-1.2+k*.64; z=3.94+r*.54; kutija('okv',(x-.03,x+.51),(-.035,.02),(z-.03,z+.42),tb,.008); up=on and (r*4+k) not in(2,5)
                kutija('st',(x,x+.48),(-.05,-.04),(z,z+.39),svijetli('p',SVJ,1.05) if up else mat('mr','#26323a',.3),0); kutija('kr',(x+.23,x+.25),(-.06,-.045),(z,z+.39),tb,0)
        sig=(3.36,.42,'#eaffef')
        for i,(x,rr) in enumerate(((-.9,.24),(-.55,.3),(-.15,.22),(.95,.26))): kugla('g',(x,.6,H+.13+rr*.7),rr,mat('gr','#3f8a5a',.9))
        cijev('ant',(.5,.9,H),(.5,.9,H+.75),.014,tb); cijev('ant2',(.3,.9,H+.62),(.7,.9,H+.62),.012,tb)
    elif ime=='hrast':
        zl='#e0a83c'; drvo_hrast(.94,1.9,4.2,.9,mat('kr','#4e6b33',.95),tr); drvo_hrast(-1.0,2.2,3.9,.72,mat('kr2','#3f5a2b',.95),tr,8)
        tijela([(-W/2,0),(W/2,0),(W/2,3.55),(0,4.55),(-W/2,3.55)]); krov_dvo(W,3.55,4.55,tb,.26,.16); sig=(3.5,.34,zl)
        for k in range(15):
            t=k/14; x=-1.62+t*3.24; z=3.42+(1-abs(2*t-1))*1.08-.1-.05*math.sin(math.pi*((t*7)%1)); kugla('s',(x,-.24,z),.042,svijetli('b',zl,16 if on else .04))
        if on: povrsina('gir',(0,-.5,4.2),(0,.1,3.2),2.6,zl,18,.1)
    elif ime=='suvo':
        # majstor za krovove: kosi krov od crijepa okrenut ulici, a na jednom uglu plava cerada
        random.seed(6); y0_,z0_,y1_,z1_=-.42,3.86,1.25,5.42; tijela([(-W/2,0),(W/2,0),(W/2,3.9),(-W/2,3.9)]); uL=math.hypot(y1_-y0_,z1_-z0_); dy,dz=(y1_-y0_)/uL,(z1_-z0_)/uL
        T_=lambda x,u,n:(x,y0_+dy*u-dz*n,z0_+dz*u+dy*n)
        cs=[mat('cr%d'%i,c,.6) for i,c in enumerate(('#b5472c','#a03a22','#c4573a','#ad4128'))]
        for z in(-1,1): obj('zabat',[(z*(W/2),.0,3.85),(z*(W/2),1.2,5.3),(z*(W/2),2.4,3.85)],[(0,1,2),(2,1,0)],fb)
        obj('pl',[T_(-1.72,0,0),T_(1.72,0,0),T_(1.72,uL,0),T_(-1.72,uL,0)],[(0,1,2,3)],cs[1])
        for r in range(8):
            for k in range(17):
                x=-1.66+k*.2075; u=r*uL/8; cijev('c',T_(x,u-.03,.055),T_(x,u+uL/8+.02,.02),.108,cs[random.randrange(4)],.098,18)
        cijev('slj',(-1.76,y1_,z1_+.04),(1.76,y1_,z1_+.04),.13,cs[0],.13,28)
        cijev('ol',(-1.8,y0_-.06,z0_-.05),(1.8,y0_-.06,z0_-.05),.085,mat('ol','#9aa7af',.35,metal=.7),.085,24)
        ce=mat('cer','#1f66e0',.42,spec=.5); N=12; v=[]; f=[]
        for i in range(N+1):
            for j in range(N+1):
                x=.42+i/N*1.36; u=.18+j/N*1.45+.1*math.sin(i*.9); v.append(T_(x,u,.235+.022*math.sin(i*1.7+j*.6)+.018*math.sin(j*1.9)))
        for i in range(N):
            for j in range(N): a=i*(N+1)+j; f.append((a,a+N+1,a+N+2,a+1))
        o=obj('cerada',v,f,ce,0,True); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.02
        for a,b in((.3,.75),(.3,1.35)): c_=T_(1.0,b,.24); cijev('uze',T_(-.35,b+.05,.17),T_(.5,b,.25),.014,mat('uz','#f2f2ee',.8))
        kutija('dim',(-1.05,-.6),(.75,1.2),(4.7,6.0),mat('dm','#a34a30',.85),.015); kutija('dimk',(-1.11,-.54),(.69,1.26),(6.0,6.09),mat('dk','#b8bfc2',.8),.01)
        kutija('tab',(-1.02,1.02),(-.09,.0),(3.08,3.66),tb,.015); sig=(3.37,.62,'#f2f8ff')
    elif ime=='jelkici':
        tijela([(-W/2,0),(W/2,0),(W/2,3.8),(-W/2,3.8)]); kr=mat('crijep','#b5563a',.75)
        for k in range(7):
            z=3.74+k*.155; u=1.74-k*.155*.74; profil('red',[(-u,z),(u,z),(u-.09,z+.17),(-u+.09,z+.17)],(-.2+k*.05,2.7-k*.05),kr,.02)
        kutija('dim',(.62,.95),(.7,1.05),(4.3,5.35),mat('dm','#d8cfc0',.85),.015); kutija('dimk',(.57,1.0),(.65,1.1),(5.35,5.43),kr,.01); sig=(3.36,.4,'#fff4dc')
        for x,rr in((-1.74,.27),(-1.5,.18),(1.72,.25)): kugla('zb',(x,-.25,rr*.8),rr,mat('zbun','#4f8f5c',.95))
        for x in(-1.68,1.7): 
            for i in range(9):
                random.seed(i+int(x*10)); kugla('cv',(x+random.uniform(-.24,.24),-.45+random.uniform(-.1,.05),.16+random.uniform(0,.3)),.035,mat('cvijet',random.choice(['#ffd6de','#ff8d7a','#ffffff']),.8),seg=10)
    elif ime=='fizio':
        tijela([(-W/2,0),(W/2,0)]+luk(0,3.5,W/2)); ak=mat('ak','#c98a5b',.6)
        for r_,d in((1.5,.1),(1.16,.05)): profil('lu',luk(0,3.5,r_)+luk(0,3.5,r_-d)[::-1],(-.07,.02),ak,.008)
        sig=(3.36,.36,'#ffe9d2'); profil('pol',luk(0,3.78,.72),(-.03,-.02),svijetli('p','#ffc98a',1.1 if on else .03),0)
        cijev('g',(0,-.05,4.05),(0,-.04,4.05),.0,ak); 
    elif ime=='kazamat':
        # kula: kameni blokovi, zupci na vrhu, dva prozorčića i dvije baklje
        H=4.62; tijela([(-W/2,0),(W/2,0),(W/2,H),(-W/2,H)]); random.seed(11)
        ks=[mat('kam%d'%i,c,.9) for i,c in enumerate(('#7a6650','#66543f','#5b4a38','#84705a'))]
        def red(x0,x1,z,h):
            x=x0
            while x<x1-.02:
                w=min(random.uniform(.26,.52),x1-x); w=x1-x if x1-x-w<.16 else w
                kutija('kam',(x+.012,x+w-.012),(-.03-random.uniform(0,.035),.02),(z+.012,z+h-.012),random.choice(ks),.022); x+=w
        for k in range(11):
            z=.1+k*.26
            for a in(-1,1): red(*sorted((a*(wx+.02),a*W/2)),z,.26)
        for k in range(6): red(-W/2,W/2,2.98+k*.26,.26)
        kutija('ven',(-W/2-.14,W/2+.14),(-.2,2.6),(4.54,4.76),ks[1],.03)
        for k in range(5):
            x=-1.64+k*.71; kutija('zub',(x,x+.44),(-.2,.3),(4.76,5.26),ks[k%4],.035)
        for x in(-.62,.62):
            profil('pro',[(x-.15,3.98),(x+.15,3.98)]+luk(x,4.18,.15),(-.1,-.085),svijetli('p',SVJ,1.12 if on else .03),0)
        kutija('tab',(-1.12,1.12),(-.12,-.02),(3.14,3.72),mat('tabla','#1d140d',.6),.02); sig=(3.43,.44,'#ffc45e')
        for x in(-1.36,1.36):
            cijev('bak',(x,-.12,3.5),(x,-.24,3.78),.035,mat('gv','#15110d',.5)); kugla('pl',(x,-.26,3.9),.085,svijetli('pl','#ffae45',15 if on else .04),(1,1,1.7))
            if on: povrsina('bl',(x,-.42,3.95),(x,.2,3.8),.25,'#ffa94d',12)
    elif ime=='stanica':
        # stanica: nadstrešnica preko cijele širine, sat na sredini
        H=4.5; tijela([(-W/2,0),(W/2,0),(W/2,H),(.72,H),(.72,5.36),(-.72,5.36),(-.72,H),(-W/2,H)]); tz=mat('tz',T,.55)
        for a,b in((-W/2-.1,-.72),(.72,W/2+.1)): kutija('ven',(a,b),(-.12,2.6),(H-.02,H+.12),tz,.02)
        kutija('ven2',(-.82,.82),(-.12,2.6),(5.34,5.47),tz,.02)
        kutija('nad',(-W/2-.22,W/2+.22),(-.62,.0),(3.04,3.17),tz,.02); kutija('nadt',(-W/2-.22,W/2+.22),(-.635,-.6),(3.0,3.2),mat('cr','#c4472f',.5),.01)
        for x in(-1.5,1.5): cijev('zat',(x,-.56,3.17),(x,-.02,3.62),.018,tz)
        kutija('tab',(-1.3,1.3),(-.09,.0),(3.36,3.98),tz,.015); sig=(3.67,.5,'#f0ffa0')
        cijev('okv',(0,.02,4.72),(0,-.09,4.72),.44,tz,.44,48); cijev('sat',(0,-.085,4.72),(0,-.1,4.72),.375,svijetli('sat','#fff6dc',1.15 if on else .05),.375,48)
        cr=mat('kaz','#10201c',.6)
        for k in range(12):
            a=math.pi*k/6; cijev('cr',(.29*math.sin(a),-.112,4.72+.29*math.cos(a)),(.335*math.sin(a),-.112,4.72+.335*math.cos(a)),.013,cr)
        for a,l,d in((-60,.19,.022),(60,.28,.016)): a=math.radians(a); cijev('ka',(0,-.118,4.72),(l*math.sin(a),-.118,4.72+l*math.cos(a)),d,cr)
        for x in(-1.36,.88):
            kutija('ok',(x,x+.48),(-.035,.02),(4.06,4.4),tz,.008); kutija('st',(x+.03,x+.45),(-.05,-.04),(4.09,4.37),svijetli('p',SVJ,1.05 if on else .03),0)
    # djelatnosti
    zs=(3.95,4.5)
    if proba:
        kutija('tabla',(-1.3,1.3),(-.07,.0),zs,mat('tabla',{'restoran':'#0e2a22','salon':'#4b1226','smjestaj':'#1b2a24','servis':'#17191c','prodavnica':'#101b5c'}[ime],.55),.012); 
        for x in(-.78,.78): lampa(x,zs[1],mat('lm','#15181c',.5),on)
    Zz=lambda cz,h,b,jac=5: natpis('znak',NT+'z-%s.png'%ime,0,cz,h,-.03,b,jac if on else .05)
    if ime=='restoran':
        tijela([(-W/2,0),(W/2,0),(W/2,4.74),(0,5.66),(-W/2,4.74)]); krov_dvo(W,4.74,5.66,tb); tenda(-1.42,1.42,3.44,3.82,.46,['#f7f3ea','#c93326']); Zz(5.1,.4,'#fff1cf'); kutija('dim',(.85,1.15),(.8,1.1),(4.8,5.8),tb,.015)
    elif ime=='salon':
        tijela([(-W/2,0),(W/2,0)]+luk(0,4.62,W/2)[1:-1] if False else [(-W/2,0),(W/2,0)]+[(x,4.6+(z-4.6)*.82) for x,z in luk(0,4.6,W/2)]); ak=mat('ak','#7a2140',.6)
        profil('lu',[(x,4.6+(z-4.6)*.82) for x,z in luk(0,4.6,1.52)]+[(x,4.6+(z-4.6)*.82) for x,z in luk(0,4.6,1.4)][::-1],(-.08,.05),ak,.008); Zz(5.14,.5,'#ffe3ee')
        tenda(-1.42,1.42,3.44,3.82,.4,['#f8dfe1','#cf5f7c'],11)
        for x in(-1.72,1.72): cijev('st',(x,-.2,0),(x,-.2,2.2),.03,ak); kugla('gl',(x,-.2,2.36),.17,svijetli('gl','#ffe6ea',5 if on else .06))
    elif ime=='smjestaj':
        vrh=5.66; tijela([(-W/2,0),(W/2,0),(W/2,4.62),(0,vrh),(-W/2,4.62)]); krov_dvo(W,4.62,vrh,tb,.24,.18); Zz(5.12,.4,'#6b3a18',.0 if False else 5) if False else natpis('znak',NT+'z-smjestaj.png',0,5.08,.34,-.03,'#ffcf7a',5 if on else .05)
        for x in(-1.36,1.36): cijev('gr',(x,-.06,0),(x,-.06,4.55),.07,tr)
        kutija('gred',(-1.5,1.5),(-.12,.02),(3.46,3.62),tr,.02); 
        for x,h in((-1.8,1.5),(1.8,1.15)): 
            for k in range(4): cijev('jela',(x,.3,.13+k*h*.24),(x,.3,.13+k*h*.24+h*.42),.34-k*.07,mat('je','#2e5a48',.9),.0)
            cijev('stablo',(x,.3,0),(x,.3,.3),.05,tr)
    elif ime=='servis':
        tijela([(-W/2,0),(W/2,0),(W/2,4.75)]+[(x,4.75+(z-4.75)*.42) for x,z in luk(0,4.75,W/2)][1:-1]+[(-W/2,4.75)]); 
        profil('kr',[(x,4.75+(z-4.75)*.42) for x,z in luk(0,4.75,1.66)]+[(x,4.75+(z-4.75)*.42) for x,z in luk(0,4.75,1.5)][::-1],(-.16,2.7),tb,.01); Zz(5.0,.4,'#1a1c1f' if False else '#fff6da')
        for k in range(12): 
            x=-1.44+k*.24; profil('hz',[(x,3.5),(x+.12,3.5),(x+.24,3.74),(x+.12,3.74)],(-.02,.004),tb,0)
        for x in(-1.7,1.7): cijev('stub',(x,-.3,0),(x,-.3,.62),.07,mat('st','#e2543f',.6)); cijev('stb',(x,-.3,.3),(x,-.3,.42),.072,mat('bb','#ffffff',.6))
    elif ime=='prodavnica':
        H=5.0; tijela([(-W/2,0),(W/2,0),(W/2,H),(-W/2,H)]); kutija('vij',(-W/2-.1,W/2+.1),(-.14,2.6),(H-.16,H+.02),mat('zu','#ffd23f',.6),.02); tenda(-1.42,1.42,3.44,3.82,.46,['#fff4d6','#ffc21a'])
        for x in(-.28,.28): cijev('no',(x*.6,.5,H),(x*.6,.5,H+.2),.025,tb)
        natpis('znak',NT+'z-prodavnica.png',0,H+.42,.56,.45,'#ffe07a',6 if on else .05)
    kutija('prag',(-wx-.14,wx+.14),(-.36,0),(0,.1),tb,.016)
    if sig: natpis('ime',NT+ime+'.png',0,sig[0],sig[1],{'kazamat':-.135,'stanica':-.105,'suvo':-.105}.get(ime,-.05),sig[2],6.5 if on else .05)
    im={'restoran':None}.get(ime,ime)
    ek=slika('ekran',R+ime+'-k.webp',4.2) if not proba else svijetli('ekran',{'restoran':'#dfeee2','salon':'#f6dfe0','smjestaj':'#ffe2b8','servis':'#ffdc7a','prodavnica':'#ffe89a'}[ime],3.6)
    o=ploca('ekran',(-wx,.12,zr[0]),2*wx,zr[1]-zr[0],ek if on else mat('gas','#20282f',.25))
    if on and not proba:
        uv=o.data.uv_layers[0].data; f=1-(zr[1]-zr[0])/(2*wx)*480/ek.node_tree.nodes['Image Texture'].image.size[1]
        for l,k in zip(uv,[(0,f),(1,f),(1,1),(0,1)]): l.uv=k
    return zr,wx,zs

def radi(ime,w=760,uz=56,mapa='/home/claude/tri/out/'):
    pod_h=1290/760; inf={}
    for st in('on','off','maska'):
        q=.5 if st=='off' else 1; s.cisto(uz if st!='maska' else 24,round(w*q),round(w*pod_h*q)); on=st!='off'
        zr,wx,zs=zgrada(ime,on)
        for o in list(bpy.data.objects):
            if o.type=='MESH' and not o.name.endswith('_r') and not o.name.startswith(('ekran','ime','znak')): o['k']=1
        C={'restoran':'#1d4a3d','salon':'#5c1a34','smjestaj':'#2f4256','servis':'#34383f','prodavnica':'#2a3f9e'}.get(ime,'#33414f')
        n=18; R_=4.5; Y=5.2; pr=[(-40,-.3),(-40,0),(Y-R_,0)]+[(Y-R_+R_*math.sin(a),R_-R_*math.cos(a)) for a in [math.pi/2*k/n for k in range(1,n+1)]]+[(Y,40),(Y+.3,40),(Y+.3,-.3)]
        p=profil('pod',pr,(-60,60),mat('pod',C,.55,spec=.4),0,os='x')
        for q_ in p.data.polygons: q_.use_smooth=len(q_.vertices)==4
        if st=='maska': p.is_holdout=True; s.S.cycles.max_bounces=1
        svijet((.03,.045,.07),.42 if on else .5); povrsina('mjesec',(-5,-7,9),(0,0,2.4),5,'#b9d0ea',90 if on else 150)
        if on: povrsina('ulica',(3.2,-9,6.2),(0,0,3.0),3.2,'#ffeeda',760); povrsina('lijevo',(-7,-5,4),(0,0,3),2.5,'#cfe0f5',120)
        else: povrsina('ulica',(3.2,-9,6.2),(0,0,3.0),3.2,'#9db8d8',70)
        kamera((0,-11.5,1.6),zariste=36*11.5/4.2,pomak=(0,.2586))
        s.snimi(f'{mapa}{ime}-{st}.png',providno=st=='maska')
        if st=='on':
            a=s.tacka((-wx,.12,zr[1])); b=s.tacka((wx,.12,zr[0])); c=s.tacka((-1.3,-.07,zs[1])); d=s.tacka((1.3,-.07,zs[0])); e=s.tacka((-1.5,0,0)); f=s.tacka((1.5,0,0))
            inf={'prozor':[a[0],a[1],b[0],b[1]],'tabla':[c[0],c[1],d[0],d[1]],'tlo':[e[0],e[1],f[0],f[1]]}
    return inf
if __name__=='__main__':
    brzo='--brzo' in sys.argv; ims=[a for a in sys.argv[1:] if not a.startswith('--')]
    J='/home/claude/tri/out/kuce.json'
    for im in ims:
        t=time.time(); inf=radi(im,300 if brzo else 960,14 if brzo else 48,'/tmp/v/' if brzo else '/home/claude/tri/out/')
        d=json.load(open(J)) if os.path.exists(J) else {}; d[im]=inf; json.dump(d,open(J,'w')); print('GOTOVO',im,round(time.time()-t,1),inf,flush=True)
