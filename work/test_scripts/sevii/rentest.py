import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
def vget(t,v):
    t.script(b'\x19'+struct.pack('<HH',0x800D,v)); t.g.run(3); return t.g.r16(sy['gSpecialVar_Result'])
def fget(t,f):
    return int(t.g.call(sy['FlagGet']|1,f).split()[0],16)&1
import re
import glob
src=''.join(open(p).read() for p in glob.glob('/home/claude/sf/include/constants/flags*.h'))
F={m.group(1):int(m.group(2),16) for m in re.finditer(r'#define (\w+) +0x([0-9A-Fa-f]+)',src)}
mp=sys.argv[1]; fl=[F[x] for x in sys.argv[2:]]
res={}
for n in range(int(12)):
    t=T(); g=t.g; g.run(13*n+1)
    t.script(t.sv(0x411A,1500)+t.warp(mp,0)); g.run(300)
    k=tuple(fget(t,f) for f in fl); res[k]=res.get(k,0)+1
    if n==0: print('var after',vget(t,0x411A),'loc',t.loc())
print(res)
