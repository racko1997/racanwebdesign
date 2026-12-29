"""Suvo, druga verzija: krov od pravog crijepa. Zajednički dijelovi."""
import bpy,math,random,sys,os,json
import numpy as np
from mathutils import Vector,Matrix,noise
S=None
def lin(h):
    if not isinstance(h,str): return h
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]; return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
def cisto(uz,w,h,providno=False,eksp=0,look='AgX - Medium High Contrast'):
    global S,A,CA,SA
    bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=uz; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.denoising_input_passes='RGB_ALBEDO_NORMAL'
    c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=3; c.transmission_bounces=4; c.transparent_max_bounces=12; c.sample_clamp_indirect=8; c.caustics_reflective=False; c.caustics_refractive=False
    r=S.render; r.resolution_x=w; r.resolution_y=h; r.film_transparent=providno; r.image_settings.file_format='PNG'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='8'; r.use_persistent_data=True
    S.view_settings.view_transform='AgX'; S.view_settings.look=look; S.view_settings.exposure=eksp
    w_=bpy.data.worlds.new('w'); S.world=w_; w_.use_nodes=True
A=math.radians(38); CA,SA=math.cos(A),math.sin(A)
def Q(x,u,n=0): return Vector((x,u*CA-n*SA,u*SA+n*CA))
ROT=Matrix(((1,0,0),(0,CA,-SA),(0,SA,CA))).to_4x4()   # lokalno: x, niz krov u, normala n
def nebo(put,okret=0,jac=1,boja=None,sat=1,val=1):
    t=S.world.node_tree; N=t.nodes.new; L=t.links.new; bg=t.nodes.get('Background') or t.nodes[0]
    c=N('ShaderNodeTexCoord'); m=N('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,math.radians(okret)); e=N('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(put)
    h=N('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=sat; h.inputs['Value'].default_value=val
    L(c.outputs['Generated'],m.inputs[0]); L(m.outputs[0],e.inputs[0]); L(e.outputs[0],h.inputs['Color'])
    if boja:
        x=N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type='MULTIPLY'; x.inputs[0].default_value=1; x.inputs[7].default_value=(*lin(boja),1); L(h.outputs[0],x.inputs[6]); L(x.outputs[2],bg.inputs[0])
    else: L(h.outputs[0],bg.inputs[0])
    bg.inputs[1].default_value=jac
def sunce(smjer,boja,jac,ugao=1):
    l=bpy.data.lights.new('s','SUN'); l.energy=jac; l.color=lin(boja); l.angle=math.radians(ugao); o=bpy.data.objects.new('s',l); S.collection.objects.link(o); o.rotation_euler=(-Vector(smjer)).to_track_quat('-Z','Y').to_euler(); return o
def povrs(poz,meta,vel,boja,jac,v2=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=jac; l.color=lin(boja); l.shape='RECTANGLE'; l.size=vel; l.size_y=v2 or vel; o=bpy.data.objects.new('a',l); S.collection.objects.link(o); o.location=poz; o.rotation_euler=(Vector(meta)-Vector(poz)).to_track_quat('-Z','Y').to_euler(); return o
def kamera(poz,meta,f,pomak=(0,0),orto=None,fokus=None,otvor=None,valjaj=0):
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); S.collection.objects.link(o); S.camera=o; o.location=poz; q=(Vector(meta)-Vector(poz)).to_track_quat('-Z','Y'); o.rotation_euler=q.to_euler(); o.rotation_euler.rotate_axis('Z',math.radians(valjaj))
    c.lens=f; c.sensor_width=36; c.sensor_fit='HORIZONTAL'; c.shift_x,c.shift_y=pomak; c.clip_end=2000
    if orto: c.type='ORTHO'; c.ortho_scale=orto
    if otvor: c.dof.use_dof=True; c.dof.aperture_fstop=otvor; c.dof.focus_distance=fokus or (Vector(meta)-Vector(poz)).length
    return o
def tacka(p):
    from bpy_extras.object_utils import world_to_camera_view as f
    bpy.context.view_layer.update(); q=f(S,S.camera,Vector(p)); return round(100*q.x,2),round(100-100*q.y,2)
def snimi(put): S.render.filepath=put; bpy.ops.render.render(write_still=True)
def mreza(ime,v,f,m=None,glatko=False,bevel=0,seg=2,ugao=.6,mat_=None):
    me=bpy.data.meshes.new(ime); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.validate(); me.update(); o=bpy.data.objects.new(ime,me); S.collection.objects.link(o)
    if m: me.materials.append(m)
    if glatko:
        for p in me.polygons: p.use_smooth=True
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=ugao; b.harden_normals=False
    if mat_ is not None: o.matrix_world=mat_
    return o
def kutija(ime,x,y,z,m,bevel=.004,mat_=None,seg=2):
    (a,b),(c,d),(e,f)=x,y,z; v=[(a,c,e),(b,c,e),(b,d,e),(a,d,e),(a,c,f),(b,c,f),(b,d,f),(a,d,f)]
    return mreza(ime,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,False,bevel,seg,mat_=mat_)
def cijev(a,b,r,m,seg=32,r2=None,kape=True):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(a+b)/2,end_fill_type='NGON' if kape else 'NOTHING'); o=bpy.context.object; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
# ---------------- materijali
class Cv:
    def __init__(s,ime): s.m=bpy.data.materials.new(ime); s.m.use_nodes=True; s.t=s.m.node_tree; s.b=s.t.nodes['Principled BSDF']; s.N=s.t.nodes.new; s.L=s.t.links.new
    def koord(s,vrsta='Object',skala=(1,1,1)):
        if vrsta=='svijet': o=s.N('ShaderNodeNewGeometry').outputs['Position']
        else: o=s.N('ShaderNodeTexCoord').outputs[vrsta]
        m=s.N('ShaderNodeMapping'); m.inputs['Scale'].default_value=skala; s.L(o,m.inputs[0]); return m.outputs[0]
    def sum(s,k,skala,det=6,hr=.55,iskr=0,w=None):
        n=s.N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=skala; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=hr; n.inputs['Distortion'].default_value=iskr
        if w is not None: n.noise_dimensions='4D'; s.L(w,n.inputs['W'])
        s.L(k,n.inputs['Vector']); return n.outputs[0]
    def rampa(s,f,*st):
        r=s.N('ShaderNodeValToRGB'); e=r.color_ramp.elements; pr=[(p,(*lin(c),1) if not isinstance(c,(int,float)) else (c,c,c,1)) for p,c in st]
        e[0].position,e[0].color=pr[0]; e[1].position,e[1].color=pr[-1]
        for p,c in pr[1:-1]: x=e.new(p); x.color=c
        s.L(f,r.inputs[0]); return r.outputs[0]
    def mix(s,f,a,b,nacin='MIX'):
        x=s.N('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=nacin
        for v,i in((f,0),(a,6),(b,7)):
            if isinstance(v,(int,float)) and i==0: x.inputs[0].default_value=v
            elif isinstance(v,str): x.inputs[i].default_value=(*lin(v),1)
            else: s.L(v,x.inputs[i])
        return x.outputs[2]
    def mat(s,op,a,b=None,c=None):
        x=s.N('ShaderNodeMath'); x.operation=op
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.L(v,x.inputs[i])
        return x.outputs[0]
    def bump(s,h,jac,dist,na=None):
        x=s.N('ShaderNodeBump'); x.inputs['Strength'].default_value=jac; x.inputs['Distance'].default_value=dist; s.L(h,x.inputs['Height'])
        if na is not None: s.L(na,x.inputs['Normal'])
        return x.outputs[0]
    def ul(s,ime,v):
        i=s.b.inputs[ime]
        if isinstance(v,str): i.default_value=(*lin(v),1)
        elif isinstance(v,(int,float)): i.default_value=v
        else: s.L(v,i)
        return s
def glina(mokro=.0,staro=0,paleta=('#7d3420','#a94e2e','#c4673f','#8f3f27')):
    c=Cv('glina'); o=c.koord('Object'); g=c.koord('svijet'); info=c.N('ShaderNodeObjectInfo').outputs['Random']
    baza=c.rampa(info,(0,paleta[0]),(.3,paleta[1]),(.72,paleta[2]),(1,paleta[3]))
    w=c.mat('MULTIPLY',info,37.0)
    pjege=c.sum(o,14,8,.62,.4,w); boja=c.mix(c.rampa(pjege,(.36,0.0),(.72,.55)),baza,'#d99470')          # svjetlije pečeno
    tam=c.sum(o,6,7,.6,.8,w); boja=c.mix(c.rampa(tam,(.42,.62),(.66,0.0)),boja,'#4a2117')
    sitno=c.sum(o,160,3,.7); boja=c.mix(.35,boja,c.rampa(sitno,(.3,'#5d5d5d'),(.7,'#ffffff')),'MULTIPLY')
    mrlje=c.sum(g,1.1,5,.6,.5); boja=c.mix(c.rampa(mrlje,(.4,0.0),(.75,.42)),boja,c.mix(1.0,boja,'#8a7a70','MULTIPLY'))
    hr=c.rampa(c.sum(o,40,5,.6),(.3,.62),(.7,.88))
    if staro:
        mah=c.sum(g,2.6,10,.72,.9); m1=c.rampa(mah,(.5,0.0),(.6,1.0)); fin=c.sum(o,70,4,.7); zel=c.rampa(fin,(.3,'#20260f'),(.5,'#4a5520'),(.75,'#7d8440'))
        liš=c.rampa(c.sum(o,26,4,.75,.3,w),(.6,0.0),(.66,1.0)); boja=c.mix(.55,boja,'#5b4a40'); boja=c.mix(c.mat('MULTIPLY',liš,.75),boja,'#a7a48f'); boja=c.mix(m1,boja,zel); hr=c.mix(m1,hr,'#ffffff')
        vis=c.mat('MULTIPLY_ADD',m1,.9,c.mat('MULTIPLY',fin,.5))
    n=c.bump(c.sum(o,320,2,.6),.18,.0012); n=c.bump(c.sum(o,34,6,.6,.2,w),.35,.004,n)
    if staro: n=c.bump(vis,.9,.012,n)
    c.ul('Base Color',boja).ul('Roughness',hr).ul('Specular IOR Level',.4); c.L(n,c.b.inputs['Normal'])
    if mokro:
        mk=c.rampa(c.sum(g,3.1,6,.6,.7),(.34,.25),(.62,1.0)); c.ul('Base Color',c.mix(c.mat('MULTIPLY',mk,.5*mokro),boja,c.mix(1.0,boja,'#7b6b66','MULTIPLY')))
        c.ul('Coat Weight',c.mat('MULTIPLY',mk,mokro)); c.b.inputs['Coat Roughness'].default_value=.07; c.b.inputs['Coat IOR'].default_value=1.33; cn=c.bump(c.sum(o,22,4,.55,.6,w),.22,.004); c.L(cn,c.b.inputs['Coat Normal'])
    return c.m
def drvo(b1='#a87a4c',b2='#6f4a2a',svj='#c79a66',os_=0,hr=.62):
    c=Cv('drvo'); sk=[14,14,14]; sk[os_]=.7; o=c.koord('Object',tuple(sk)); info=c.N('ShaderNodeObjectInfo').outputs['Random']; w=c.mat('MULTIPLY',info,50.0)
    god=c.sum(o,1.0,3,.5,2.2,w); v=c.mat('FRACT',c.mat('MULTIPLY',god,9.0)); b=c.rampa(v,(0,b2),(.12,b1),(.6,svj),(1,b1))
    sk2=[90,90,90]; sk2[os_]=2.5; vl=c.sum(c.koord('Object',tuple(sk2)),1,4,.6,0,w); b=c.mix(.5,b,c.rampa(vl,(.3,'#6b6b6b'),(.7,'#ffffff')),'MULTIPLY'); b=c.mix(.35,b,c.rampa(info,(0,'#a08c7a'),(1,'#ffffff')),'MULTIPLY')
    c.ul('Base Color',b).ul('Roughness',hr).ul('Specular IOR Level',.3); n=c.bump(vl,.35,.0015); c.L(n,c.b.inputs['Normal']); return c.m
def lim(boja='#8b9296',hr=.32,patina=.5):
    c=Cv('lim'); g=c.koord('Object'); s_=c.sum(g,5,7,.65,.4); b=c.mix(c.rampa(s_,(.35,0.0),(.7,patina)),boja,'#5f686d'); c.ul('Base Color',b).ul('Metallic',.92).ul('Roughness',c.rampa(c.sum(g,12,6,.7),(.3,hr-.08),(.75,hr+.22))); n=c.bump(c.sum(g,2.2,3,.5),.12,.01); c.L(n,c.b.inputs['Normal']); return c.m
def cigla():
    c=Cv('cigla'); o=c.koord('Object'); i=c.N('ShaderNodeObjectInfo').outputs['Random']; b=c.rampa(i,(0,'#5e2a1d'),(.35,'#87402b'),(.7,'#9b5136'),(1,'#6d3626')); w=c.mat('MULTIPLY',i,31.0)
    n1=c.sum(o,26,8,.7,.3,w); b=c.mix(c.rampa(n1,(.45,0.0),(.75,.6)),b,'#c08a6e'); b=c.mix(c.rampa(c.sum(o,9,5,.6,0,w),(.5,0.0),(.8,.6)),b,'#33201a'); c.ul('Base Color',b).ul('Roughness',.88); n=c.bump(n1,.55,.006); n=c.bump(c.sum(o,150,3,.7),.3,.0015,n); c.L(n,c.b.inputs['Normal']); return c.m
def beton(b1='#8f8d88',b2='#6d6b67'):
    c=Cv('bet'); o=c.koord('Object'); s_=c.sum(o,7,9,.7); c.ul('Base Color',c.rampa(s_,(.3,b2),(.7,b1))).ul('Roughness',.92); n=c.bump(c.sum(o,60,6,.7),.5,.004); c.L(n,c.b.inputs['Normal']); return c.m
def prosto(boja,hr=.5,sjaj=0,spec=.4,metal=0):
    c=Cv('p'); c.ul('Base Color',boja).ul('Roughness',hr).ul('Specular IOR Level',spec).ul('Metallic',metal)
    if sjaj: c.ul('Emission Color',boja); c.b.inputs['Emission Strength'].default_value=sjaj
    return c.m
def staklo():
    c=Cv('st'); c.ul('Base Color','#ffffff').ul('Roughness',.02); c.b.inputs['Transmission Weight'].default_value=1; c.b.inputs['IOR'].default_value=1.45; return c.m
# ---------------- crijep
SIR,KOR=.215,.335; DUZ=.425
def crijep_mreze(m,n=5,napuklo=False):
    """Mediteranski crijep: valjak lijevo, korito desno. Nekoliko komada sa sitnim razlikama."""
    izl=[]
    for v in range(n):
        random.seed(100+v); xs=np.concatenate([np.linspace(-.012,.108,19),np.linspace(.118,.243,9)[0:]]); ys=np.concatenate([[0,.0025,.006,.012,.022],np.linspace(.05,DUZ,13)])
        V=[]
        for y in ys:
            for x in xs:
                t=(x-.048)/.058; z=.047*max(0,math.cos(max(-1,min(1,t))*math.pi/2))**.82
                k=(x-.108)/.135
                if x>.106: z=.0035-.007*math.sin(math.pi*max(0,min(1,k)))+(.009*max(0,(k-.86)/.14)**2)
                if y<.022: z-=.007*(1-y/.022)**2.2           # zaobljena donja ivica
                z+=.0016*noise.noise(Vector((x*9+v*7,y*7,v*3.1)))+.0007*noise.noise(Vector((x*40,y*40,v)))
                V.append((x,y+.0012*noise.noise(Vector((x*30,v*5,0))),z))
        X=len(xs); F=[(j*X+i,j*X+i+1,(j+1)*X+i+1,(j+1)*X+i) for j in range(len(ys)-1) for i in range(X-1)]
        o=mreza('cr',V,F,m,True); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.0165; so.offset=-1; so.use_even_offset=False; b=o.modifiers.new('b','BEVEL'); b.width=.0018; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=.9; su=o.modifiers.new('u','SUBSURF'); su.levels=0; su.render_levels=0
        d=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(d)); 
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(48)); bpy.data.objects.remove(o); izl.append(me)
    return izl
def postavi(me,x,u,n=.0,okret=0,dig=0,nagib=0):
    o=bpy.data.objects.new('c',me); S.collection.objects.link(o)
    M=Matrix.Translation(Q(x,u,n))@ROT@Matrix.Rotation(math.radians(3.1)+dig,4,'X')@Matrix.Rotation(okret,4,'Z')@Matrix.Rotation(nagib,4,'Y'); o.matrix_world=M; return o
def polje(ms,x0,x1,u0,redova,preskoci=None,nered=1,n=.0,sj=1,fn=None):
    random.seed(sj); k=int(round((x1-x0)/SIR))
    for r in range(redova):
        for i in range(k):
            x=x0+i*SIR; u=u0+r*KOR
            if preskoci and preskoci(x+.1,u+.17,r,i): continue
            kw=dict(okret=random.gauss(0,.0045)*nered,dig=random.gauss(0,.0035)*nered,nagib=random.gauss(0,.006)*nered); dx,du=random.gauss(0,.0016)*nered,random.gauss(0,.0028)*nered
            if fn:
                f=fn(r,i,x,u)
                if f: kw.update(f.get('kw',{})); dx+=f.get('dx',0); du+=f.get('du',0)
            postavi(random.choice(ms),x+dx,u+du,n+(f.get('n',0) if fn and f else 0),**kw)
def sljeme(m,x0,x1,u,n=.05,duz=.40,r=.118,nered=1):
    N=22; ys=[0,.004,.012,.03,.06,.2,duz]; V=[]
    for y in ys:
        for i in range(N+1):
            a=math.pi*1.06*i/N-math.pi*.03; q=r*(1+.10*(1-y/duz)); q-=(.006*(1-y/.012)**2 if y<.012 else 0); q+=.006*math.exp(-((y-.03)/.012)**2)
            V.append((y,-q*math.cos(a),q*math.sin(a)*.86))
    X=N+1; F=[(j*X+i,(j+1)*X+i,(j+1)*X+i+1,j*X+i+1) for j in range(len(ys)-1) for i in range(N)]
    o=mreza('slj',V,F,m,True); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.014; so.offset=-1; d=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(d)); bpy.data.objects.remove(o); 
    for p in me.polygons: p.use_smooth=True
    me.set_sharp_from_angle(angle=math.radians(50)); random.seed(3); x=x0; vr=Q(0,u,0)
    while x<x1:
        o=bpy.data.objects.new('sl',me); S.collection.objects.link(o); o.matrix_world=Matrix.Translation((x,vr.y,vr.z+n+random.gauss(0,.002)*nered))@Matrix.Rotation(random.gauss(0,.008)*nered,4,'Z')@Matrix.Rotation(random.gauss(0,.006)*nered,4,'Y'); x+=duz-.055
def zadnja(m,x0,x1,u):
    v=Q(0,u,0); mreza('zad',[(x0,v.y+.02,v.z+.02),(x1,v.y+.02,v.z+.02),(x1,v.y+4,v.z-3.1),(x0,v.y+4,v.z-3.1)],[(0,1,2,3)],m)
def dimnjak(x,u,w=.66,d=.52,vis=1.15,mc=None,mm=None,ml=None,kapa=True,sj=5,gornji=None):
    """Zidan dimnjak: cigla po cigla, opšav od lima. (x,u) = sredina na krovu."""
    random.seed(sj); p=Q(x,u,0); x0,x1=x-w/2,x+w/2; y0,y1=p.y-d/2,p.y+d/2; z0=p.z-d/2*math.tan(A)-.12; z1=(gornji if gornji is not None else p.z+d/2*math.tan(A)+vis)
    kutija('mal',(x0+.008,x1-.008),(y0+.008,y1-.008),(z0,z1),mm,.002); hz=.065; f=.011; z=z0; r=0
    cg=[]
    while z<z1-.01:
        def niz(a,b,sm):
            L=b-a; k=max(1,round(L/.225)); s_=L/k; t=[a+i*s_ for i in range(k+1)] if not sm else [a]+[a+(i+.5)*s_ for i in range(k)]+[b]; return list(zip(t,t[1:]))
        for a,b in niz(x0,x1,r%2):
            for yy in(y0,y1-.1): q=random.gauss(0,.0016); kutija('cg',(a+f/2,b-f/2),(yy+q-(0),yy+.1+q),(z+f/2,z+hz-f/2+.004),mc,.0035)
        for a,b in niz(y0+.1,y1-.1,(r+1)%2):
            for xx in(x0,x1-.1): q=random.gauss(0,.0016); kutija('cg',(xx+q,xx+.1+q),(a+f/2,b-f/2),(z+f/2,z+hz-f/2+.004),mc,.0035)
        z+=hz+f*.6; r+=1
    if kapa:
        for k,(e,h) in enumerate(((.03,.05),(.055,.05))): kutija('v',(x0-e,x1+e),(y0-e,y1+e),(z1+k*.05,z1+k*.05+h),mc if k==0 else mm,.006)
        kutija('kapa',(x0-.09,x1+.09),(y0-.09,y1+.09),(z1+.1,z1+.165),beton(),.012)
        for dx in(-.15,.15): cijev((x+dx,p.y,z1+.16),(x+dx,p.y,z1+.42),.085,ml,40,.082); cijev((x+dx,p.y,z1+.5),(x+dx,p.y,z1+.515),.13,ml,40); cijev((x+dx,p.y,z1+.515),(x+dx,p.y,z1+.58),.13,ml,40,.01); [cijev((x+dx+.07*math.cos(a),p.y+.07*math.sin(a),z1+.4),(x+dx+.07*math.cos(a),p.y+.07*math.sin(a),z1+.51),.005,ml,8) for a in(.6,2.7,4.7)]
    return x0,x1,y0,y1,p
def opsav(x0,x1,u,y0,y1,ml,pad=.17,razdvoj=0):
    """Limeni opšav oko dimnjaka: prednja kecelja, bočne stepenice, sve prati krov."""
    uf=y0/CA; ub=y1/CA
    def ploca(a,b,c,d,n0,n1,**k): return kutija('op',(a,b),(c,d),(n0,n1),ml,.003,ROT,3)
    N=26; V=[];F=[]                                    # prednja kecelja, blago oblikovana preko valova
    for j in range(9):
        for i in range(N*2+1):
            xx=x0-pad+(x1-x0+2*pad)*i/(N*2); uu=uf-.21+.23*j/8; t=((xx/SIR)%1); val=.030*max(0,math.cos((t*SIR-.048)/.058*math.pi/2) if t*SIR<.106 else 0); V.append((xx,uu,.064+val*(1-j/8)*.8+.004*(j/8)))
    W=N*2+1
    for j in range(8):
        for i in range(W-1): F.append((j*W+i,j*W+i+1,(j+1)*W+i+1,(j+1)*W+i))
    o=mreza('kec',V,F,ml,True,mat_=ROT); so=o.modifiers.new('s','SOLIDIFY'); so.thickness=.003; so.offset=1
    for a,b in((x0-pad,x0+.004),(x1-.004,x1+pad)):
        ploca(a,b,uf-.03,ub+.12,.066,.070); kutija('rub',(a if a<x0-.1 else b-.012,(a if a<x0-.1 else b-.012)+.012),(uf-.03,ub+.12),(.07,.086),ml,.004,ROT)
    ploca(x0-pad,x1+pad,ub-.01,ub+.2,.072,.076)
    # uz zid: stepenasto
    k=5; dy=(y1-y0)/k
    for xx,sm in((x0-.006,-1),(x1+.006,1)):
        for i in range(k):
            a=y0+i*dy; zt=(a+dy)*math.tan(A)+.25; mreza('st',[(xx+sm*.002,a,a*math.tan(A)+.04),(xx+sm*.002,a+dy+.02,(a+dy+.02)*math.tan(A)+.04),(xx+sm*.002,a+dy+.02,zt),(xx+sm*.002,a,zt)],[(0,1,2,3)],ml).modifiers.new('s','SOLIDIFY').thickness=.003
    kutija('pr',(x0-.01,x1+.01),(y0-.012,y0-.006),(y0*math.tan(A)+.03,y0*math.tan(A)+.24),ml,.002)
def prozor(x,u,w=.78,h=1.18,ram=None,sj=None,stk=None,svjetlo='#ffb765',jac=7):
    """Krovni prozor: tamni okvir, staklo, topla soba ispod."""
    R=ROT; f=.075; n0=.03; n1=.135
    for a,b,c,d in((x-w/2,x+w/2,u,u+f),(x-w/2,x+w/2,u+h-f,u+h),(x-w/2,x-w/2+f,u+f,u+h-f),(x+w/2-f,x+w/2,u+f,u+h-f)): kutija('ok',(a,b),(c,d),(n0,n1),ram,.008,R,3)
    kutija('gor',(x-w/2-.01,x+w/2+.01),(u+h-.13,u+h+.02),(n1-.02,n1+.03),ram,.012,R,3)
    kutija('stk',(x-w/2+f,x+w/2-f),(u+f,u+h-f),(.098,.104),stk,.001,R)
    # soba ispod
    t=prosto('#e9d9bf',.9); 
    for a,b,c,d,e,g in((x-w/2+f,x+w/2-f,u+f,u+h-f,-1.0,-.98),): kutija('dno',(a-.4,b+.4),(c-.4,d+.4),(e,g),prosto(svjetlo,.9,jac),.0,R)
    for a,b,c,d in((x-w/2+f-.02,x-w/2+f,u+f,u+h-f),(x+w/2-f,x+w/2-f+.02,u+f,u+h-f),(x-w/2+f,x+w/2-f,u+f-.02,u+f),(x-w/2+f,x+w/2-f,u+h-f,u+h-f+.02)): kutija('sp',(a,b),(c,d),(-.45,.09),t,.0,R)
    # opšav
    kutija('o1',(x-w/2-.13,x+w/2+.13),(u-.2,u+.01),(.066,.070),sj,.003,R); kutija('o2',(x-w/2-.13,x-w/2),(u-.02,u+h+.05),(.064,.069),sj,.003,R); kutija('o3',(x+w/2,x+w/2+.13),(u-.02,u+h+.05),(.072,.077),sj,.003,R); kutija('o4',(x-w/2-.13,x+w/2+.13),(u+h-.01,u+h+.14),(.07,.075),sj,.003,R)
def oluk(x0,x1,ml,r=.075,nosaci=True,u=-.04,n=-.02):
    p=Q(0,u,n); cy,cz=p.y-.055,p.z-.01; N=20; V=[];F=[]; pr=[(cy+r*math.cos(math.pi+math.pi*i/N),cz+r*math.sin(math.pi+math.pi*i/N)) for i in range(N+1)]; rb=[(pr[0][0]-.012*math.sin(a)*1.0-.0,pr[0][1]+.010-.010*math.cos(a)) for a in np.linspace(math.pi*1.7,0,8)]
    pr=rb+pr
    for x in(x0,x1): V+=[(x,a,b) for a,b in pr]
    k=len(pr); F=[(i,i+1,k+i+1,k+i) for i in range(k-1)]; o=mreza('ol',V,F,ml,True); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.0022
    if nosaci:
        x=x0+.35
        while x<x1: 
            q=[(cy+(r+.004)*math.cos(math.pi+math.pi*i/N),cz+(r+.004)*math.sin(math.pi+math.pi*i/N)) for i in range(N+1)]; V=[(xx,a,b) for xx in(x,x+.025) for a,b in q]; o=mreza('no',V,[(i,i+1,N+1+i+1,N+1+i) for i in range(N)],ml,True); o.modifiers.new('s','SOLIDIFY').thickness=.004; x+=.75
    return cy,cz
