import sys;sys.path.insert(0,'/home/claude/w/tools')
tag=sys.argv[1];secs=float(sys.argv[2]);pts=[(z.split(':')[0],tuple(map(int,z.split(':')[1].split(',')))) for z in sys.argv[3:]]
from adv import *
b=Bot('jp',None,tag);b.load('last');t0=time.time();n=0;random.seed(hash(tag)%1000+int(time.time()))
def bad():
    v=b.g.read(0x6010000,0x4000);return v.count(bytes.fromhex('fbffffba')*8)>8
while time.time()-t0<secs:
    k,(x,y)=random.choice(pts);b.g.save_state('/tmp/soak_%s_%d.ss'%(tag,n%6));n+=1
    for t in range(12):
        if not b.settle():print('hang',b.where(),b.pos());break
        r=b.search(-1,goal=lambda i,X,Y:NM.get(i)==k and (X,Y)==(x,y))
        if not r:print('none',k,x,y,b.where(),b.pos());b.bad={};break
        if not r[0]:break
        w=b.walk(r[0])
        if bad() or w=='fail':
            print('結果',w,bad(),n,b.where(),b.pos(),flush=True)
            if bad():b.shot('soakbad');b.g.save_state('/tmp/soak_%s_bad.ss'%tag);sys.exit()
print('終わり',n,b.fr)
