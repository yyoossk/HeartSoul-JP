import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','t15','/home/claude/w/st18.ss')
s.do('B 60 B 60 START 60 UP*3 S DOWN*0 A 90 S A 60 S A 120 S RIGHT 60 S RIGHT 60 S A 40 S B 40 B 90 B 60 B 60')
s.do('DOWN A 100 S RIGHT 40 S RIGHT 40 S RIGHT 40 S B 90 DOWN A 100 S A 90 S B 90 B 90 S B 60 START 60 S')
s.sheet(5)
