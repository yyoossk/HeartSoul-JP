import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
import numpy as np
s=S('/home/claude/w/out/jp.gba','p','/home/claude/w/st9.ss');g=s.g
s.do('B 40 B 40 LEFT/20 60 '+'A 60 '*22+' 100 S')
def d():return np.frombuffer(g.read(0x02000000,0x40000),'<i2').astype(int)
s.sheet(1);a=d();g.hold('LEFT');g.run(17);g.hold('none');g.run(30);b=d();g.shot('sh/p1.png')
g.hold('LEFT');g.run(17);g.hold('none');g.run(30);c=d();g.shot('sh/p2.png')
s.g.save_state('st12.ss')
i=np.flatnonzero((b-a==-1)&(c-b==-1)&(a[...]>0)&(a<40))
for k in i:print(hex(0x2000000+k*2),a[k],b[k],c[k],'y',a[k+1])
