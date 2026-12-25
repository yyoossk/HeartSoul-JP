import sys;sys.path.insert(0,'/home/claude/w/tools')
tag=sys.argv[1];plan=sys.argv[2:]
from adv import *
b=Bot('jp',None,tag);b.load('last')
for it in plan:
    # map:x,y,dir[,key]  そのマスへ行って向いてAを押す
    k,r=it.split(':');p=r.split(',');x,y=int(p[0]),int(p[1])
    for t in range(60):
        b.settle();r=b.search(-1,goal=lambda i,X,Y:NM.get(i)==k and (X,Y)==(x,y))
        if not r:print('行けない',it,NM.get(b.where()),b.pos());break
        if not r[0]:break
        w=b.walk(r[0])
        if w=='hang':b.shot('hangp');print('hang');break
    F,V=b.F,b.V
    if len(p)>2 and p[2]!='-':
        b.face(p[2]);b.press('A',20);ok=b.settle();b.run(40);print(ok)
    print(it,NM.get(b.where()),b.pos(),b.diff(F,V))
b.save('last');b.shot('plan')
