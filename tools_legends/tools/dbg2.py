import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
M=open('out/m9.gba','rb').read()
v=struct.unpack_from('<I',M,((0x2cd8ca+4)&~3)+0x130)[0];print(hex(v))
s=W('/home/claude/w/out/jp.gba','d','/home/claude/w/st18.ss')
s.g.load_state('/tmp/a.ss');s.g.watch(v,v+3);s.do('A 90 A 60 A 120');s.g.wlog('/tmp/w.txt')
L=open('/tmp/w.txt').read().split('\n');print(len(L));print([l for l in L if l.lower().endswith(('34','ff34'))][:10],L[:4])
