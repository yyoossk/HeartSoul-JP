import sys;sys.path.insert(0,'tools')
from lib import *
from tx import *
import json,pickle
from enc import enc
ms=json.load(open('m9s.json'));P=pickle.load(open('pairs.pkl','rb'));S=pickle.load(open('srcpairs.pkl','rb'))
io=pickle.load(open('inl_out.pkl','rb'))+pickle.load(open('sp_out.pkl','rb'))
import numpy as np
cov=np.zeros(len(M),bool)
for h,(s,l,r) in ms.items():
    a=int(h,16)
    if M[a:a+l] in P or M[a:a+l] in S or len(s)>5 : cov[a:a+l]=True
for p,n,_,_ in io:cov[p:p+n]=True
out=[]
a=0x360000
while a<0x1290000:
    if not cov[a] and M[a] and M[a]!=0xff and (M[a-1] in(0,0xff) or a%4==0):
        r=dec(M,a)
        if r:
            s,l=r;p=re.sub(r'\{[^}]*\}|\\.',' ',s);L=sum(c.isalpha() for c in p)
            if L>=3 and L>=.55*len(p.replace(' ','')) and not any(c in 'ÄÖÜäöüíâ▶É' for c in p) and re.search('[aeiouAEIOUyY]',p) and not re.search(r'zz|ii|AA|RR|hh|QQ',p):
                b=M[a:a+l]
                out.append((a,l,s,b in P or b in S));a+=l;continue
    a+=1
print(len(out),sum(x[3] for x in out))
pickle.dump(out,open('unref.pkl','wb'))
for x in out:
    if not x[3] and (0x910000<=x[0]<0xE36000 or 0x1027000<x[0]<0x102b000 or 0x1140000<x[0]<0x1180000 or x[0]>0x1270000) and not 0x918e00<x[0]<0x91a800:print('%x|%s'%(x[0],x[2][:100]))
