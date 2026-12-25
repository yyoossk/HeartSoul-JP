import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t11','/home/claude/w/st9.ss')
s.do('10 S A 40 DOWN*2 A 40 A 60 S A 60 S')
for i in range(12):s.do('A 60 S')
s.do('B 60 S B 60 S START 60 S')
s.sheet(6);s.g.save_state('/home/claude/w/st11.ss')
