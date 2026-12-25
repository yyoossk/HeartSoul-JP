import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
import numpy as np
s=S('/home/claude/w/out/jp.gba','p','/home/claude/w/st14.ss');g=s.g
def d():
    a=np.frombuffer(g.read(0x02000000,0x40000),'<i2').astype(int);b=np.frombuffer(g.read(0x03000000,0x8000),'<i2').astype(int)
    return np.concatenate([a,b])
def mv(k):g.hold(k);g.run(12);g.hold('none');g.run(30)
r=[d()]
for k in('UP','DOWN','LEFT','LEFT','RIGHT'):
    mv(k);r.append(d());s.shot()
s.sheet(5)
D=[r[i+1]-r[i] for i in range(5)]
sg=[np.sign(q) for q in D]
x=np.flatnonzero((sg[0]==0)&(sg[1]==0)&(sg[2]==-1)&(sg[3]==-1)&(sg[4]==1)&(abs(D[2])<4)&(r[0]>0)&(r[0]<60))
for k in x:
    k=int(k);print(hex(0x2000000+k*2 if k<0x20000 else 0x3000000+(k-0x20000)*2),[list(map(int,q[k:k+2])) for q in r])
