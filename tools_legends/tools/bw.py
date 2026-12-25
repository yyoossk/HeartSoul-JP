# 全ボス: はじまり→アリーナ→バトルに勝つ／捕まえる: bw.py idx rom win|catch
import sys,struct,json;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from boss import give,H
from wb import slot
from walk import W
from bossmap import M,u
import hs2lib as L
B=json.load(open('/home/claude/w/bosses.json'));i,rom,how=int(sys.argv[1]),sys.argv[2],sys.argv[3]
k,g_,n_,t,j,x,y,s_,h,fl,mv=B[i];fl=int(fl,16);tag='w%d%s%s'%(i,rom,how)
G=0x13bbe44;hd=u((u(G+4*g_)&0x1ffffff)+4*n_)&0x1ffffff;ev=u(hd+4)&0x1ffffff;o=(u(ev+4)&0x1ffffff)+24*j
def patch(b):
    a=0x1FF8000;b[a:a+6]=b'\x69\x05'+struct.pack('<I',0x8000000+int(h[0],16));b[o+16:o+20]=struct.pack('<I',0x8000000+a);b[o+9]=8
_,w,hh,c=W.grid(None,k);cand=[]
for d,dx,dy in(('UP',0,1),('LEFT',1,0),('RIGHT',-1,0),('DOWN',0,-1)):
    X,Y=x+dx,y+dy
    if 0<=X<w and 0<=Y<hh and c[Y*w+X]==0:cand.append((d,X,Y,dx,dy))
d,X,Y,dx,dy=cand[0]
P=[(249,70),(150,100,None,[94,58,85,105])]+[(143,100)]*4
sc=b''.join(slot(q,*p) for q,p in enumerate(P))+give(25,33)+b'\x44'+H(4,9)+(b'\x2a'+H(fl) if fl else b'')+b'\x39'+bytes([g_,n_,255])+H(X,Y)+b'\x27\x02'
s=run(tag,sc,rom,patch=patch);s.do('300');L.fill(s);g=s.g
# 一度はなれて もどり、連れ歩きを出す
op={'UP':'DOWN','DOWN':'UP','LEFT':'RIGHT','RIGHT':'LEFT'}[d]
s.step(op);s.step(op);s.step(d);s.step(d);s.step(d);s.do(d+' 40');s.shot()
Z=0x201fdb4;seen=[0]
for t in range(700):
    v=g.r8(0x200416e)
    if 0<v<5:g.w8(0x200416e,5)
    s.do('A 6')
    if g.r8(Z) and not seen[0]:
        s.do('20 S');seen[0]=g.getmon(0) if hasattr(g,'getmon') else 1
    if t%60==0:s.shot()
    if g.r8(Z):break
s.do('300 S')
if how=='catch':
    from catch import aim
    for q in range(6):
        aim(s);s.do('A 200');s.shot()
        if g.r8(Z)==0:break
        s.do('A 60 B 60 200')
else:
    for q in range(260):
        g.w16(0x20002d8+0x56,g.r16(0x20002d8+0x58));s.do('A 40')
        if g.r8(Z)==0:break
for q in range(12):s.do('120 A')
s.do('B 60 B 60');s.shot();a=s.pos();r=[s.step(e) for e in('LEFT','RIGHT','UP','DOWN')];s.shot()
print(i,k,how,'START' if seen[0] else 'NOBATTLE','foeLv',g.r8(0x2000530+0x54),'foeMax',g.r16(0x2000530+0x58),'arena',t,'battle',q,g.r8(Z),'move',any(r),'boxes',L.count(s),flush=True);s.sheet(10)
