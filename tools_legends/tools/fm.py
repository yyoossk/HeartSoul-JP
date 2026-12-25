# masked function matching EN -> legends
import re,sys,numpy as np,collections
E=open('../up/hnsx/pokehns.gba','rb').read();M=open('out/m9.gba','rb').read()
sy=[]
for l in open('en.sym'):
    f=l.split()
    if len(f)<6 or f[2]!='FUNC':continue
    a=int(f[0],16);sz=int(f[1])
    if a>>24 in(8,9) and sz>=8:sy.append((a&~1,sz,f[5]))
sy=sorted(set(sy));print('funcs',len(sy))
def tokens(d,o,sz):
    """mask: BL pairs, pc-relative-pool words (pointers)"""
    b=bytearray(d[o:o+sz]);m=bytearray(b'\1'*sz)
    pool=set()
    i=0
    while i+1<sz:
        if i in pool: i+=2;continue
        h=b[i]|b[i+1]<<8
        if h>>11==9: # ldr pc
            t=((o+i+4)&~3)+(h&255)*4-o
            if t+4<=sz:
                pool.add(t);pool.add(t+2)
                w=int.from_bytes(b[t:t+4],'little')
                if (w>>24) in(2,3,8,9):
                    m[t:t+4]=b'\0'*4
        elif h>>11==0x1e and i+3<sz and (b[i+3]>>3)&0x1c in(0x18,0x1c) and (b[i+3]>>3)>=0x1c:
            m[i:i+4]=b'\0'*4;i+=4;continue
        i+=2
    return bytes(b),bytes(m)
res={};amb=0
code_lim=0x400000
for a,sz,n in sy:
    o=a&0x1ffffff
    b,m=tokens(E,o,sz)
    # longest unmasked run
    runs=[(len(x.group()),x.start()) for x in re.finditer(b'\1+',m)]
    if not runs:continue
    L,s=max(runs)
    if L<8: continue
    pat=b[s:s+L];hits=[];p=M.find(pat)
    while p>=0 and len(hits)<200:
        q=p-s
        if q>=0 and q%2==0 and all(M[q+i]==b[i] for i in range(sz) if m[i]):hits.append(q)
        p=M.find(pat,p+1)
    if len(hits)==1:res[n,a]=hits[0]
    elif hits:amb+=1
print('unique',len(res),'ambiguous',amb,'size matched',sum(sz for a,sz,n in sy if (n,a) in res),'of',sum(s for _,s,_ in sy))
import pickle;pickle.dump(res,open('fm.pkl','wb'))
ds=collections.Counter()
for (n,a),h in sorted(res.items(),key=lambda x:x[0][1])[::400]:print(hex(a),hex(h),n)
