import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
from wb import slot,H
from PIL import Image
k=sys.argv[1];foe=579 if k=='over' else 130
P=b''.join(slot(i,*p) for i,p in enumerate([(143,60,None,[79,78,150,33]),(143,50)]))
sc=P+b'\xb6'+H(foe)+bytes([50])+H(0,0)+b'\0'+H(0)+b'\xb7\x02'
from sc import run
def pt(d):
    a=struct.pack('<3H',17,47,82);i=d.find(a);assert i>0;d[i:i+4]=struct.pack('<2H',275,275)
    a=struct.pack('<3H',142,98,144);i=d.find(a);assert i>0
    while i>0:d[i+2:i+4]=struct.pack('<H',142);i=d.find(a,i+1)

for t in range(3):
    S=run('t2%s%d'%(k,t),P+b'\x28'+H(20+t*17)+sc[len(P):],'jp',patch=pt);g=S.g
    class b:
        run=staticmethod(lambda n:g.run(n))
        press=staticmethod(lambda kk,n:(g.hold(kk),g.run(3),g.hold('none'),g.run(n)))
    I=[];l=None
    for q in range(260):
        b.run(6)
        if k=='over' and q>60 and q%12==0:b.press('A',2)
        if g.r8(0x201fdb4) and q%2==0:
            g.shot('/tmp/_t2%s.png'%k);x=Image.open('/tmp/_t2%s.png'%k).convert('RGB').crop((0,0,240,50));z=x.crop((0,0,120,18)).tobytes()
            if z!=l:I.append(x.copy());l=z
    c=Image.new('RGB',(1920,max(1,(len(I)+3)//4)*100))
    for i,q in enumerate(I):c.paste(q.resize((480,100),0),(i%4*480,i//4*100))
    c.save('/tmp/tx2_%s%d.png'%(k,t));print(t,len(I),g.r8(0x20002d8+0x54),flush=True);g.close()
