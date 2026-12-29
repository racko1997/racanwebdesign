"""Dva pokrova iz istog ugla, za računicu."""
import sys; sys.path.insert(0,'/home/claude/krov')
import krov as k; from krov import *
b='--brzo' in sys.argv; koji=[a for a in sys.argv[1:] if not a.startswith('--')] or ['crijep','lim']; q=.36 if b else 1
for s in koji:
    k.cisto(20 if b else 44,round(1760*q),round(1100*q),False,eksp=.15); nebo('/home/claude/krov/nebo.hdr',222,.6,'#d3dde6',.7); sunce((-.95,.12,.42),'#ffd0a0',4.2,1.0)
    if s=='crijep': polje(crijep_mreze(glina(0)),-4.3,8.6,-.02,24,None,1.0)
    else:
        c=Cv('graf'); o=c.koord('Object'); i_=c.N('ShaderNodeObjectInfo').outputs['Random']; c.ul('Base Color',c.mix(c.rampa(c.sum(o,3,6,.6,.4),(.4,0.0),(.75,.5)),'#4a5359','#626c73')).ul('Metallic',.55).ul('Roughness',c.rampa(c.sum(o,22,5,.7),(.3,.26),(.7,.38))).ul('Specular IOR Level',.5)
        n=c.bump(c.sum(c.koord('Object',(1.6,.7,1)),1.3,3,.5,.6,c.mat('MULTIPLY',i_,50.0)),.5,.012); n=c.bump(c.sum(o,700,2),.08,.0006,n); c.L(n,c.b.inputs['Normal']); w=.51
        for i in range(-9,18):
            x=i*w; kutija('tabla',(x+.004,x+w-.004),(-.05,9),(-.006,0),c.m,.0015,ROT); prof=[(x-.006,0),(x-.006,.030),(x+.012,.032),(x+.012,.024),(x+.004,.022),(x+.004,0)]
            V=[(a,u,z) for u in(-.05,9) for a,z in prof]; N=len(prof); mreza('fal',V,[(j,j+1,N+j+1,N+j) for j in range(N-1)],c.m,False,.0012,2,mat_=ROT)
            for u in(1.4+(i%2)*.9,4.6+(i%3)*.7): kutija('sp',(x+.004,x+w-.004),(u,u+.022),(0,.004),c.m,.002,ROT)
    if s=='lim': povrs((6,9,9),(1,2,1.5),7,'#dfeaf3',900); povrs((-5,5,4),(1,2,1.5),2.5,'#ffcf9c',160)
    m=Q(.9,2.7,0); kamera(m+Vector((-2.15,-1.55,1.05)),m+Vector((0,-.25,-.18)),34,(0,0),otvor=8); snimi(f'/home/claude/krov/out/pokrov-{s}{"-b" if b else ""}.png'); print('GOTOVO',s,flush=True)
