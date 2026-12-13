import struct,sys
d=open(sys.argv[1],'rb').read()
L=len(d)
def P(o): return struct.unpack_from('<I',d,o)[0] if o+4<=L else 0
def isp(v): return 0x08000000<=v<0x08000000+L-32
def isa(v): return isp(v) and v%4==0
def hdr_ok(a):
    o=a-0x08000000
    lay,ev,ms,co=struct.unpack_from('<IIII',d,o)
    return isa(lay) and isa(ev) and isp(ms) and (co==0 or isa(co))
best=[]
for o in range(0,L-256,4):
    n=0
    while n<60:
        g=P(o+4*n)
        if not isa(g): break
        h=P(g-0x08000000)
        if not (isa(h) and hdr_ok(h)): break
        n+=1
    if n>=30: best.append((n,o))
best.sort(reverse=True); print([(n,hex(o)) for n,o in best[:5]])
