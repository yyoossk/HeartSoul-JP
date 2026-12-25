import sys,pickle,json,zlib;sys.path.insert(0,'tools')
from lib import *
from tx import *
from enc import enc
from chk import T,conv
import numpy as np
J=open('/home/claude/heartsoul-jp/pokehns.gba','rb').read()
P=pickle.load(open('pairs.pkl','rb'));S=pickle.load(open('srcpairs.pkl','rb'))
ms=json.load(open('m9s2.json'));todo=pickle.load(open('todo.pkl','rb'));un=pickle.load(open('un2.pkl','rb'))
manual={}
for i,t in T.items():manual[todo[i][1]]=enc(conv(t))
extra=json.load(open('tr/extra.json')) if __import__('os').path.exists('tr/extra.json') else {}
for k,v in extra.items():manual[k]=enc(conv(v))
R=bytearray(M)
moved=[];FREE=[0x1F80000];log=[]
def alloc(b,al=4):
    p=FREE[0];p=(p+al-1)&~(al-1);R[p:p+len(b)]=b;FREE[0]=p+len(b);return p
def okref(a,i):
    if i%4:return 0x360000<=i<0x530000
    if 0x360000<=i<0x530000:return True
    if i<0x360000:return True   # literal pools
    # data: neighbour pointer or small ints
    w=[struct.unpack_from('<I',M,i+k)[0] for k in range(-16,20,4) if k and 0<=i+k<len(M)-4]
    return sum(1 for x in w if x<0x10000 or 0x8000000<=x<0xA000000)>=3
def look(b,s):
    if s in manual:return manual[s]
    c=S.get(b)
    p=P.get(b)
    if p:
        r=p.most_common()
        for x,_ in r:
            if x!=b:return x
    if c:return c.most_common(1)[0][0]
    return None
inl=pickle.load(open('inl_out.pkl','rb'))+pickle.load(open('sp_out.pkl','rb'))
cov=np.zeros(len(M)+1,bool)
for p,n,j,_ in inl:cov[p:p+n]=True
from fold import fold
flog=[]
skipped=[];end=0;n1=n2=nr=0;left=[];norep=[]
for h in sorted(ms,key=lambda z:int(z,16)):
    a=int(h,16);s,l,rf=ms[h]
    if a<end or cov[a]:
        skipped.append((h,s,l,end,rf,bool(cov[a])));continue
    b=M[a:a+l]
    j=look(b,s)
    if j is None or j==b:
        left.append((a,l,s));continue
    # reject: false hits in the middle of another text
    if s not in manual and l<14:
        if a%4 and all(M[a-k] not in(0xFF,) and ENG.get(M[a-k]) for k in(1,2,3,4)): continue
        if M[a-1]==0 and a%4:
            q=a-1
            while M[q]==0:q-=1
            if M[q]!=0xFF and a-1-q==1:continue
    end=a+l
    fold(M,R,a,b[0],j[0],rf,flog)
    if len(j)<=l:
        R[a:a+l]=j+b'\xff'*(l-len(j));n1+=1
    else:
        rs=[i for i in rf if okref(a,i)]
        if not rs:norep.append((hex(a),s));continue
        q=alloc(j,1)
        for i in rs:R[i:i+4]=struct.pack('<I',q+0x8000000)
        n2+=1;nr+=len(rs);moved.append((a,l))
for p,n,j,k in inl:
    cap=n
    while M[p+cap]==0 and cap<n+12:cap+=1
    if k=='sp' or 1:
        if len(j)>max(n,cap,12 if k=='gAbilitiesInfo' else 0):
            # struct field: allow while following bytes are padding
            norep.append((hex(p),k,len(j),n));continue
    R[p:p+len(j)]=j
    for q in range(p+len(j),p+n):R[q]=0xFF if k not in('sp','gTrainers') else 0
noapp=[]
for h in ms:
    a=int(h,16);z,l,rf=ms[h]
    if cov[a] or R[a:a+l]!=M[a:a+l]:continue
    j=look(M[a:a+l],z)
    if j is None or j==M[a:a+l]:continue
    if any(struct.unpack_from('<I',R,i)[0]!=0x8000000+a for i in rf):continue
    noapp.append((h,z,l,len(j),[hex(x) for x in rf][:4]))
pickle.dump(noapp,open('noapp.pkl','wb'));print('noapp',len(noapp))
print('skip',sum(1 for x in [0]))
print('fold',len(flog),flog[:12]);print('inplace',n1,'moved',n2,'refs',nr,'inline',len(inl),'left',len(left),'fail',len(norep),norep[:30])
pickle.dump(left,open('left.pkl','wb'));pickle.dump([x for x in skipped if R[int(x[0],16):int(x[0],16)+x[2]]==M[int(x[0],16):int(x[0],16)+x[2]]],open('skip.pkl','wb'))

# strings reached only through base+offset (in place only)
nu=0
for a,l,s,k in pickle.load(open('unref.pkl','rb')):
    if not(k or s in manual) or R[a:a+l]!=M[a:a+l]:continue
    if M[a-1]==0:
        q=a-1
        while M[q]==0:q-=1
        if a%4 or (M[q]!=0xFF and a-1-q<2 and ENG.get(M[q],'#')[0].isalpha()):continue
    b=M[a:a+l];j=look(b,s)
    if j and j!=b and len(j)<=l+(-(a+l))%4:R[a:a+l]=b'\xff'*l;R[a:a+len(j)]=j;nu+=1
for ln in open('tr_addr.txt',encoding='utf-8'):
    x,t=ln.rstrip('\n').split('|',1);a=int(x,16);l=dec(M,a)[1];j=enc(conv(t));cap=l
    while M[a+cap]==0 and cap<l+3:cap+=1
    if len(j)>cap:print('LONG',x,len(j),cap,t);continue
    R[a:a+l]=b'\xff'*l;R[a:a+len(j)]=j
print('unref',nu)
pickle.dump(flog,open('flog.pkl','wb'))
exec(open('tools/code.py').read())
R[0xA0:0xA0]=b''
print('free used',hex(FREE[0]),FREE[0]-0x1F80000)
open('out/jp.gba','wb').write(R);print('CRC %08X'%zlib.crc32(R))
