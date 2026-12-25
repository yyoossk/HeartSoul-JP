import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
from PIL import Image
o=[]
for r in('m9','jp'):
    s=W('/home/claude/w/out/%s.gba'%r,'st'+r,'/home/claude/w/st26.ss');s.do('700');g=s.g;m=g.read(0x2000000,0x40000);import re;C=[x.start()+0x2000000-0x54 for x in re.finditer(b'\x05[\x00\xff]\x13\0\x13\0',m)];P=C[0]
    print([hex(x) for x in C])
    print(hex(g.r32(P+0x50)),g.r8(P+0x54),g.r16(P+0x56),g.r16(P+0x58))
    for v in(3,8,0x10,0x20,0x40):
        [g.w32(q+0x50,v) for q in C];g.run(40);s.do('B 20 S')
    for x in s.i:o.append(x)
im=Image.new('RGB',(5*240,2*60))
for i,x in enumerate(o):im.paste(x.crop((0,110,240,160)),(i%5*240,i//5*60))
im.crop((0,0,1200,120)).resize((2400,240),0).save('/home/claude/w/sh/z.png')
