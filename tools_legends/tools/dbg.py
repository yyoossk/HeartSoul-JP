import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','d','/home/claude/w/st18.ss')
s.do('B 60 B 60 START 60');s.g.save_state('/tmp/a.ss')
s.do('A 90 S');s.sheet(1)
import collections
c=set()
for base,n in((0x02000000,0x40000),(0x03000000,0x8000)):
    d=s.g.read(base,n);p=d.find(b'\x34\xa6')
    while p>=0:print(hex(base+p),d[max(0,p-8):p+12].hex());c.add(base+p);p=d.find(b'\x34\xa6',p+1)
