import sys,pickle;sys.path.insert(0,'tools')
from lib import *
from tx import *
rem=pickle.load(open('rem.pkl','rb'));io=pickle.load(open('inl_out.pkl','rb'))+pickle.load(open('sp_out.pkl','rb'))
cov=set()
for p,n,_,_ in io:cov.update(range(p,p+n))
rng=[(0x94f92c,0x9c0000),(0x91a7c0,0x91b6e0),(0x92a13c,0x92c340),(0x92ca18,0x945800)]
L=[]
for s,v in rem.items():
    a=v[0]
    if a in cov or any(x<=a<y for x,y in rng):continue
    if a<0x300000 or a>0x1280000 or 0x700000<a<0x900000 and a<0x910000 and len(s)<14:continue
    if 0xe35000<a<0x1029000:continue
    L.append((a,s))
L.sort();pickle.dump(L,open('todo.pkl','wb'))
print(len(L),sum(len(s) for _,s in L))
open('todo.txt','w').write('\n'.join('%d|%x|%s'%(i,a,s) for i,(a,s) in enumerate(L)))
