import struct,sys;sys.path.insert(0,'/home/claude/w/tools')
import numpy as np
from tx import dec
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read()
w=np.frombuffer(J[:0x332000],dtype='<u4');T={}
for i in np.nonzero((w>=0x8500000)&(w<0x9f80000))[0]:T.setdefault(int(w[i])-0x8000000,int(i)*4)
w=np.frombuffer(J[0x340000:0x1f7c000],dtype='<u4')
for i in np.nonzero((w>=0x8c00000)&(w<0x9f80000))[0]:T.setdefault(int(w[i])-0x8000000,int(i)*4+0x340000)
sym=set([0x2d,0x2e,0x35,0x36,0x34,0x53,0x54,0x55,0x56,0x57,0x58,0x59,0x5b,0x5c,0x5d,0x79,0x7a,0x7b,0x7c,0x84,0x85,0x86,0xa0,0x1b,0x77,0x2a])
fl=[1,2,2,2,4,2,2,1,2,1,1,3,2,2,2,1,3,2,2,2,2,1,1,1,1,1,2,2,4]
for a in sorted(T):
    if J[a]!=M[a] or M[a-1] not in(0,0xff):continue
    i=a;hit=[];ok=True;txt=0;lat=False
    while i<a+60 and M[i]!=0xff:
        c=M[i]
        if c==0xfc:
            if M[i+1]>28:ok=False;break
            if M[i+1]==0x16:lat=True
            i+=1+fl[M[i+1]];continue
        if c==0xfd:
            if not 0<M[i+1]<0x40:ok=False;break
            i+=2;txt+=1;continue
        if c==0xf9 or c==0xf8:i+=2;continue
        if 0<c<0xa1:
            if c not in sym:ok=False;break
            if not lat:hit.append(c)
        elif c not in(0,0xfe,0xfa,0xfb,0xf0,0xf7) and not 0xa1<=c<=0xee:ok=False;break
        elif c>=0xa1:txt+=1
        i+=1
    if not ok or i>=a+60 or not hit or i-a<2:continue
    if J[a:i]!=M[a:i]:continue
    if len(hit)*1.0>(i-a)*0.7 and i-a>6:continue
    d=dec(M,a);print(hex(a),hex(T[a]),M[a:i+1].hex()[:60],d and d[0][:60])
