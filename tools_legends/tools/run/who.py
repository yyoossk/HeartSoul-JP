# まだの目的の一覧と、届かない所
import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
b=Bot('jp',None,sys.argv[1]);b.load(sys.argv[2]);b.search(-1);b.D=getattr(b,'D',{});R={}
for (i,x,y,z) in b.D:R.setdefault(i,set()).add((x,y))
print('マップ',len(R),'バッジ',[i for i in range(8) if b.flag(0x880+i)],'surf',b.surf)
seen=set()
for i in list(R):
    m=getmap(i);blk,ob,tg=b.prep(m,b.where()==i)
    for (x,y),L in ob.items():
        if any((x+dx*r,y+dy*r) in R[i] for dx,dy in DV.values() for r in(1,2)):continue
        for o in L:
            if b.tier(o)==1:print('届かない',m.k,o['i'],(x,y),hex(o['s']),'fail',b.fail.get((m.k,o['i'])))
    for w in m.warp:
        d=getmap(w[3])
        if d and d.id not in R:print('入れない',m.k,w[:2],'→',d.k, 'beh',m.beh(m.g[w[1]*m.w+w[0]]) if w[1]*m.w+w[0]<len(m.g) else '')
    for c in m.con:
        d=getmap(c[2])
        if d and d.id not in R:print('つながり×',m.k,c[0],d.k)
