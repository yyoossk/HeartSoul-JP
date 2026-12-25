import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
def cyc():return W('/home/claude/w/out/jp.gba','t16','/home/claude/w/st18.ss')
s=cyc()
s.do('B 60 B 60 START 60 DOWN A 90 S A 60 A 120 S RIGHT 60 S RIGHT 60 S A 40 S B 40 B 90 B 60 B 60')
s.do('START 60 DOWN A 100 S RIGHT 40 S RIGHT 40 S RIGHT 40 S B 90 B 60 START 60 DOWN A 200 S A 90 S B 90 B 90 B 90 B 60 START 60 DOWN S A 100 S A 90 S B 90 B 60 START 60 DOWN A 60 S A 60 S A 200 S')
s.sheet(5)
