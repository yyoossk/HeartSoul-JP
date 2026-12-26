R=open('/home/claude/fr/frj.gba','rb').read()
import struct
def dots(b): return ''.join(str(d) for d,m in ((1,1),(2,4),(3,0x10),(4,2),(5,8),(6,0x20)) if b&m) or '-'
RES={}
for name,start in (('ember',0x16c8ab),('dotted',0x16d8ee)):
    a=start; out=[]
    while True:
        op=R[a]
        if op==0x16: a+=5
        elif op==0x04: a+=5
        elif op==0x78:
            p=struct.unpack_from('<I',R,a+1)[0]&0x1ffffff; a+=5
            fmt=R[p:p+6]; s=[];q=p+6
            while R[q]!=0xff: s.append(R[q]);q+=1
            out.append((fmt,s))
        else: print(name,'stop op',hex(op),R[a:a+16].hex(' ')); break
    RES[name]=out
    for f,s in out: print(f.hex(),' '.join(dots(x) for x in s))
    print()
import pickle; pickle.dump(RES,open('/tmp/aud2/jpbr.pkl','wb'))
