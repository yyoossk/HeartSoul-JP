# 新しいゲームから歩いて順に進める自動プレイ: adv.py rom はじめのセーブ 名前 [目標の数]
import sys,struct,json,os,time,heapq,random,re,pickle;sys.path.insert(0,'/home/claude/w/tools')
import ev
from ev import u,h,OK,G,T
from lib import M
from boss import give,H
import sd
sd.SZ['trainerbattle']=[1,1,2,4,4,4,1,2,4,4,4,4,4,1]
MP=json.load(open('/home/claude/w/maps.json'));NM={tuple(v):k for k,v in MP.items()}
DV={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)};DN=['DOWN','UP','LEFT','RIGHT'];OPP={'UP':'DOWN','DOWN':'UP','LEFT':'RIGHT','RIGHT':'LEFT'}
WATER={16,17,18,19,20,21,24,26,42,44,45,109,241}
ARROW={98:'RIGHT',99:'LEFT',100:'UP',101:'DOWN',109:'DOWN',110:'DOWN',235:'RIGHT',236:'LEFT',237:'RIGHT',238:'LEFT',241:'UP'}
AUTO={96,97,105,106,107,13,14,102,103,104,41,108,140,141,28,15}
JUMP={56:'RIGHT',57:'LEFT',58:'UP',59:'DOWN'}
NOENT={48:'LEFT',49:'RIGHT',50:'DOWN',51:'UP'} # その方向へ進んで入れない（東が壁→西へ進むと当たる）
IMP={48:'E',49:'W',50:'N',51:'S',52:'NE',53:'NW',54:'SE',55:'SW',192:'NS',193:'EW',215:'N',216:'N'}
SIDE={'UP':('N','S'),'DOWN':('S','N'),'LEFT':('W','E'),'RIGHT':('E','W')}
PUSH={64:'RIGHT',65:'LEFT',66:'UP',67:'DOWN',68:'RIGHT',69:'LEFT',70:'UP',71:'DOWN',80:'RIGHT',81:'LEFT',82:'UP',83:'DOWN',84:'RIGHT',85:'LEFT',86:'UP',87:'DOWN'}
def scr_info(a,_c={}):
    """スクリプトが読むフラグ・変数と、進行に関わるか"""
    if a in _c:return _c[a]
    st=[a&0x1ffffff];seen=set();rd=set();wr=set();ops=set()
    while st and len(seen)<80:
        x=st.pop()
        if x in seen:continue
        seen.add(x)
        try:L=sd.dis(M,x,150)
        except Exception:continue
        for l in L:
            q=l.split();op=q[1];ops.add(op);v=[int(z,16) for z in q[2:] if re.fullmatch('[0-9a-f]+',z)]
            if op=='call_std' and v and v[0]==5:YN[a]=YN.get(a,0)+1
            if op=='checkflag' and v:rd.add(v[0])
            if op=='trainerbattle' and len(v)>5:
                rd.add(0x500+v[2])
                if OK(v[5]):st.append(v[5]&0x1ffffff)
            if op=='checkitem' and v and 0<v[0]<0x600:rd.add(0x10000+v[0])
            if op=='compare_var_to_value' and v and 0x4000<=v[0]<0x8000:rd.add(v[0])
            if op in('setflag','clearflag') and v and 0x20<=v[0]<0x4000:wr.add((op,v[0]))
            if op in('setvar','addvar') and v and 0x4010<=v[0]<0x8000:wr.add((op,v[0],v[1] if len(v)>1 else 0))
            if op in('goto','call') and v and OK(v[0]):st.append(v[0]&0x1ffffff)
            if op in('goto_if','call_if') and len(v)>1 and OK(v[1]):st.append(v[1]&0x1ffffff)
    _c[a]=(tuple(sorted(rd)),wr,ops);return _c[a]
YN={}
OBST={0x4327f3:0x881,0x4328e3:0x880,0x432f78:0x886}
SKIP={0x3cc1e6,0x3cc1dd,0x43458c,0x399291,0x4b7845,0x4c2a85,0x4c2e8b,0x432cd2,0x471788,0x471158,0x471762,0x49fa39,0x4c4560}
class Map:
    C={}
    def __init__(m,k):
        m.k=k;g,n=MP[k];m.id=(g,n);hd=u((u(G+4*g)&0x1ffffff)+4*n)&0x1ffffff;l=u(hd)&0x1ffffff
        m.w,m.h=u(l),u(l+4);p=u(l+12)&0x1ffffff;m.ver=M[l+24]
        m.g=list(struct.unpack_from('<%dH'%(m.w*m.h),M,p));ts=[u(l+16)&0x1ffffff,u(l+20)&0x1ffffff]
        m.at=[(u(t+16)&0x1ffffff) if t else 0 for t in ts];m.np=512 if m.ver==0 else 640
        m.type=M[hd+23]
        e=u(hd+4);m.obj=[];m.warp=[];m.step=[];m.sign=[]
        if OK(e):
            e&=0x1ffffff;a=u(e+4)&0x1ffffff
            for i in range(M[e]):
                q=a+24*i;m.obj.append(dict(i=i,lid=M[q],gfx=h(q+1) if 0 else h(q+1),x=struct.unpack_from('<h',M,q+4)[0],y=struct.unpack_from('<h',M,q+6)[0],mv=M[q+9],tr=h(q+12),s=u(q+16),fl=h(q+20)))
            a=u(e+8)&0x1ffffff
            for i in range(M[e+1]):
                q=a+8*i;m.warp.append((h(q),h(q+2),M[q+5],(M[q+7],M[q+6])))
            a=u(e+12)&0x1ffffff
            for i in range(M[e+2]):
                q=a+16*i;m.step.append(dict(i=i,x=h(q),y=h(q+2),v=h(q+6),c=h(q+8),s=u(q+12)))
            a=u(e+16)&0x1ffffff
            for i in range(M[e+3]):
                q=a+12*i;m.sign.append(dict(i=i,x=h(q),y=h(q+2),k=M[q+5],s=u(q+8)))
        c=u(hd+12);m.con=[]
        if OK(c):
            c&=0x1ffffff;p=u(c+4)&0x1ffffff
            for i in range(u(c)):
                q=p+12*i;m.con.append((M[q],struct.unpack_from('<i',M,q+4)[0],(M[q+8],M[q+9])))
        m.wt={(x,y):(w,d) for x,y,w,d in m.warp}
        m.frame=[];q=u(hd+8)
        if OK(q):
            q&=0x1ffffff
            for i in range(12):
                t=M[q+5*i]
                if t==0:break
                a=u(q+5*i+1)
                if t==2 and OK(a):
                    a&=0x1ffffff
                    for j in range(20):
                        if h(a+8*j)==0:break
                        m.frame.append((h(a+8*j),h(a+8*j+2),u(a+8*j+4)))
        m.block=set()
    def beh(m,v):
        i=v&0x3ff;a,o=(m.at[0],i) if i<m.np else (m.at[1],i-m.np)
        return (u(a+4*o)&0x1ff if m.ver==1 else M[a+2*o]) if a else 0
def getmap(id):
    k=NM.get(tuple(id))
    if not k:
        try:
            gp=u(G+4*id[0]);hd=u((gp&0x1ffffff)+4*id[1]);l=u(hd&0x1ffffff) if OK(hd) else 0
            if not(OK(gp) and OK(hd) and OK(l) and 0<u(l&0x1ffffff)<400 and 0<u((l&0x1ffffff)+4)<400):return None
        except Exception:return None
        k='M%d_%d'%tuple(id);NM[tuple(id)]=k;MP[k]=list(id)
    if k not in Map.C:Map.C[k]=Map(k)
    return Map.C[k]
class Bot:
    def __init__(b,rom,st,tag):
        b.rom,b.tag=rom,tag;b.t=T(rom,'adv'+tag) if 0 else None
        from walk import W
        b.s=W('/home/claude/w/out/%s.gba'%rom,'adv'+tag,st);b.g=b.s.g;b.fr=0;b.done={};b.bad={};b.badstep=set();b.log=open('/tmp/adv_%s.log'%tag,'a')
        b.anom=[];b.injected=False;b.fail={};b.lastmap=None;b.fall=0;b.steps=0;b.bat=0;b.dyn=None
        b.cut=b.surf=False;b.battled=0;b.att={};b.tele={};b.obst=set();b.norock=set();b.grids={};b.rt={};b.seen={};b.badn={}
    def say(b,*a):
        s=' '.join(map(str,a));print(s,flush=True);b.log.write(s+'\n');b.log.flush()
    def run(b,n):b.g.run(n);b.fr+=n
    def press(b,k,n=8):b.g.hold(k);b.run(3);b.g.hold('none');b.run(n)
    def sb(b):return b.g.r32(0x3003610)
    def snap(b):b.F=b.g.read(b.sb()+0x198c,0x130);b.V=b.g.read(b.sb()+0x1abc,0x200);b.items=set(struct.unpack('<%dH'%0x300,b.g.read(b.sb()+0x600,0x600))[::2]);b.surf=bool(b.F[0x883>>3]>>3&1)
    def flag(b,f):return b.F[f>>3]>>(f&7)&1 if f<0x980 else 0
    def var(b,v):return struct.unpack_from('<H',b.V,2*(v-0x4000))[0] if 0x4000<=v<0x4100 else 0
    def isbad(b,*k):return k in b.bad and b.fr-b.bad[k]<4000*4**b.badn.get(k,1)/4
    def rdv(b,v):return b.flag(v) if v<0x4000 else b.var(v) if v<0x10000 else int(v-0x10000 in b.items)
    def where(b):p=b.sb();return (b.g.r8(p+8),b.g.r8(p+9))
    def pos(b):return b.s.pos()
    def busy(b):g=b.g;return g.r8(0x3000ab2)!=2 or g.r8(0x3000ab3)!=0 or g.r8(0x201fdb4)!=0 or g.r8(0x20012D8+0xF)>127
    def script(b,by):
        g=b.g;p='/tmp/advs_%s.bin'%b.tag;open(p,'wb').write(by);g.cmd('poke','203F900',p);T.start(type('x',(),{'g':g})(),0x203F900)
    def shot(b,n):
        os.makedirs('/home/claude/w/sh/adv',exist_ok=True);b.g.run(1);b.g.shot('/home/claude/w/sh/adv/%s_%s.png'%(b.tag,n))
    def settle(b,lim=9000,key='A'):
        """動いているイベント・戦闘を終わらせる。終わらなければ False"""
        g=b.g;calm=0;f0=b.fr;k=0;same=0
        while calm<3:
            if not b.busy():
                b.run(6);calm+=1;continue
            calm=0;k+=1;z=g.r8(0x201fdb4)
            if z:
                if not b.bat:b.bat=1;b.battled+=1;lim+=20000
                if g.r16(0x2000530+0x56)>1:g.w16(0x2000530+0x56,1)
                m=g.r16(0x20002d8+0x58)
                if m:g.w16(0x20002d8+0x56,m)
            v=g.r8(0x200416e)
            if 0<v<5:g.w8(0x200416e,5)
            kk=random.choice('AB') if key=='R' else random.choice(['A','A','DOWN']) if key=='M' else key
            if z and k%9==0:kk='B'
            if not z and 80<k<=150 and k%3==0:kk='UP'
            if not z and k>150 and k%4:kk='B'
            if not z and k>220 and k%7==0:kk='START'
            if not z and k>150 and k%10 in(4,5):kk='UP' if k%10==4 else 'A'
            b.press(kk,9)
            if b.fr-f0>lim:return False
        b.bat=0;return True
    def party(b):return [b.g.r32(0x20002d8+100*i) for i in range(6)]
    def live(b):
        """いまのマップの当たり判定と人の位置"""
        w,h_,p=struct.unpack('<3I',b.g.read(0x3003f70,12));id=b.where();m=getmap(id)
        if not m or w!=m.w+15:return m
        a=b.g.read(p,2*w*h_);
        m.lg=[struct.unpack_from('<%dH'%m.w,a,2*((y+7)*w+7)) for y in range(m.h)]
        m.g=[v for r in m.lg for v in r];b.grids[m.k]=m.g
        o={}
        for q in range(1,16):
            d=b.g.read(0x20009a8+0x24*q,0x24)
            if d[0]&1 and d[8] not in(0xfe,0xff) and (d[10],d[9])==id or (d[0]&1 and d[8] not in(0xfe,0xff) and (d[9],d[10])==id):
                o[d[8]]=(struct.unpack_from('<h',d,16)[0]-7,struct.unpack_from('<h',d,18)[0]-7)
        m.live=o;return m
    def objs(b,m,cur):
        r=[]
        for o in m.obj:
            if o['fl'] and b.flag(o['fl']):continue
            x,y=o['x'],o['y']
            if cur and o['lid'] in getattr(m,'live',{}):x,y=m.live[o['lid']]
            elif cur and abs(x-b.p0[0])<=6 and abs(y-b.p0[1])<=4:continue
            r.append((o,x,y))
        return r
    def key(b,m,o):
        rd=scr_info(o['s'])[0];return (m.k,o['i'],o['s'],tuple(b.rdv(v) for v in rd))
    def prep(b,m,cur):
        """そのマップの、ふさがっているマスと目的のマス"""
        blk=set(m.block);ob={}
        for o,x,y in b.objs(m,cur):
            q_=o['s']&0x1ffffff
            if q_ in OBST and b.flag(OBST[q_]):b.obst.add((m.id,x,y));continue
            blk.add((x,y))
            if o['s']&0x1ffffff==0x432cd2:b.rock.add((m.id,x,y))
            if OK(o['s']) and o['mv'] not in(0x4c,):ob.setdefault((x,y),[]).append(o)
        for g in m.sign:
            if g['k']<5 and OK(g['s']):
                rd,wr,ops=scr_info(g['s'])
                if wr or 'setmetatile' in ops:ob.setdefault((g['x'],g['y']),[]).append(dict(i=1000+g['i'],lid=-1,s=g['s'],fl=0,tr=0,mv=0,x=g['x'],y=g['y']))
        tg={}
        for s in m.step:
            if s['v'] and b.var(s['v'])==s['c'] and OK(s['s']):
                kk=(m.k,'s',s['s'],s['v'],s['c'],tuple(b.rdv(v) for v in scr_info(s['s'])[0]))
                if kk in b.badstep:blk.add((s['x'],s['y']))
                elif b.done.get(kk,0)<1:tg[(s['x'],s['y'])]=kk
        return blk,ob,tg
    def tier(b,o):
        rd,wr,ops=scr_info(o['s'])
        if o['s']&0x1ffffff in SKIP:return 9
        if 'pokemart' in ops and not wr:return 9
        if any(w[0]=='setvar' and w[1]>=0x4048 or w[0]=='setflag' and 0x880<=w[1]<0x890 for w in wr):return 0
        if wr or 'trainerbattle' in ops or ops&{'giveitem','additem','finditem','givemon','giveegg','callstd'} and ops&{'additem','givemon','giveegg','giveitem'}:return 1
        return 2
    def search(b,want,maxn=400000,goal=None):
        b.snap();b.rock=set();b.obst=set();id=b.where();m=b.live();b.p0=p=b.pos();P={}
        if not m:return None
        v0=m.g[p[1]*m.w+p[0]] if 0<=p[0]<m.w and 0<=p[1]<m.h else 0x3000
        ez=b.g.r8(0x20009a8+0xb)&15;s=(id,p[0],p[1],(ez if v0>>12==15 else v0>>12)+16);FR={};D={s:0};Q=[(0,0,s)];pr={s:None};cnt=0;n=0
        while Q:
            c,_,q=heapq.heappop(Q)
            if D.get(q,1e9)<c:continue
            n+=1
            if n>maxn:break
            mid,x,y,z=q;fresh=z<16;z&=15
            if getattr(b,'only',None) and mid!=b.only:continue
            m=getmap(mid)
            if mid not in P:P[mid]=b.prep(m,mid==id)
            blk,ob,tg=P[mid]
            if goal:
                if goal(mid,x,y):return b.path(pr,q),('goal',)
            else:
                if want==0 and mid!=id and mid not in FR:
                    FR[mid]=[f for f in m.frame if f[0]>=0x4048 and b.var(f[0])==f[1] and not b.done.get((mid,'f')+f)]
                if want==0 and mid!=id and FR[mid]:return b.path(pr,q),('frame',mid,x,y,(mid,'f')+FR[mid][0])
                if (x,y) in tg and fresh and want>=0 and (want!=0 or tg[(x,y)][3]>=0x4048):return b.path(pr,q),('step',mid,x,y,tg[(x,y)])
                for d,(dx,dy) in DV.items():
                    for r in(1,2):
                        a=(x+dx*r,y+dy*r)
                        if r==2:
                            e=(x+dx,y+dy)
                            if not(0<=e[0]<m.w and 0<=e[1]<m.h) or m.beh(m.g[e[1]*m.w+e[0]])!=128:break
                        for o in ob.get(a,()):
                            t=b.tier(o)
                            if t<=want:
                                kk=b.key(m,o)
                                if b.done.get(kk,0)<1 and b.done.get((kk,d),0)<1 and b.fail.get((m.k,o['i']),0)<4:return b.path(pr,q),('obj',mid,o,d,kk)
            if not 0<=y*m.w+x<len(m.g):continue   # マップの外
            v=m.g[y*m.w+x];bh=m.beh(v)
            if q!=s and pr[q][1][0]!='w' and (x,y) in m.wt and (bh in AUTO or v>>10&3):continue
            for d,(dx,dy) in DV.items():
                nx,ny=x+dx,y+dy;nm=m;nid=mid;cost=1
                if bh in ARROW and ARROW[bh]==d and (x,y) in m.wt:
                    e=b.dest(m,x,y)
                    if e:b.push(D,Q,pr,q,e,c+3,('w',d))
                    continue
                if not(0<=nx<m.w and 0<=ny<m.h):
                    e=b.cross(m,nx,ny,d)
                    if not e:continue
                    nid,nx,ny=e;nm=getmap(nid)
                    if nid not in P:P[nid]=b.prep(nm,nid==id)
                nb=P[nid][0]
                t=nm.g[ny*nm.w+nx];tb=nm.beh(t);col=t>>10&3;el=t>>12
                a_,b_=SIDE[d]
                if a_ in IMP.get(bh,'') or b_ in IMP.get(tb,''):continue
                if tb in JUMP:
                    if JUMP[tb]!=d:continue
                    jx,jy=nx+dx,ny+dy
                    if not(0<=jx<nm.w and 0<=jy<nm.h) or (jx,jy) in nb:continue
                    e=nm.g[jy*nm.w+jx]
                    b.push(D,Q,pr,q,(nid,jx,jy,e>>12),c+2,('m',d));continue
                if 73<=bh<=78 or 73<=tb<=78:
                    # よこ向きの階段
                    R,L=(73,77),(74,78);RA,LA=(73,75,77),(74,76,78)
                    if tb==76 and d=='RIGHT' or tb==75 and d=='LEFT' or tb==77 and d in('RIGHT','DOWN') or tb==78 and d in('LEFT','DOWN') or bh in(75,76) and d=='UP' or bh not in(75,76) and d=='DOWN' and tb in(75,76) or bh not in(77,78) and d=='UP' and tb in(77,78):continue
                    dy_=None
                    if d in('LEFT','RIGHT') and tb not in WATER:
                        if tb in L:
                            if not(d=='LEFT' and bh!=tb):dy_=-1 if d=='RIGHT' else 1
                        elif tb in R:
                            if not(d=='RIGHT' and bh!=tb):dy_=1 if d=='RIGHT' else -1
                        elif bh in LA:
                            if d=='LEFT':dy_=1
                        elif bh in RA:
                            if d=='RIGHT':dy_=1
                    if dy_ is not None:
                        ny+=dy_
                        if not(0<=ny<nm.h) or (nx,ny) in nb:continue
                        if b.isbad(nid,nx,ny,d):continue
                        e=nm.g[ny*nm.w+nx]>>12;b.push(D,Q,pr,q,(nid,nx,ny,z if e==15 else e),c+1,('m',d));continue
                if (nx,ny) in nb:
                    # かいりきの岩: 先のマスがあいていれば押して進む
                    if (nid,nx,ny) not in b.rock or (nid,nx,ny,d) in b.norock or not b.flag(0x882):continue
                    ax,ay=nx+dx,ny+dy
                    if not(0<=ax<nm.w and 0<=ay<nm.h) or (ax,ay) in nb or nm.g[ay*nm.w+ax]>>10&3 or (ax,ay) in nm.wt:continue
                    cost=6
                if (nid,nx,ny) in b.tele and not(col) and any(st['x']==nx and st['y']==ny and b.var(st['v'])==st['c'] for st in nm.step):
                    b.push(D,Q,pr,q,b.tele[(nid,nx,ny)],c+15,('t',d));continue
                if (nx,ny) in nm.wt and tb in AUTO:
                    if col and d!='UP':continue
                    e=b.dest(nm,nx,ny)
                    if e:b.push(D,Q,pr,q,e,c+3,('w',d))
                    if col or not e:continue
                    continue
                if col:continue
                w0,w1=bh in WATER or v>>12==1,tb in WATER or el==1
                if w1 and not w0:
                    if not b.surf or z!=3:continue
                    cost=8;nz=el
                elif w0 and not w1:nz=el;cost=3
                else:
                    if el not in(0,15) and z!=0 and el!=z:continue
                    nz=z if el==15 else el
                if tb==19:
                    if not b.surf or not b.flag(0x887) and d!='DOWN':continue
                    cost=8
                if b.isbad(nid,nx,ny,d):continue
                if tb in(32,) or tb in PUSH:
                    # すべる
                    X,Y,dd=nx,ny,d;hop=0
                    while hop<60:
                        tb2=nm.beh(nm.g[Y*nm.w+X])
                        if tb2 in PUSH:dd=PUSH[tb2]
                        elif tb2!=32:break
                        XX,YY=X+DV[dd][0],Y+DV[dd][1]
                        if not(0<=XX<nm.w and 0<=YY<nm.h) or nm.g[YY*nm.w+XX]>>10&3 or (XX,YY) in nb:break
                        X,Y=XX,YY;hop+=1
                    nx,ny=X,Y
                if (nid,nx,ny) in b.obst:cost+=12
                if 2<=tb<=3:cost+=1
                b.push(D,Q,pr,q,(nid,nx,ny,nz),c+cost,('m',d))
        b.reach={k[0] for k in D};b.D=D;return None
    def push(b,D,Q,pr,q,e,c,act):
        if c<D.get(e,1e9):
            D[e]=c;pr[e]=(q,act);b.n=getattr(b,'n',0)+1;heapq.heappush(Q,(c,b.n,e))
    def dest(b,m,x,y):
        w,d=m.wt[(x,y)];t=getmap(d)
        if d[0]==0x7f or not t:
            if b.dyn:return b.dyn+(0,)
            return None
        if w>=len(t.warp):return None
        X,Y=t.warp[w][:2]
        if not(0<=X<t.w and 0<=Y<t.h):return None
        if t.id==(22,32) and Y==1:Y=3
        v=t.g[Y*t.w+X]
        if v>>10&3 and Y+1<t.h:Y+=1;v=t.g[Y*t.w+X]
        return (d,X,Y,v>>12)
    def cross(b,m,x,y,d):
        code={'DOWN':1,'UP':2,'LEFT':3,'RIGHT':4}[d]
        for c,off,id in m.con:
            if c!=code:continue
            t=getmap(id)
            if not t:continue
            X,Y=(x-off,0 if d=='DOWN' else t.h-1) if code<3 else (t.w-1 if d=='LEFT' else 0,y-off)
            if 0<=X<t.w and 0<=Y<t.h:return id,X,Y
    def path(b,pr,q):
        r=[]
        while pr[q]:
            p,a=pr[q];r.append((a,q));q=p
        return r[::-1]
    def move(b,d,fast=True):
        """1歩。動いたら True"""
        g=b.g;p=b.pos();w=b.where();g.hold(d+('+B' if fast else ''))
        for i in range(16):
            b.run(2)
            if b.pos()!=p or b.where()!=w or b.busy():break
        g.hold('none');b.steps+=1;return b.pos()!=p or b.where()!=w
    def soko(b,goal):
        """いまのマップで岩を押して goal(マス) まで行く手順"""
        from collections import deque
        b.snap();b.rock=set();b.obst=set();m=b.live();b.p0=p=b.pos();blk,ob,tg=b.prep(m,True)
        R=frozenset((x,y) for i,x,y in b.rock if i==m.id);blk=blk-R
        def free(x,y):return 0<=x<m.w and 0<=y<m.h and not m.g[y*m.w+x]>>10&3 and (x,y) not in blk and m.beh(m.g[y*m.w+x]) not in JUMP
        z0=b.g.r8(0x20009a8+0xb)&15;s=(p+(z0,),R);pr={s:None};Q=deque([s])
        while Q and len(pr)<900000:
            q=Q.popleft();(x,y,z),r=q
            if (x,y)==goal:
                L=[]
                while pr[q]:q,d=pr[q];L.append(d)
                return L[::-1]
            for d,(dx,dy) in DV.items():
                n=(x+dx,y+dy);r2=r
                if not free(*n) or n in m.wt and n!=goal:continue
                e0,e1=z,m.g[n[1]*m.w+n[0]]>>12
                if e0 and e1 and e0!=e1 and 15 not in(e0,e1):continue
                if m.beh(m.g[n[1]*m.w+n[0]]) in WATER:continue
                if n in r:
                    a=(n[0]+dx,n[1]+dy)
                    if not free(*a) or a in r or a in m.wt:continue
                    r2=r-{n}|{a}
                t=(n+(z if e1==15 else e1,),r2)
                if t not in pr:pr[t]=(q,d);Q.append(t)
        return None
    def dosoko(b,L):
        for d in L:
            z=b.sb()+0x198c+(0x864>>3);b.g.w8(z,b.g.r8(z)|1<<(0x864&7))
            p=b.pos();t=(p[0]+DV[d][0],p[1]+DV[d][1])
            for k in range(10):
                if b.pos()==t:break
                if b.busy():
                    w=b.where();f=b.bat
                    if not b.settle():return 'hang'
                    if b.pos()!=t and b.pos()!=p:return 'event'
                    continue
                b.g.hold(d)
                for i in range(20):
                    b.run(2)
                    if b.pos()!=p:break
                b.g.hold('none');b.run(16)
                if b.pos()==p and k>0:
                    m=b.live()
                    if any(l>=200 and a==t for l,a in m.live.items()):
                        b.face(d);b.press('A',20)
                        if b.busy():b.settle()
            if b.pos()!=t:b.say('  岩で止まった',b.pos(),d);return 'fail'
        return 'event'
    def walk(b,path):
        w=b.where();q0=None
        for i,((kind,d),q) in enumerate(path):
            if q[:3] in b.rock and kind=='m':
                if q[0]==w:
                    e=[z for (k,_),z in path if z[0]==w and k=='m'][-1] if all(z[0]==w for _,z in path[:i+1]) else q
                    for j in range(i,len(path)):
                        if path[j][1][0]!=w or path[j][0][0]!='m':break
                        e=path[j][1]
                    L=b.soko(e[1:3]);b.say('  岩の手順',NM.get(w),b.pos(),e[1:3],L and ''.join(x[0] for x in L))
                    if L is None:
                        b.norock.add((q[0],q[1],q[2],d))
                        b.bad[(q[0],q[1],q[2],d)]=b.fr+90000;return 'fail'
                    return b.dosoko(L)
                path=path[:i];
                while path and path[-1][1][0]!=q[0]:path=path[:-1]
                j=next(j for j,z in enumerate(path) if z[1][0]==q[0] and all(y[1][0]==q[0] for y in path[j:]))
                path=path[:j+1];r=b.walk0(path);return 'event' if r=='ok' else r
        return b.walk0(path)
    def walk0(b,path):
        """道のりどおりに歩く。結果: ok / event / fail"""
        for (kind,d),q in path:
            id,x,y,_=q
            for tr in range(4):
                if b.busy():
                    b.evp=(b.where(),)+b.pos()
                    if not b.settle():return 'hang'
                    return 'event'
                b.g.w16(b.sb()+0x1abc+2*0x21,200)
                if kind=='m' and q[:3] in b.obst and tr<3:
                    b.face(d);b.press('A',20)
                    if b.busy():
                        if not b.settle():return 'hang'
                        b.run(20)
                    if b.pos()==(x,y):break
                # 水に入る・たきをのぼる
                w0=b.where();m=getmap(w0);px,py=b.pos()
                if kind=='m' and b.surf:
                    nx,ny=px+DV[d][0],py+DV[d][1]
                    if 0<=nx<m.w and 0<=ny<m.h and 0<=px<m.w and 0<=py<m.h:
                        a,c=m.beh(m.g[py*m.w+px]),m.beh(m.g[ny*m.w+nx])
                        if c in WATER and a not in WATER or c==19 and d=='UP':
                            b.face(d);b.press('A',20)
                            if b.busy():b.settle();b.run(30)
                b.move(d)
                if kind=='t':
                    b.run(20)
                    if not b.settle():return 'hang'
                    b.run(20);b.settle()
                    if (b.where(),)+b.pos()==(id,x,y):break
                    if b.pos()!=(px,py):return 'off'
                    continue
                if kind=='w':
                    for i in range(40):
                        b.run(6)
                        if b.where()==id and b.where()!=w0:break
                        if b.where()!=w0 or abs(b.pos()[0]-px)+abs(b.pos()[1]-py)>2:break
                    for i in range(60):
                        if not b.busy():break
                        b.run(6)
                        if i==40:b.settle()
                    b.run(24)
                    if w0==b.where()==id and abs(b.pos()[0]-px)+abs(b.pos()[1]-py)>2:break
                    if w0!=b.where():
                        if getmap(w0) and getmap(w0).type in(1,2,3,6):b.dyn=(w0,px,py)
                        break
                    if tr==3:b.bad[(w0,px,py,d)]=b.fr;b.blockwarp(w0,px,py,d);b.say('  ワープ不可',NM.get(w0),(px,py),d,NM.get(id),x,y,'→',b.pos());return 'fail'
                    continue
                if abs(x-px)+abs(y-py)>2 and b.where()==id:
                    lp=None;c=0
                    for i in range(120):
                        if b.pos()==lp:c+=1
                        else:c=0;lp=b.pos()
                        if c>5 or b.where()!=id:break
                        b.run(4)
                for i in range(12):
                    if b.pos()==(x,y) and b.where()==id:break
                    if b.busy():break
                    b.run(3)
                if b.pos()==(x,y) and b.where()==id:break
                if b.busy():
                    b.evp=(b.where(),)+b.pos()
                    if not b.settle():return 'hang'
                    return 'event'
                if b.pos()!=(px,py):return 'off'
                m=b.live();a=(px+DV[d][0],py+DV[d][1])
                if m and any(l>=200 and p==a for l,p in m.live.items()):
                    b.face(d);b.press('A',20)
                    if b.busy():
                        if not b.settle():return 'hang'
                    else:b.run(60)
                elif tr:b.run(40)
            else:
                b.bad[(id,x,y,d)]=b.fr;b.badn[(id,x,y,d)]=b.badn.get((id,x,y,d),0)+1;b.say('  進めない',NM.get(b.where()),b.pos(),kind,d,NM.get(id),x,y);return 'fail'
        b.run(8);b.evp=(b.where(),)+b.pos()
        if b.busy():
            if not b.settle():return 'hang'
            return 'event'
        return 'ok'
    def blockwarp(b,id,x,y,d):
        m=getmap(id);a=(x+DV[d][0],y+DV[d][1])
        for q in((x,y),a):
            if q in m.wt:m.block.add(q)
    def face(b,d):b.g.hold(d);b.run(2);b.g.hold('none');b.run(14)
    def inject(b):
        """手持ちを最強にする（はじめの1匹をもらった後）"""
        P=[(249,100,None,[177,94,58,85]),(150,100,None,[15,57,70,127]),(143,100,None,[148,249,250,29])]
        b.script(b''.join(give(*p) for p in P)+b'\x02');b.run(60);b.settle();g=b.g
        a=g.read(0x20002d8,600);n=sum(1 for i in range(6) if a[100*i:100*i+4]!=b'\0'*4)
        # 先頭をルギアにする
        i=next(i for i in range(n) if i and g.r8(0x20002d8+100*i+0x54)==100)
        L=[a[100*k:100*k+100] for k in range(6)];L[0],L[i]=L[i],L[0]
        open('/tmp/advp_%s.bin'%b.tag,'wb').write(b''.join(L));g.cmd('poke','20002D8','/tmp/advp_%s.bin'%b.tag);b.injected=True;b.say('手持ち',n)
    def diff(b,F,V):
        b.snap();f=[('+' if b.F[i>>3]>>(i&7)&1 else '-')+hex(i) for i in range(0x20,len(F)*8) if i!=0x864 and (F[i>>3]^b.F[i>>3])>>(i&7)&1]
        v=[(hex(0x4000+i//2),struct.unpack_from('<H',V,i)[0],struct.unpack_from('<H',b.V,i)[0]) for i in range(0x20,0x1e0,2) if V[i:i+2]!=b.V[i:i+2] and i not in(0x42,0x54,0x56,0x142)]
        return f,v
    def save(b,n):
        b.g.save_state('/tmp/adv_%s_%s.ss'%(b.tag,n))
        pickle.dump(dict(grids=b.grids,norock=b.norock,seen=b.seen,badn=b.badn,rt=b.rt,tele=b.tele,att=b.att,done=b.done,bad=b.bad,badstep=b.badstep,fail=b.fail,dyn=b.dyn,injected=b.injected,fr=b.fr,surf=b.surf,battled=b.battled,n=b.N,blk={k:m.block for k,m in Map.C.items()}),open('/tmp/adv_%s_%s.pkl'%(b.tag,n),'wb'))
    def load(b,n):
        b.g.load_state('/tmp/adv_%s_%s.ss'%(b.tag,n));d=pickle.load(open('/tmp/adv_%s_%s.pkl'%(b.tag,n),'rb'));b.N=d.pop('n')
        for k,v in d.pop('blk').items():(getmap(MP[k]) if k in MP else getmap(tuple(map(int,k[1:].split('_'))))).block=v
        b.__dict__.update(d)
        for k,v in b.grids.items():
            m=getmap(MP[k]) if k in MP else getmap(tuple(map(int,k[1:].split('_'))))
            if len(v)==len(m.g):m.g=v
    def step(b):
        """目標を1つえらんで、やる"""
        if not b.settle():
            b.shot('slow%d'%b.N)
            if b.settle(9000,'M'):b.say('（選択肢をためして抜けた）',NM.get(b.where()));return 'event'
            for q in ('A*1 w60 A*1 w100 A*1 w30 RIGHT*1 w20 A*1 w30 A*1 w40 DOWN*1 w10 A*1 w30 A*1 w30 START*1 w20 A*1 w200','B*30','START B*10','DOWN A B*20'):
                for z in q.split():
                    if z[0]=='w':b.run(int(z[1:]));continue
                    c,_,n=z.partition('*')
                    for _i in range(int(n or 1)):b.press(c,16)
                if b.settle(3000,'B'):break
            else:return 'hang'
            b.say('（Bで抜けた）',NM.get(b.where()))
        r=None
        for want in(0,1,2):
            r=b.search(want)
            if r:break
        if not r:return 'none'
        path,t=r;F,V=b.F,b.V;b.evp=None
        kk=t[4];b.att[kk]=b.att.get(kk,0)+1
        if b.att[kk]>8:
            b.done[kk]=1;b.say('ABANDON',kk)
            if t[0]=='step':b.badstep.add(kk)
            return 'abandon'
        w=b.walk(path)
        z_=(kk,b.where(),b.pos(),w);b.seen[z_]=b.seen.get(z_,0)+1
        if b.seen[z_]<2 and b.att[kk]<16:b.att[kk]-=1
        nm=NM.get(b.where())
        if w=='hang':return 'hang'
        if w=='ok' and t[0]=='obj':
            _,mid,o,d,kk=t;m=b.live();b.p0=b.pos();p=b.pos();q=(p[0]+DV[d][0],p[1]+DV[d][1]);q2=(p[0]+2*DV[d][0],p[1]+2*DV[d][1])
            at={o_['lid']:(x,y) for o_,x,y in b.objs(m,True)}.get(o['lid']) if o['i']<1000 else (o['x'],o['y'])
            if at not in(q,q2):
                b.fail[(m.k,o['i'])]=b.fail.get((m.k,o['i']),0)+(1 if o['mv'] in(0,1,7,8,9,10) or at is None else .34);return 'moved'
            b.face(d);b.press('A',12)
            if not b.busy():b.press('A',20)
            if b.busy():
                b.done[kk]=1;rt=b.rt.get(kk,0)
                if not b.settle(key='R' if rt else 'A') and not b.settle(9000,'M'):return 'hang'
                f_,v_=b.diff(F,V)
                if not f_ and not v_ and YN.get(o['s'],0)>=2 and scr_info(o['s'])[1] and rt<400:b.rt[kk]=rt+1;b.done.pop(kk);b.att[kk]=0;return 'quiz'
                if [x for x in f_ if 0x500<=int(x[1:],16)<0x860] and scr_info(o['s'])[1]:b.done.pop(kk,None)
                elif [x for x in f_ if int(x[1:],16)<0x100] and not o['tr']:b.done.pop(kk);b.done[(kk,d)]=1 # 向きを変えてもう一度
            else:b.fail[(m.k,o['i'])]=b.fail.get((m.k,o['i']),0)+1;return 'noreact'
        elif t[0]=='frame':
            b.run(30);b.settle();b.snap()
            if b.where()==t[1] or b.var(t[4][2])!=t[4][3]:b.done[kk]=1
        elif t[0]=='step':
            kk=t[4];b.run(4);b.settle();b.snap()
            if getattr(b,'evp',None)!=(t[1],t[2],t[3]):return w if w!='ok' else 'moved'
            b.done[kk]=1
            if b.var(kk[3])==kk[4] and (b.where()!=t[1] or abs(b.pos()[0]-t[2])+abs(b.pos()[1]-t[3])>3):
                P_=b.pos();mm=getmap(b.where());b.tele[(t[1],t[2],t[3])]=(b.where(),P_[0],P_[1],(mm.g[P_[1]*mm.w+P_[0]]>>12)+16)
            elif b.var(kk[3])==kk[4]:
                b.badstep.add(kk);b.done.pop(kk)
        f,v=b.diff(F,V)
        b.N+=1
        b.say(b.N,b.fr,NM.get(b.where()),b.pos(),t[0],t[1] and NM.get(t[1]),(t[2]['i'],hex(t[2]['s'])) if t[0]=='obj' else hex(t[4][2]) if t[0]=='step' else 'frame',w,'F',f[:10],'V',v[:8])
        if (f or v) and b.N%5==0:b.shot(b.N)
        return w
if __name__=='__main__':
    m_=Map.C.setdefault('MahoganyTown_Shop_hns',Map('MahoganyTown_Shop_hns'));m_.g[4*m_.w+8]=0x28d|0x3000
    rom,st,tag=sys.argv[1:4];lim=int(sys.argv[4]) if len(sys.argv)>4 else 50;tm=float(sys.argv[5]) if len(sys.argv)>5 else 500
    b=Bot(rom,st if st!='-' else None,tag);b.N=0
    if st=='-':b.load('last')
    t0=time.time();none=0;st_=0;k=0
    while b.N<lim and time.time()-t0<tm:
        k+=1;r=b.step()
        if not b.injected and b.party()[0]:b.settle();b.inject()
        if r=='none':
            nn=globals().get('nn',0)+1;globals()['nn']=nn
            if nn<4:b.bad.clear();b.fail.clear();b.run(200);b.settle();continue
        else:globals()['nn']=0
        if r in('hang','none'):
            b.shot(r+str(b.N));b.say('**',r,NM.get(b.where()),b.pos(),hex(b.g.r32(0x3001950)));break
        if b.N%40==0 and b.N!=globals().get('ls'):globals()['ls']=b.N;b.save('auto%d'%(b.N//40%4))
        st_=st_+1 if r in('fail','off','moved','noreact') else 0
        if st_>25:b.say('** stuck',r,NM.get(b.where()),b.pos());b.shot('stuck%d'%b.N);break
    b.save('last');b.say('終わり',b.N,'fr',b.fr,'戦闘',b.battled,'歩数',b.steps,'秒',round(time.time()-t0))
