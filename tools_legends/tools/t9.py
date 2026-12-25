import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t9','/home/claude/w/st8.ss')
s.do('B 100 B 100 LEFT/50 120 S')
for i in range(40):s.do('A 70 S')
s.do('START 60 S')
s.sheet(7);s.g.save_state('/home/claude/w/st9.ss')
