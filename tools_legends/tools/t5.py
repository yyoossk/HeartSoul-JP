import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t5','/home/claude/w/st4.ss')
s.do('R 100 S')
for i in range(29):s.do('A 110 S')
s.sheet(6)
s.g.save_state('/home/claude/w/st5.ss')
