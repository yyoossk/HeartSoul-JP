import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','t2')
s.do('400 START 150 START 150 A 200 A 90 A 90 S')
s.do('RIGHT*2 A S RIGHT*9 S RIGHT*3 S RIGHT*1 S A 20 S SELECT 60 S DOWN A S START 30 S')
s.do('A 120 S A 120 S A 120 S A 120 S A 100 A 100 A 100 S START 60 S R 60 S R 60 S R 60 S R 60 S START 60 S A 90 S A 90 S A 90 S')
s.sheet(5)
s.g.save_state('/home/claude/w/st2.ss')
