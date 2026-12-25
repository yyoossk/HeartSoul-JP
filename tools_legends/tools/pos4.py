import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
import numpy as np
s=S('/home/claude/w/out/jp.gba','p','/home/claude/w/st13.ss');g=s.g
s.do('DOWN/17 30 A 60 S A 60 S A 60 S A 60 S A 60 S B 40 B 40 S')
def d():return np.frombuffer(g.read(0x02000000,0x40000),'<i2').astype(int)
def mv(k):g.hold(k);g.run(17);g.hold('none');g.run(30)
r=[d()]
for k in('DOWN','LEFT','LEFT','DOWN'):
    mv(k);r.append(d())
s.shot();s.sheet(4)
x=np.flatnonzero((r[1]==r[0])&(r[2]-r[1]==-1)&(r[3]-r[2]==-1)&(r[4]==r[3]))
for k in x:
    if k+1<len(r[0]) and r[1][k+1]-r[0][k+1]==1:print(hex(0x2000000+int(k)*2),[list(map(int,q[k:k+2])) for q in r])
g.save_state('st14.ss')
