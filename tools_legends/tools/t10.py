import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t10','/home/claude/w/st9.ss')
s.do('10 A 40 DOWN A 40 S DOWN*7 S B 30 DOWN A 40 S DOWN*7 S B 30 DOWN*2 A 40 S DOWN*7 S B 30 DOWN A 40 S DOWN*7 S')
s.sheet(4)
