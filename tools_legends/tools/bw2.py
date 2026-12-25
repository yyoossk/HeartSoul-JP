# のこりのボス（ソルガレオ2・ルナアーラ9・ラティアス18・ミュウ19）を、ゲームの出現条件をみたして話しかける: bw2.py idx rom win|catch
import sys,struct,json;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from boss import give,H
from wb import slot
from lib import M
import hs2lib as L
u=lambda a:struct.unpack_from('<I',M,a)[0]
B=json.load(open('/home/claude/w/bosses.json'));i,rom,how=int(sys.argv[1]),sys.argv[2],sys.argv[3]
k,g_,n_,t,j,x,y,s_,h,fl,mv=B[i];fl=int(fl,16);tag='x%d%s%s'%(i,rom,how)
b0=u(0x2ef9a0)-3;SF=[(u(0x2ef900+a)-b0)*8+c for a,c in((0x98,7),(0x9c,1),(0xa8,1))]
def patch(b):
    if i==2:b[0x2ef922:0x2ef924]=b'\x00\x26'   # 昼にする
    if i==9:b[0x2ef922:0x2ef924]=b'\x03\x26'   # 夜にする
P=[(249,70),(150,100,None,[94,58,85,105])]+[(143,100)]*4
sc=b''.join(slot(q,*p) for q,p in enumerate(P))+give(4,9)+b'\x44'+H(4,9)
if i in(2,9):sc+=b''.join(b'\x29'+H(f) for f in SF)
if i==18:sc+=b'\x16'+H(0x40a2)+H(1)
if i in(18,19):sc+=b'\x2a'+H(fl)
if i==19:sc+=b'\x2a'+H(0x241)
X,Y={2:(23,16),9:(16,6),18:(12,15),19:(13,19)}[i]
sc+=b'\x39'+bytes([g_,n_,255])+H(X,Y)+b'\x27\x02'
s=run(tag,sc,rom,patch=patch);g=s.g;s.do('300 S');L.fill(s)
hd=u((u(0x13bbe44+4*g_)&0x1ffffff)+4*n_)&0x1ffffff;ev=u(hd+4)&0x1ffffff;lid=M[(u(ev+4)&0x1ffffff)+24*j]
def ob():
    for q in range(16):
        a=0x20009a8+0x24*q
        if g.r8(a)&1 and g.r8(a+8)==lid:return g.r16(a+0x10)-7,g.r16(a+0x12)-7
Z=0x201fdb4;print(k,'localid',lid,'obj',ob(),'me',s.pos(),flush=True)
D={'UP':(0,-1),'DOWN':(0,1),'LEFT':(-1,0),'RIGHT':(1,0)}
from walk import W
import random;random.seed(5)
_,w,hh,c=W.grid(None,k);bad=set()
def bfs(a,tg):
    from collections import deque
    q=deque([a]);pr={a:None}
    while q:
        p=q.popleft()
        if p in tg:
            r=[]
            while pr[p]:r.append(pr[p][1]);p=pr[p][0]
            return r[::-1]
        for d,(dx,dy) in D.items():
            n=(p[0]+dx,p[1]+dy)
            if n in pr or n in bad or not(0<=n[0]<w and 0<=n[1]<hh) or c[n[1]*w+n[0]]:continue
            pr[n]=(p,d);q.append(n)
st=0
for t in range(700):
    if g.r8(Z):break
    o=ob();p=s.pos()
    if o is None:s.do('30');continue
    d=[d for d,(dx,dy) in D.items() if (p[0]+dx,p[1]+dy)==o]
    if d:
        s.g.hold(d[0]);g.run(3);g.hold('none');g.run(8);st+=1
        s.do('A 60 S')
        # 話しかけに成功したか：文字の枠が出る
        px=s.i[-1].getpixel((120,150)) if hasattr(s,'i') else None
        if ob()!=o and i==19 and st>60:print('?')
        if px!=(255,255,255):
            if st>4:s.i.pop()
            s.do('B 20');continue
        for q in range(900):
            if q%60==0:s.shot()
            v=g.r8(0x200416e)
            if 0<v<5:g.w8(0x200416e,5)
            s.do('A 6')
            if g.r8(Z):break
        continue
    r=bfs(p,{(o[0]+dx,o[1]+dy) for dx,dy in D.values()})
    if not r or random.random()<.12:r=[random.choice(list(D))]
    s.step(r[0])
ok=g.r8(Z);s.do('120 S');print('START' if ok else 'NOBATTLE',t,'talk',st,flush=True)
s.do('180 S')
if how=='catch':
    from catch import aim
    for q in range(6):
        aim(s);s.do('A 200');s.shot()
        if g.r8(Z)==0:break
        s.do('A 60 B 60 200')
else:
    for q in range(260):
        if q>20 and g.r16(0x2000530+0x56)>1 and q%20==0:g.w16(0x2000530+0x56,1)
        g.w16(0x20002d8+0x56,g.r16(0x20002d8+0x58));s.do('A 40')
        if g.r8(Z)==0:break
for q in range(14):s.do('90 A S' if q%5==0 else '90 A')
s.do('B 60 B 60 120 S');r=[s.step(e) for e in('LEFT','RIGHT','UP','DOWN')];s.shot()
print(i,k,how,'battle',q,g.r8(Z),'move',any(r),'boxes',L.count(s),'obj',ob(),flush=True);s.sheet(8)
