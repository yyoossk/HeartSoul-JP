import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t7','/home/claude/w/st6.ss')
s.do('10 S DOWN/50 S RIGHT/64 S UP/50 S LEFT/30 S 60 S LEFT/30 100 S')
for i in range(17):s.do('A 90 S')
s.sheet(6);s.g.save_state('/home/claude/w/st7.ss')
