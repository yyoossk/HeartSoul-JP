import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t1')
s.do('400 S START 150 START 150 S A 200 S')
for i in range(17):s.do('A 90 S')
s.sheet(5)
s.g.save_state('/home/claude/w/st1.ss')
