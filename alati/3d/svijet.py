"""Zajednička 3D radionica za Racan sajt: materijali, oblici, svjetla, kamera, prikaz."""
import bpy, math, os, json
from mathutils import Vector
S=None
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)
def cisto(uzorci=64,w=760,h=1216,ekspozicija=0.0):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True)
    S=bpy.context.scene; S.render.engine='CYCLES'; c=S.cycles
    c.device='CPU'; c.samples=uzorci; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=6; c.diffuse_bounces=4; c.glossy_bounces=3; c.transmission_bounces=2; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
    S.render.resolution_x=w; S.render.resolution_y=h; S.render.resolution_percentage=100
    S.view_settings.view_transform='AgX' if False else 'Standard'; S.view_settings.exposure=ekspozicija
    S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'
    S.render.threads_mode='AUTO'; S.render.use_persistent_data=True
    w_=bpy.data.worlds.new('w'); S.world=w_; w_.use_nodes=True
    return S
def svijet(boja,jac):
    n=S.world.node_tree.nodes.get('Background') or S.world.node_tree.nodes[0]
    n.inputs[0].default_value=(*boja,1); n.inputs[1].default_value=jac
def mat(ime,boja,hrap=.75,sjaj=0.0,metal=0,sheen=0,spec=.35):
    m=bpy.data.materials.new(ime); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*(lin(boja) if isinstance(boja,str) else boja),1); b.inputs['Roughness'].default_value=hrap; b.inputs['Metallic'].default_value=metal
    b.inputs['Specular IOR Level'].default_value=spec
    if sjaj: b.inputs['Emission Color'].default_value=(*(lin(boja) if isinstance(boja,str) else boja),1); b.inputs['Emission Strength'].default_value=sjaj
    return m
def svijetli(ime,boja,jac):
    m=bpy.data.materials.new(ime); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    e=t.nodes.new('ShaderNodeEmission'); o=t.nodes.new('ShaderNodeOutputMaterial'); e.inputs[0].default_value=(*(lin(boja) if isinstance(boja,str) else boja),1); e.inputs[1].default_value=jac; t.links.new(e.outputs[0],o.inputs[0]); return m
def slika(ime,put,jac,uv=(0,0,1,1)):
    """Svijetleća ploča sa slikom; uv = dio slike (x0,y0,x1,y1), y odozdo."""
    m=bpy.data.materials.new(ime); m.use_nodes=True; t=m.node_tree; t.nodes.clear()
    e=t.nodes.new('ShaderNodeEmission'); o=t.nodes.new('ShaderNodeOutputMaterial'); i=t.nodes.new('ShaderNodeTexImage'); i.image=bpy.data.images.load(put); i.extension='EXTEND'
    e.inputs[1].default_value=jac; t.links.new(i.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],o.inputs[0]); return m
def obj(ime,v,f,m=None,bevel=0,glatko=False,seg=2):
    me=bpy.data.meshes.new(ime); me.from_pydata([tuple(map(float,p)) for p in v],[],f); me.validate(); me.update()
    o=bpy.data.objects.new(ime,me); S.collection.objects.link(o)
    if m: me.materials.append(m)
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=.6
    if glatko:
        for p in me.polygons: p.use_smooth=True
    return o
def kutija(ime,x,y,z,m,bevel=.012):
    """x=(od,do) ..."""
    (a,b),(c,d),(e,f)=x,y,z
    v=[(a,c,e),(b,c,e),(b,d,e),(a,d,e),(a,c,f),(b,c,f),(b,d,f),(a,d,f)]
    return obj(ime,v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m,bevel)
def profil(ime,tacke,y,m,bevel=.012,os='y'):
    """Poligon u ravni xz (redom suprotno od kazaljke gledano od kamere) izvučen po dubini y=(od,do)."""
    n=len(tacke); a,b=y
    A=sum(tacke[i][0]*tacke[(i+1)%n][1]-tacke[(i+1)%n][0]*tacke[i][1] for i in range(n))
    if A<0: tacke=tacke[::-1]
    if os=='y': v=[(p[0],a,p[1]) for p in tacke]+[(p[0],b,p[1]) for p in tacke]
    else: v=[(a,p[0],p[1]) for p in tacke]+[(b,p[0],p[1]) for p in tacke]
    f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    if os!='y': f=[t[::-1] for t in f]
    return obj(ime,v,f,m,bevel)
def okvir(ime,vani,rupa,y,m,bevel=.012):
    """Ploča sa pravougaonom rupom: vani = poligon, rupa=(x0,x1,z0,z1). Rupa se izreže booleanom."""
    o=profil(ime,vani,y,m,0); (x0,x1,z0,z1)=rupa
    r=kutija(ime+'_r',(x0,x1),(y[0]-.2,y[1]+.2),(z0,z1),None,0)
    b=o.modifiers.new('rupa','BOOLEAN'); b.object=r; b.operation='DIFFERENCE'; b.solver='EXACT'; r.hide_render=True; r.hide_viewport=True; r.display_type='BOUNDS'
    if bevel: q=o.modifiers.new('b','BEVEL'); q.width=bevel; q.segments=2; q.limit_method='ANGLE'; q.angle_limit=.6
    return o
def cijev(ime,a,b,r,m,r2=None,seg=20):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cone_add(vertices=seg,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(a+b)/2)
    o=bpy.context.object; o.name=ime; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    if m: o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=len(p.vertices)==4
    return o
def kugla(ime,c,r,m,s=(1,1,1),seg=32):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=r,location=c); o=bpy.context.object; o.name=ime; o.scale=s
    if m: o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth=True
    return o
def ploca(ime,c,sx,sz,m):
    """Uspravna ploča okrenuta kameri, donji lijevi ugao u c."""
    x,y,z=c; o=obj(ime,[(x,y,z),(x+sx,y,z),(x+sx,y,z+sz),(x,y,z+sz)],[(0,1,2,3)],m)
    uv=o.data.uv_layers.new(); 
    for l,k in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=k
    return o
def povrsina(ime,poz,meta,vel,boja,jac,vel2=None):
    l=bpy.data.lights.new(ime,'AREA'); l.energy=jac; l.color=lin(boja) if isinstance(boja,str) else boja; l.shape='RECTANGLE'; l.size=vel; l.size_y=vel2 or vel
    o=bpy.data.objects.new(ime,l); S.collection.objects.link(o); o.location=poz; o.rotation_euler=(Vector(meta)-Vector(poz)).to_track_quat('-Z','Y').to_euler(); return o
def sunce(ime,smjer,boja,jac,ugao=3):
    l=bpy.data.lights.new(ime,'SUN'); l.energy=jac; l.color=lin(boja) if isinstance(boja,str) else boja; l.angle=math.radians(ugao)
    o=bpy.data.objects.new(ime,l); S.collection.objects.link(o); o.rotation_euler=Vector(smjer).to_track_quat('-Z','Y').to_euler(); return o
def kamera(poz,meta=None,zariste=50,pomak=(0,0),orto=None):
    c=bpy.data.cameras.new('k'); o=bpy.data.objects.new('k',c); S.collection.objects.link(o); S.camera=o; o.location=poz
    d=(Vector(meta)-Vector(poz)) if meta is not None else Vector((0,1,0)); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    c.lens=zariste; c.sensor_width=36; c.sensor_fit='HORIZONTAL'; c.shift_x,c.shift_y=pomak; c.clip_end=500
    if orto: c.type='ORTHO'; c.ortho_scale=orto
    return o
def tacka(p):
    """3D tačka u udio slike (x slijeva, y odozgo)."""
    from bpy_extras.object_utils import world_to_camera_view as f
    bpy.context.view_layer.update(); q=f(S,S.camera,Vector(p)); return round(q.x,5),round(1-q.y,5)
def snimi(put,providno=False):
    S.render.film_transparent=providno; S.render.filepath=put; bpy.ops.render.render(write_still=True)
def rup(tacke,bevel=0): return tacke
