import sys,struct,re,pickle,collections;sys.path.insert(0,'/home/claude/w/tools')
from lib import M
from tx import *
from walk import W
R=open('/home/claude/w/out/jp.gba','rb').read()
seen,rf=pickle.load(open('/tmp/scr.pkl','rb'))
def isen(b):  # 英字小文字か大文字が3つ以上つづく
    return re.search(rb'[\xbb-\xee]{3,}',re.sub(rb'\xfc.|\xfd.|[\xf7-\xf9].',b'',b,flags=re.S))
T=[];eng=[]
for a,(k,ad,op) in rf.items():
    i=M.find(struct.pack('<I',0x8000000+a),ad,ad+40)
    if i<0:continue
    p=struct.unpack_from('<I',R,i)[0]&0x1ffffff
    x=dec(M,a)
    if not x or len(x[0])<2 or not re.search('[A-Za-z]{2}',x[0]):continue
    y=jdec(R,p)
    if not y:print('BAD',hex(a),k);continue
    T.append((k,a,p,x[0],y[0],y[1]))
    if isen(R[p:p+y[1]]):eng.append((k,hex(a),x[0][:60],y[0][:60]))
print('texts',len(T),'eng',len(eng))
for e in eng[:60]:print(e)
# 記号
nb=0
for k,a,p,x,y,n in T:
    f=lambda s:sorted(re.findall(r'\{FD(0[2-9])\}',s))
    if set(f(x))!=set(f(y)):nb+=1;print('VAR',hex(a),k,x[:90],'=>',y[:70]) if nb<25 else 0
print('var diff',nb)
s=W('out/jp.gba','tw','st22.ss');g=s.g
import functools
def width(b):
    open('/tmp/_tw.bin','wb').write(b+b'\xff');g.cmd('poke','203FA00','/tmp/_tw.bin')
    return int(g.call(0x82cd77d,1,0x203FA00,0).split()[0],16)
kana=width(bytes([1]*10))/10;print('kana w',kana)
gw={}
def gl(c):
    if c not in gw:gw[c]=width(bytes([c]*8))/8
    return gw[c]
long=[];lines=[]
for k,a,p,x,y,n in T:
    b=R[p:p+n-1];w=0;i=0;mx=0;ln=1;pg=1;lp=0
    while i<len(b):
        c=b[i]
        if c==0xFC:
            q=FC.get(b[i+1],0);
            if b[i+1]==0x15 or b[i+1]==0x16:pass
            i+=2+q;continue
        if c==0xFD:w+={1:5}.get(b[i+1],6)*kana;i+=2;continue
        if c in(0xF7,0xF8,0xF9):w+=8;i+=2;continue
        if c in(0xFE,0xFA,0xFB):
            mx=max(mx,w);w=0
            if c==0xFE:
                ln+=1
                if ln>2:lines.append((k,hex(a),y[:80]));
            if c==0xFB:ln=1
            i+=1;continue
        w+=gl(c);i+=1
    mx=max(mx,w)
    if mx>208:long.append((mx,k,hex(a),y[:110]))
print('long',len(long));[print(l) for l in sorted(long,reverse=True)[:40]];print('3lines',len(lines));[print(l) for l in lines[:20]]
