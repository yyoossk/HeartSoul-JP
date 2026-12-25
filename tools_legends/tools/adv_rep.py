import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
rom,st,dst=sys.argv[1:4];k,q=dst.split(':');x,y=map(int,q.split(','))
b=Bot(rom,None,'rp'+rom);b.g.load_state(st)
P=bytes.fromhex('fbffffba')*8;b.bat=0;tr=[]
run0=b.run
def run(n):
    run0(n)
    v=b.g.read(0x6010000,0x6000)
    if v.count(P)>8:
        print('壊れた',b.where(),b.pos(),'前の状態',len(tr));b.shot('rep');sys.exit()
    if len(tr)==0 or b.fr-tr[-1]>=20:
        b.g.save_state('/tmp/rep_%s_%d.ss'%(rom,len(tr)%8));tr.append(b.fr)
b.run=run
print(b.where(),b.pos())
for t in range(8):
    r=b.search(-1,goal=lambda i,X,Y:NM.get(i)==k and (X,Y)==(x,y))
    if not r or not r[0]:break
    print(b.walk(r[0]),b.where(),b.pos())
print('なし',b.fr)
