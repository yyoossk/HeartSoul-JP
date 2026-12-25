import sys,numpy as np,json,re
sys.path.insert(0,'/home/claude/w/tools')
from tx import *
f,out=sys.argv[1:3]
d=open(f,'rb').read();a=np.frombuffer(d,np.uint8).astype(np.uint32)
n=len(a)-3
v=a[:n]|a[1:n+1]<<8|a[2:n+2]<<16|a[3:n+3]<<24
idx=np.flatnonzero((v>=0x08000200)&(v<0x08000000+len(d)))
t=(v[idx]-0x08000000)
refs={}
for i,x in zip(idx.tolist(),t.tolist()):refs.setdefault(x,[]).append(i)
res={}
for p in refs:
    if d[p]==0xFF:continue
    r=dec(d,p)
    if not r:continue
    s,l=r
    pl=re.sub(r'\{[^}]*\}|\\.','',s)
    L=sum(c.isalpha() for c in pl)
    if L<2 or L<len(pl)*.5:continue
    al=[x for x in refs[p] if x%4==0]
    if len(pl)<4 and not al:continue
    res[p]=(s,l,refs[p])
json.dump({hex(k):v for k,v in sorted(res.items())},open(out,'w'),ensure_ascii=False)
print(len(res),sum(v[1] for v in res.values()))
