import sys,pickle;sys.path.insert(0,'tools')
from lib import *
from tx import *
J=open('/home/claude/heartsoul-jp/pokehns.gba','rb').read()
es=syms('en.sym');js=syms('jp.sym')
print(len(es),len(js))
pairs=collections.defaultdict(collections.Counter)
R=lambda a:a&0x1ffffff
def txt(o):
    r=dec(E,o)
    if not r:return None
    return E[o:o+r[1]]
def jtxt(o):
    p=o
    while p<len(J) and p-o<4000:
        c=J[p]
        if c==0xFF:return J[o:p+1]
        if c==0xFC:p+=2+FC.get(J[p+1],0)
        elif c in(0xFD,0xF9,0xF8,0xF7):p+=2
        else:p+=1
    return None
nl=ns=np_=0
seen=set()
for k,(a,z,t) in es.items():
    v=js.get(k)
    if not v or a>>24 not in(8,9) or t=='FUNC':continue
    o=R(a);q=R(v[0])
    if z==0 or t=='NOTYPE':
        r=txt(o)
        if r and len(r)>1:
            s=jtxt(q)
            if s: pairs[r][s]+=10;nl+=1
        continue
    # object: whole string?
    r=txt(o)
    if r and len(r)>1 and len(r)<=z and not E[o+len(r):o+z].strip(b'\0\xff'):
        s=jtxt(q)
        if s:pairs[r][s]+=10;ns+=1
        continue
    if z==v[1] and z>=4:
        for i in range(0,z-3,4):
            x=struct.unpack_from('<I',E,o+i)[0]
            if 0x8000200<=x<0xA000000:
                y=struct.unpack_from('<I',J,q+i)[0]
                if 0x8000200<=y<0xA000000:
                    r=txt(R(x))
                    if r and len(r)>1:
                        s=jtxt(R(y))
                        if s:pairs[r][s]+=3;np_+=1
print(nl,ns,np_,len(pairs))
# identical functions literal pools -> skip
def ja(s):return any(0<c<0xA1 for c in s)
ms=eval('__import__("json").load(open("m9s.json"))')
pickle.dump(dict(pairs),open('pairs.pkl','wb'))
have=miss=mb=0;un=[];same=0
end=-1
for h in sorted(ms,key=lambda z:int(z,16)):
    a=int(h,16);l=ms[h][1]
    if a<end:continue
    b=M[a:a+l]
    if b in pairs:
        have+=1;end=a+l
        if pairs[b].most_common(1)[0][0]==b:same+=1
    else:miss+=1;mb+=l;un.append((a,l,ms[h][0]))
print('have',have,'same',same,'miss',miss,mb)
pickle.dump(un,open('un.pkl','wb'))
for x in un[::25]:print(hex(x[0]),x[1],x[2][:90])
