import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t6','/home/claude/w/st5.ss')
s.do('S RIGHT/20 S RIGHT/20 S START 60 S A 60 S B 40 B 40 UP/60 S RIGHT/80 S UP/40 RIGHT/40 S 100 S A 100 S')
s.sheet(4);s.g.save_state('/home/claude/w/st6.ss')
