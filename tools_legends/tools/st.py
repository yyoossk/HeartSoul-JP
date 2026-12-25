import sys,pickle;sys.path.insert(0,'tools')
from lib import *
from tx import *
P=pickle.load(open('pairs.pkl','rb'));S=pickle.load(open('srcpairs.pkl','rb'));ms=__import__('json').load(open('m9s.json'))
un=pickle.load(open('un2.pkl','rb'))
rem={s:v for s,v in un.items() if M[v[0]:v[0]+ms[hex(v[0])][1]] not in S}
print('remaining',len(rem),sum(map(len,rem)))
pickle.dump(rem,open('rem.pkl','wb'))
same={}
for h,(s,l,r) in ms.items():
    a=int(h,16);b=M[a:a+l]
    if b in P and P[b].most_common(1)[0][0]==b and b not in S:
        if len(P[b])>1:continue
        same.setdefault(s,a)
print('same',len(same))
open('same.txt','w').write('\n'.join('%x\t%s'%(a,s) for s,a in same.items()))
