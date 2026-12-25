"""Vrata su otvorena: mračan hol, velika vrata Λ, čovjek koji maše i svjetlo po podu."""
import sys; sys.path.insert(0,'/home/claude/tri')
from maketa import *
def scena(w,h,uz,maska=False):
    s.cisto(uz,w,h); s.S.cycles.max_bounces=7; svijet(lin('#2b3d50'),.2 if not maska else 0); q=.0217
    zid=mat('zid','#1a2632',.9,spec=.2); U=(1.215,2.604); V=(1.736,3.646)
    for z in(-1,1): profil('zid',[(z*30,-.1),(z*U[0],-.1),(z*U[0],0),(0,U[1]),(0,30),(z*30,30)],(0,.5),zid,0)
    ok=mat('okvir','#f2f5f4',.5); ok2=bpy.data.materials['okvir'].node_tree.nodes['Principled BSDF']; ok2.inputs['Emission Color'].default_value=(*lin('#f2f5f4'),1); ok2.inputs['Emission Strength'].default_value=.42
    profil('ok',[(-V[0],0),(-U[0],0),(0,U[1]),(U[0],0),(V[0],0),(0,V[1])],(-.14,.5),ok,.012)
    p=kutija('pod',(-40,40),(-40,30),(-.2,0),mat('pod','#2a3948',.44,spec=.45),0)
    if maska: 
        for o in bpy.data.objects:
            if o.name.startswith(('zid','pod')): o.is_holdout=True
    ploca('iza',(-6,2.2,-.0),12,9,svijetli('iza','#f1f7f4',1.02)); 
    l=povrsina('sv',(0,1.7,2.2),(0,-1.6,0),2.4,'#f4faf6',230,2.6); povrsina('sv2',(0,1.2,1.2),(0,-4,0),1.8,'#f4faf6',110,2.0)
    povrsina('lice',(-2.6,-6,3.2),(0,-.4,1.1),1.6,'#dfe9f2',330)
    osoba((.12,-.52,0),1.62,math.pi-.06,None,(mat('a','#2f6df6',.7),mat('b','#1a2636',.7),mat('g','#d9a07a',.6),mat('c','#0a0f15',.4)),{1:((.1,0,.785),(.215,.035,.87),(.27,.07,1.03))},kosa=mat('k','#20160f',.7))
    kamera((0,-10.5,1.55),zariste=36*10.5/6.4,pomak=(0,.0))
if __name__=='__main__':
    if sys.argv[1]=='proba': scena(480,460,30); s.snimi('/tmp/v/kon.png')
    else:
        scena(1200,1150,72); s.snimi('/home/claude/tri/out/kontakt.png'); print([s.tacka(p) for p in((-1.215,0,0),(1.215,0,0),(-1.736,0,0),(1.736,0,0),(0,-.14,3.646))])
