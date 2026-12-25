import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t8','/home/claude/w/st7.ss')
s.do('10 UP A 120 S LEFT/40 100 S LEFT/20 120 S')
for i in range(33):s.do('A 80 S')
s.sheet(6);s.g.save_state('/home/claude/w/st8.ss')
