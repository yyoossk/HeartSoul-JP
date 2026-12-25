import sys,pickle;sys.path.insert(0,'tools')
from lib import *
from tx import *
pairs=pickle.load(open('pairs.pkl','rb'));un=pickle.load(open('un.pkl','rb'))
def good(s):
    p=re.sub(r'\{[^}]*\}|\\.',' ',s)
    if any(c in 'ÄÖÜäöüÉÍíâ▶' for c in p):return False
    L=sum(c.isalpha() for c in p)
    return L>=2 and L>=.55*len(p.replace(' ','')) 
out=[];mid=0
for a,l,s in un:
    if a>0x1100000 and not re.search('[a-zA-Z]{3}',s):continue
    if not good(s):continue
    pb=M[a-1]
    if pb not in(0xFF,0):
        # is there an earlier start?
        mid+=1
        if ENG.get(pb) is not None or pb in(0xFE,0xFB,0xFA): continue
    elif pb==0 and a%4: # mid sentence after space?
        q=a-1
        while M[q]==0:q-=1
        if M[q]!=0xFF and ENG.get(M[q]) and (ENG[M[q]].isalpha() or ENG[M[q]] in ".!?,'"):continue
    out.append((a,l,s))
print(len(out),sum(x[1] for x in out),'mid',mid)
u={}
for a,l,s in out:u.setdefault(s,[]).append(a)
print('uniq',len(u),sum(map(len,u)))
pickle.dump(u,open('un2.pkl','wb'))
open('un2.txt','w').write('\n'.join('%x\t%s'%(v[0],s) for s,v in u.items()))
