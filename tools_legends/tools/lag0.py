import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
import numpy as np
s=W('/home/claude/w/out/jp.gba','lag','/home/claude/w/st22.ss');g=s.g;g.run(60)
def snap():return np.frombuffer(g.read(0x3000000,0x8000)+g.read(0x2000000,0x40000),'<u2').astype(int)
a=snap();ok=None
for n in(1,1,3,7,50):
    g.run(n);b=snap();k=((b-a)&0xffff)==n;ok=k if ok is None else ok&k;a=b
for i in np.flatnonzero(ok):print(hex(0x3000000+2*i if i<0x4000 else 0x2000000+2*(i-0x4000)),end=' ')
