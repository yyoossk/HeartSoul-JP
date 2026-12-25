# 場面の切りかえで1〜3コマだけ乱れる所をさがす: flash.py win|lose|run|boss|catch rom
import sys;sys.path.insert(0,'/home/claude/w/tools')
from wb import wild
import numpy as np
from PIL import Image
how,rom=sys.argv[1],sys.argv[2]
P=0x20002d8;E=0x2000530;Z=0x201fdb4
class Rec:
    def __init__(r,s):r.s=s;r.q=[];r.hits=[];r.f=0;r.bad=[];r.st=0
    def go(r,n):
        for _ in range(n):
            r.s.g.run(1);r.f+=1;r.s.shot();im=r.s.i.pop();a=np.asarray(im).astype(int)[::4,::4]
            if r.q and (a==r.q[-1][1]).all():r.st+=1;r.q[-1][2]+=1;continue
            r.q.append([r.f,a,1,im]);
            if len(r.q)>3:r.q.pop(0)
            if len(r.q)==3:
                x,y,z=r.q;d=lambda p,q:np.abs(p[1]-q[1]).mean()
                if y[2]<=3 and d(x,y)>6 and d(y,z)>6 and d(x,z)<min(d(x,y),d(y,z))*.75+1:
                    r.bad.append((y[0],y[2],round(d(x,y)),round(d(y,z)),round(d(x,z)),r.s.g.r8(Z)));r.hits+=[x[3],y[3],z[3]]
    def key(r,k,n):r.s.g.hold(k);r.go(4);r.s.g.hold('none');r.go(n)
if how in('win','lose','run'):
    s=wild('fz'+how+rom,[(143,70 if how=='win' else 10,None,[34,33,53,247])],*((19,5) if how=='win' else (143,60)),rom);g=s.g
    r=Rec(s);r.go(200)
    for i in range(120):
        if how=='lose' and g.r16(P+0x56)>1:g.w16(P+0x56,1)
        r.key('A',12)
        if not g.r8(Z):break
    r.go(400)
else:
    exec(open('/home/claude/w/tools/bw.py').read().split("Z=0x201fdb4;seen")[0].replace("sys.argv[1]","'11'").replace("sys.argv[2]","rom").replace("sys.argv[3]","how"))
    r=Rec(s)
    for t in range(500):
        v=g.r8(0x200416e)
        if 0<v<5:g.w8(0x200416e,5)
        r.key('A',8)
        if g.r8(Z):break
    r.go(200)
    for i in range(150):
        r.key('A',14)
        if not g.r8(Z):break
    r.go(400)
print(how,rom,'frames',r.f,'Z',g.r8(Z),r.bad[:20])
if r.hits:s.i=r.hits[:60];s.n='flash_%s_%s'%(how,rom);s.sheet(6)
