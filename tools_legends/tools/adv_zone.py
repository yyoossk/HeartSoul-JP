"""行っていないマップを順番に回る。歩けない所（しかけ）はテレポートで越える
使い方: python3 tools/adv_zone.py ロム 状態の名前 出力の名前 秒 マップ名...（. から始まる名前は先頭が同じもの全部）"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
rom,src,tag,secs=sys.argv[1:5];maps=[k for a in sys.argv[5:] for k in MP if (k.startswith(a[1:]) if a[0]=='.' else k==a)]
import shutil,collections
for e in('ss','pkl'):shutil.copy('/tmp/adv_%s_last.%s'%(src,e),'/tmp/adv_%s_last.%s'%(tag,e))
b=Bot(rom,None,tag);b.load('last');b.done={};b.att={};b.seen={};b.badstep=set();b.rt={};b.fail={};b.bad={};b.N=0
P_=bytes.fromhex('fbffffba')*8;T0=time.time();res={}
b.settle(20000,'A')
def tele(k,x,y):
    b.only=None
    for t in range(3):
        g,n=MP[k];b.script(bytes([0x39,g,n,0xff])+struct.pack('<2h',x,y)+b'\x27\x02');b.run(260)
        ok=b.settle()
        if NM.get(b.where())==k:return ok
    return ok and NM.get(b.where())==k
def spots(m):
    """人・看板・踏む所のとなりで、立てるマス"""
    b.snap();b.p0=b.pos();blk,ob,tg=b.prep(m,NM.get(b.where())==m.k)
    fr=lambda x,y:0<=x<m.w and 0<=y<m.h and not m.g[y*m.w+x]>>10&3 and (x,y) not in blk and (x,y) not in m.wt and m.beh(m.g[y*m.w+x]) not in WATER
    out=[]
    for (x,y),l in ob.items():
        for o in l:
            if b.tier(o)<9 and b.done.get(b.key(m,o),0)<1:
                c=[(x+dx*r,y+dy*r) for r in(1,2) for dx,dy in((0,1),(1,0),(-1,0),(0,-1)) if fr(x+dx*r,y+dy*r)]
                out.append((('o',o['i']),c))
    for (x,y),k in tg.items():
        out.append((('s',x,y),[(x+dx,y+dy) for dx,dy in((0,1),(1,0),(-1,0),(0,-1)) if fr(x+dx,y+dy) and (x+dx,y+dy) not in tg]))
    return out
def check(k):
    v=b.g.read(0x6010000,0x6000)
    if v.count(P_)>8:b.say('!! 絵が壊れた',k,b.pos());b.shot('bad_'+k);return True
for k in maps:
    if time.time()-T0>float(secs):b.say('時間切れ',k);break
    if not k.endswith('_hns'):continue
    try:m=getmap(MP[k])
    except Exception:b.say('マップがない',k);continue
    n0=b.N;tp=set();r0=[];t1=time.time()
    w=next((z[:2] for z in m.warp if 0<=z[0]<m.w and 0<=z[1]<m.h),None);nw=w is None;w=w or (m.w//2,m.h//2)
    if nw:
        F_=[(abs(x-m.w//2)+abs(y-m.h//2),x,y) for y in range(m.h) for x in range(m.w) if not m.g[y*m.w+x]>>10&3 and m.beh(m.g[y*m.w+x]) not in WATER and m.g[y*m.w+x]>>12==3]
        if F_:w=min(F_)[1:]
    b.g.save_state('/tmp/adv_%s_pre.ss'%tag)
    if not tele(k,*w):b.say('!! 入れない・終わらない',k,NM.get(b.where()),b.pos());b.shot('in_'+k);b.g.load_state('/tmp/adv_%s_pre.ss'%tag);continue
    b.run(20);b.shot('z_'+k);none=0;bat0=b.battled
    while time.time()-T0<float(secs) and time.time()-t1<240:
        if b.where()!=tuple(MP[k]):
            r0.append('外へ:%s'%NM.get(b.where()))
            if len(r0)>25 or not tele(k,*w):break
        b.only=tuple(MP[k]);r=b.step();b.only=None
        if check(k):break
        if r=='hang':b.say('!! 終わらない',k,b.pos(),hex(b.g.r32(0x3001950)));b.shot('hang_'+k);b.g.load_state('/tmp/adv_%s_pre.ss'%tag);break
        if r=='none' or r in('fail','moved','noreact','off') and none>6:
            none=0;b.bad.clear();b.fail.clear();S_=[(q,[c for c in cs if (q,c) not in tp]) for q,cs in spots(b.live() or m)];S_=[z for z in S_ if z[1]]
            if not S_:break
            q,cs=S_[0];tp.add((q,cs[0]));tele(k,*cs[0])
        elif r in('fail','moved','noreact','off'):none+=1
    rest=[q for q,cs in spots(b.live() or m)] if b.where()==tuple(MP[k]) else '?'
    b.say('== ',k,'した数',b.N-n0,'戦闘',b.battled-bat0,'テレポート',len(tp),'残り',rest,collections.Counter(r0).most_common(3))
    b.settle();b.save('last')
b.say('終わり',round(time.time()-T0))
