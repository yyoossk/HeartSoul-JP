import sys,pickle;sys.path.insert(0,'tools')
from lib import *
from tx import *
J=open('/home/claude/heartsoul-jp/pokehns.gba','rb').read()
es=syms('en.sym');js=syms('jp.sym')
P=pickle.load(open('pairs.pkl','rb'))
R=lambda a:a&0x1ffffff
res={}
for k,(a,z,t) in es.items():
    v=js.get(k)
    if not v or z!=v[1] or z<4 or t!='OBJECT' or a>>24 not in(8,9):continue
    x=E[R(a):R(a)+z];y=J[R(v[0]):R(v[0])+z]
    if x==y:continue
    i=0;c=[]
    while i<z-2:
        r=dec(x,i)
        if r and r[1]>=3 and x[i] and i+r[1]<=z:
            pl=re.sub(r'\{[^}]*\}|\\.','',r[0]);L=sum(ch.isalpha() for ch in pl)
            s=jdec(y,i)
            if L>=2 and L>=len(pl)*.6 and s and x[i:i+r[1]]!=y[i:i+s[1]] and (i==0 or x[i-1] in(0xFF,0) or i>0):
                c.append((i,r[0],s[0]));i+=r[1];continue
        i+=1
    if c and not(len(c)==1 and c[0][0]==0):res[k]=(a,z,c)
for k,(a,z,c) in sorted(res.items(),key=lambda q:-len(q[1][2]))[:70]:print(k,hex(a),z,len(c),c[:4])
pickle.dump(res,open('inl.pkl','wb'))
