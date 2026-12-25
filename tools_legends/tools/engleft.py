# ROM 全体で、参照があるのに英語のままの文字列
import sys,struct,re,collections;sys.path.insert(0,'/home/claude/w/tools')
from lib import M
from tx import *
import numpy as np
R=open('/home/claude/w/out/jp.gba','rb').read()
# すべてのずれで 08xxxxxx/09xxxxxx の値を集める（R 側）
pt=collections.defaultdict(list)
for o in range(4):
    a=np.frombuffer(R[o:o+(len(R)-o)//4*4],'<u4');k=np.flatnonzero((a>=0x8340000)&(a<0xa000000))
    for i,v in zip(k.tolist(),a[k].tolist()):pt[v-0x8000000].append(i*4+o)
out=[]
for p,r in pt.items():
    if p>=len(R) or R[p]==0xff:continue
    if p and False:pass
    e=R.find(b'\xff',p,p+1500)
    if e<0 or e-p<4:continue
    b=R[p:e+1];s=re.sub(rb'\xfc.|\xfd.|[\xf7-\xf9].',b'',b,flags=re.S)
    if not re.search(rb'[\xbb-\xee]{3,}',s):continue
    x=dec(R,p)
    if not x:continue
    t=re.sub(r'\{[^}]*\}','',x[0])
    let=sum(c.isascii() and c.isalpha() for c in t)
    if let<len(t.replace(' ','').replace('\\n',''))*.6 or not re.search('[a-z]{3}|[A-Z]{4}',t):continue
    al=[q for q in r if q%4==0]
    out.append((p,x[0],r))
out.sort();print(len(out))
with open('/tmp/engleft.txt','w') as f:
    for p,t,r in out:f.write('%x|%s|%s\n'%(p,t,','.join('%x'%q for q in r[:4])))
