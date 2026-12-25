import sys;sys.path.insert(0,'/home/claude/w/tools')
from enc import enc
from tx import dec
import re,struct
M=open('/home/claude/w/out/m9.gba','rb').read();J=open('/home/claude/w/out/jp.gba','rb').read()
import tx
inv={}
for k,v in (tx.ENG.items() if hasattr(tx,'ENG') else {}):inv.setdefault(v,k)
for t in sys.argv[1:]:
    b=bytes(inv[c] for c in t);i=-1
    while 1:
        i=M.find(b,i+1)
        if i<0:break
        a=i
        while M[a-1] not in(0xff,) and i-a<60:a-=1
        p=struct.pack('<I',0x8000000+i);r=[]
        for B in(M,J):
            k=-1;q=[]
            while 1:
                k=B.find(p,k+1)
                if k<0 or len(q)>5:break
                q.append(hex(k))
            r.append(q)
        print(t,hex(i),'JP same' if J[i:i+len(b)]==b else 'chg',(dec(M,i) or ['?'])[0][:60],'refs m9',r[0],'jp',r[1])
