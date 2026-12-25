import struct
exec(open('/home/claude/fr/jptext.py').read().split('# --- pokefirered')[0])
N=len(R); hits=[]
for a in range(0x100000,N-60):
    sp=struct.unpack_from('<24H',R,a)
    if not all(x<0x3000 or x==0xFFFF for x in sp): continue
    if sum(1 for i in range(4) if sp[i*6+5]==0xFFFF)<2: continue
    if sum(1 for x in sp if x!=0xFFFF)<8: continue
    col=R[a-1]; cls=R[a-2]
    if col>3: continue
    nm=R[a-2-8:a-2]
    if 0xFF not in nm: continue
    hits.append(a)
print(len(hits))
for a in hits[:12]:
    nm=R[a-10:a-2]; st=a-10
    t=decode(st)[0] if True else ''
    print(hex(a), nm.hex(), t[:20])
