import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
import tx,tiny
from chk import *
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read()
import inspect
def w(b):
    n=0;i=0;b=b+b'\xff\xff'
    while b[i]!=255:
        c=b[i]
        if c==0xFC:i+=[1,2,2,2,4,2,2,1,2,1,1,3,2,2,2,1,3,2,2,2,2,1,1,1,1,1,2,2,4][min(28,b[i+1])]+1;continue
        if c==0xFD:n+=10;i+=2;continue
        n+=2 if 1<=c<=0xA0 or c in(0xAD,0xAE) else 1;i+=1
    return n
seen=set()
for a,z in((0x150000,0x154000),(0x1d8000,0x1f5400),(0x206000,0x212000),(0x23e000,0x249000),(0x2cd000,0x2cf000),(0x303000,0x30c000)):
    for o in range(a,z,4):
        p=struct.unpack_from('<I',J,o)[0];q=struct.unpack_from('<I',M,o)[0]
        if not 0x8340000<=q<0xa000000 or not 0x8340000<=p<0xa000000 or q&0x1ffffff in seen:continue
        p-=0x8000000;q-=0x8000000
        e=M.find(b'\xff',q,q+120)
        if e<0 or e-q<4:continue
        t=tx.dec(M,q)
        if not t or not t[0]:continue
        t=t[0]
        if sum(c.isalpha() or c==' ' for c in t)<0.7*len(t):continue
        seen.add(q);jt=J[p:J.find(b'\xff',p)+1]
        print(hex(o),w(jt),t,'|',(tx.jdec(J,p) or '?')[0])
