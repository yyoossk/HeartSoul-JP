import sys,pickle,json;sys.path.insert(0,'tools')
from lib import *
from tx import *
from enc import enc
D=pickle.load(open('/tmp/D_gSpeciesInfo.pkl','rb'));S=pickle.load(open('srcpairs.pkl','rb'))
B=0x94f92c;names={};cats={};out=[]
X={}
T='/home/claude/heartsoul-jp/tools_ja/'
for f in('extra_sp.json','extra.json','names.json'):X.update({k.upper():v for k,v in json.load(open(T+f)).get('species',{}).items()})
nc=json.load(open(T+'extra_sp.json')).keys();print(nc)
i=0;bad=0
while 1:
    o=B+i*268
    a=dec(M,o+31,14);b=dec(M,o+44,14)
    if not b or M[o+44]==0 or M[o+44]==0xff: bad+=1
    else:bad=0
    if i>1650:break
    for (r,p,dic) in((a,o+31,cats),(b,o+44,names)):
        if r and r[1]>1:
            x=M[p:p+r[1]]
            y=D.get(x)
            if y is None and x in S:y=S[x].most_common(1)[0][0]
            if y is None and dic is names and r[0].upper() in X:y=enc(X[r[0].upper()])
            if y is not None:out.append((p,r[1],y,'sp'))
            else:dic.setdefault(r[0],[]).append(p)
    i+=1
print('species',i-bad,len(out));pickle.dump(out,open('sp_out.pkl','wb'));pickle.dump((names,cats),open('sp_miss.pkl','wb'))
print(len(names),names.keys());print(len(cats),cats.keys())
D=pickle.load(open('/tmp/D_gTrainers.pkl','rb'))
tn=collections.Counter()
off=0x93a083-0x92ca18
for t in range(0,2600):
    p=0x92ca18+off%52+t*52
    r=dec(M,p,14)
    if r and r[1]>2:
        x=M[p:p+r[1]]
        if x not in D and x not in S:tn[r[0]]+=1
print(len(tn),tn)
