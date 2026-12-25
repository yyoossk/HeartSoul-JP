import sys;sys.path.insert(0,'tools')
from lib import *
from tx import *
import pickle
done={int(a,16) for a,_ in pickle.load(open('flog.pkl','rb'))}
out=[]
for o in range(0,0x32c000,2):
    if not(0x20<=M[o+1]<=0x27) or M[o] in(0,0xff):continue
    x=M[o+1]&7;c=M[o]
    if c not in ENG or c<0xA1 and c not in(0,0x1b,0x53,0x34):continue
    # find strb x,[r,#0] then loop: cmp r,#0xff ; bne back
    st=None
    for q in range(o+2,o+18,2):
        h=M[q]|M[q+1]<<8
        if h>>11==0xE and h&7==x and (h>>6)&31==0:st=q;break
        if h>>8==0x20|x:break
    if st is None:continue
    for q in range(o+4,o+26,2):
        h=M[q]|M[q+1]<<8
        if h&0xf8ff==0x28ff and M[q+3]==0xd1 and M[q+2]>=0xf0:
            if o not in done:out.append((o,c))
            break
print(len(out))
# simulate register constants backwards within 60 instrs
def consts(o,end):
    r={}
    for q in range(max(0,o-240),end,2):
        h=M[q]|M[q+1]<<8
        if h>>11==9:r[h>>8&7]=struct.unpack_from('<I',M,((q+4)&~3)+(h&255)*4)[0]
        elif h>>11==6:r[h>>8&7]=(r.get(h>>8&7) or 0)+(h&255)
        elif h>>11==4:r[h>>8&7]=h&255
        elif h>>9==14: # adds rd,rs,#imm3
            if (h>>3&7) in r:r[h&7]=r[h>>3&7]+(h>>6&7)
        elif h>>8==0x46:
            s=h>>3&15;d=(h&7)|(h>>4&8)
            if s in r:r[d]=r[s]
        elif h>>11 in(0,1,2,3,13,17): r.pop(h&7,None)
    return r

import json
R=open('out/jp.gba','rb').read()
def fstart(o):
    for q in range(o,max(0,o-6000),-2):
        if M[q+1]==0xb5 and (M[q-1] in(0x47,0xbd,0) or True):return q
    return max(0,o-6000)
res={};amb=[]
for o,c in out:
    e=o
    while not((M[e]|M[e+1]<<8)&0xf8ff==0x28ff):e+=2
    f=fstart(o);base=set();imm={0}
    for lo in(f,):
        for q in range(lo,e+60,2):
            h=M[q]|M[q+1]<<8
            if h>>11==9:
                v=struct.unpack_from('<I',M,((q+4)&~3)+(h&255)*4)[0]
                if 0x8360000<=v<0x9290000:base.add(v&0x1ffffff)
    for q in range(max(f,o-30),e+2,2):
        h=M[q]|M[q+1]<<8
        if h>>11==6:imm.add(h&255)
        if h>>11==7:imm.add(-(h&255))
        if h>>9==14:imm.add(h>>6&7)
    im=set(imm)|{a+b for a in imm for b in imm}
    cd=set()
    for b in base:
        for d in im:
            for k in(0,1):
                a=b+d-k
                if 0<=a and M[a]==c and M[a-1] in(0,0xff) and (a%4==0 or M[a-1]==0xff):cd.add(a)
    ch=[a for a in cd if R[a]!=c]
    if len(cd)>=1 and len(ch)==len(cd) and len({R[a] for a in ch})==1:res[o]=min(ch)
    elif ch:amb.append((hex(o),ENG[c],[(hex(a),(dec(M,a) or ('?',))[0][:16]) for a in cd][:5]))
    elif not cd:amb.append((hex(o),ENG[c],'none'))
json.dump({hex(k):v for k,v in res.items()},open('fold2.json','w'))
print('auto',len(res),'amb',len(amb))
for k,v in list(res.items()):print(hex(k),(dec(M,v) or ('?',))[0][:14],end=' | ')
print()
for x in amb:
    if x[1] not in '?-':print(x)
print('LV',[(hex(o),) for o,c in out if c==0x34])
print('N',[(hex(o)) for o,c in out if c==0xc8])
