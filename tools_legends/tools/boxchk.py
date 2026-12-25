import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from play import S
for t in sys.argv[1:]:
    s=S('/home/claude/w/out/jp.gba','x',t);g=s.g;b=g.r32(0x3003f80);b+=4;m=g.read(b,0x8340)
    def ok(o):
        x=m[o:o+80];p,q=struct.unpack_from('<II',x);k=p^q;d=[struct.unpack_from('<I',x,32+4*i)[0]^k for i in range(12)]
        return p!=0 and sum(((y&0xffff)+(y>>16)) for y in d)&0xffff==struct.unpack_from('<H',x,28)[0]
    print(t,hex(b),[sum(ok(80*(30*k+i)) for i in range(30)) for k in range(14)]);print(m[:80].hex(' ',4));print(m[80*70:80*71].hex(' ',4))
