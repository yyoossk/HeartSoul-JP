import sys;sys.path.insert(0,'tools')
from lib import *
from tx import *
import numpy as np,pickle,json
P=pickle.load(open('pairs.pkl','rb'));S=pickle.load(open('srcpairs.pkl','rb'));ms=json.load(open('m9s.json'))
w=np.frombuffer(M,'<u4');i=np.flatnonzero((w>=0x8360000)&(w<0x9290000))
tg={}
for k in i.tolist():tg.setdefault(int(w[k])-0x8000000,[]).append(k*4)
K={}
for D in(S,):
    for k,c in D.items():
        j=[x for x,_ in c.most_common() if x!=k]
        if j and len(k)>=3 and k.strip(b"\0\xff"):K.setdefault(k,j[0])
n=0
for a,r in tg.items():
    if hex(a) in ms:continue
    e=M.find(b'\xff',a,a+60)
    if e<0:continue
    b=M[a:e+1]
    if b in K:
        ok=[x for x in r if x<0x360000 or any(0x8000000<=struct.unpack_from('<I',M,x+d)[0]<0xA000000 or struct.unpack_from('<I',M,x+d)[0]<256 for d in(-4,4))]
        if not ok:continue
        s=(dec(M,a) or (b.hex(),0))[0]
        if len(b)==2 and not s.isalpha():continue
        ms[hex(a)]=[s,len(b),ok];n+=1
        print(hex(a),s,'=>',jdec(K[b],0)[0],[hex(x) for x in ok][:3])
print(n);json.dump(ms,open('m9s2.json','w'),ensure_ascii=False)
