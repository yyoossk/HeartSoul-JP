import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t4')
s.do('400 START 150 S START 150 A 200 A 90 A 90')
s.do('DOWN A RIGHT*7 UP A START 30 A 120 A 120 A 120 A 100 A 100 A 100 A 100 START 60 R 60 S R 60 S R 60 S R 60 S R 60 S')
for i in range(20):s.do('START 30 A 100 S')
s.sheet(5)
s.g.save_state('/home/claude/w/st4.ss')
