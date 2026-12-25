import struct,re,collections
E=open('/home/claude/up/hnsx/pokehns.gba','rb').read();M=open('/home/claude/w/out/m9.gba','rb').read()
def syms(f):
    r=collections.OrderedDict();by={}
    cur=''
    for l in open(f):
        x=l.split()
        if len(x)==5 or len(x)<6:continue
        if x[2]=='FILE':cur=x[5];continue
        try:a=int(x[0],16);s=int(x[1],0)
        except:continue
        if x[2] in('SECTION',) or x[5].startswith('$'):continue
        k=(cur if x[3]=='LOCAL' else '',x[5])
        r[k]=(a,s,x[2])
    return r
def byname(r):
    o={}
    for (f,n),v in r.items():o.setdefault(n,v)
    return o
def refs(d,t,al=4):
    b=struct.pack('<I',t);o=[];p=d.find(b)
    while p>=0:
        if p%al==0:o.append(p)
        p=d.find(b,p+1)
    return o
from capstone import *
md=Cs(CS_ARCH_ARM,CS_MODE_THUMB)
def dis(d,o,n):
    for i in md.disasm(d[o:o+n],0x8000000+o):print('%x: %-10s %s %s'%(i.address,i.bytes.hex(),i.mnemonic,i.op_str))
def bl_index(d,lo,hi):
    ix=collections.defaultdict(list)
    import numpy as np
    h=np.frombuffer(d[lo:hi],'<u2').astype(np.int64)
    a=h[:-1];b=h[1:]
    k=np.flatnonzero(((a>>11)==0x1e)&((b>>11)==0x1f))
    off=((a[k]&0x7ff)<<12)|((b[k]&0x7ff)<<1)
    off=np.where(off&0x400000,off-0x800000,off)
    for i,t in zip((k*2+lo).tolist(),(k*2+lo+4+off).tolist()):ix[t].append(i)
    return ix
