import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
from collections import deque
import itertools
def solve(b,H=None,ex=()):
    """岩をぜんぶ穴（beh 15）か的に入れる。マップを移動しない"""
    b.snap();b.rock=set();b.obst=set();m=b.live();p=b.p0=b.pos();blk,ob,tg=b.prep(m,True)
    R=frozenset((x,y) for i,x,y in b.rock if i==m.id);blk-=R;blk|=set(ex)
    B=lambda x,y:m.beh(m.g[y*m.w+x])
    H=H or {(x,y) for y in range(m.h) for x in range(m.w) if B(x,y)==15 and not m.g[y*m.w+x]>>10&3}
    free=lambda x,y:0<=x<m.w and 0<=y<m.h and not m.g[y*m.w+x]>>10&3 and (x,y) not in blk
    def one(p,R):
        # どれか1つを穴に入れる（岩は全部動いてよい、浅い順）
        s=(p,R);pr={s:None};Q=deque([s])
        while Q and len(pr)<1500000:
            q=Q.popleft();(x,y),r=q
            for d,(dx,dy) in DV.items():
                n=(x+dx,y+dy);r2=r
                if not free(*n) or n in H or n in m.wt:continue
                e0,e1=m.g[y*m.w+x]>>12,m.g[n[1]*m.w+n[0]]>>12
                if e0 and e1 and e0!=e1 and 15 not in(e0,e1):continue
                if n in r:
                    a=(n[0]+dx,n[1]+dy)
                    if not free(*a) or a in r or a in m.wt and a not in H:continue
                    r2=r-{n}|{a}
                    if a in H:
                        L=[d]
                        while pr[q]:q,dd=pr[q];L.append(dd)
                        return L[::-1],n,r-{(n)},a
                t=(n,r2)
                if t not in pr:pr[t]=(q,d);Q.append(t)
    # 残りが解けるように順番をためす
    return one(p,R)
if __name__=='__main__':
    tag=sys.argv[1];b=Bot('jp',None,tag);b.load('last')
    ex=set()
    for i in range(40):
        r=solve(b,None,ex)
        if not r and ex:ex=set();continue
        print(r and (''.join(x[0] for x in r[0]),r[1:]))
        if not r:break
        z=b.dosoko(r[0]);print(z,b.pos(),NM.get(b.where()));b.run(120)
        if z=='fail':
            m=b.live();print([(l,a) for l,a in m.live.items() if l>=200]);ex={a for l,a in m.live.items() if l>=200};b.run(200);b.settle();b.shot('hole%d'%i)
    b.save('last')
    b.snap();m=b.live();print('旗',[b.flag(0x2f3+i) for i in range(4)],[b.flag(0x2f7+i) for i in range(4)],b.pos(),[(o['lid'],m.live.get(o['lid'])) for o in m.obj if o['s']&0x1ffffff==0x432cd2],b.rock)
