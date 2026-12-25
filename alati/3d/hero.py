"""Čovjek s leđa koji hoda prema vratima: 8 kadrova, pozadi jako svjetlo."""
import sys; sys.path.insert(0,'/home/claude/tri')
from maketa import *
for i in range(8):
    s.cisto(40,160,300); svijet(lin('#5b7288'),.32); m=M()
    povrsina('vrata',(0,3.4,.9),(0,0,.55),2.2,'#f1f8f4',560,2.6); povrsina('v2',(1.6,1.6,1.7),(0,0,.7),.8,'#f1f8f4',60); povrsina('gore',(-1.4,-3,3),(0,0,.6),1.6,'#a9bfd4',60)
    osoba((0,0,0),1.0,0,i/8,(mat('a','#35506b',.7),mat('b','#18222e',.75),mat('g','#c98f6b',.6),mat('c','#0a0f15',.4)),kosa=mat('k','#20160f',.7))
    kamera((0,-9,1.0),(0,0,.5),zariste=36*9.02/.62); s.snimi(f'/tmp/v/h{i}.png',True)
