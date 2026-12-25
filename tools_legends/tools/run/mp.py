import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
b=Bot('jp',None,sys.argv[1]);b.load(sys.argv[2]);b.snap();b.p0=b.pos();b.live();k=sys.argv[3];m=getmap(MP[k])
n=[(q) for q in ()]
import heapq
# 到達できるマス
b.search(-1);R=b.D if hasattr(b,'D') else {}
blk,ob,tg=b.prep(m,b.where()==m.id)
rs={(x,y) for (i,x,y,z) in R if i==m.id}
for Y in range(m.h):
    r=''
    for X in range(m.w):
        v=m.g[Y*m.w+X];bh=m.beh(v);c='O' if (X,Y) in ob else 'X' if (X,Y) in blk else 'S' if (X,Y) in tg else 'D' if (X,Y) in m.wt else '^' if bh in JUMP else '#' if v>>10&3 else '~' if bh in WATER else '.' if (X,Y) in rs else '%x'%(v>>12)
        r+=c
    print('%3d'%Y,r)
for o in m.obj:print(o['i'],o['lid'],o['x'],o['y'],hex(o['s']),hex(o['fl']),b.flag(o['fl']),hex(o['gfx']))
print([(s['x'],s['y'],hex(s['v']),s['c'],b.var(s['v']),hex(s['s'])) for s in m.step]);print(m.warp,[(c[0],c[1],NM.get(c[2])) for c in m.con])
