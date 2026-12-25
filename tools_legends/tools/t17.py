import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','t17','/home/claude/w/st18.ss')
s.do('B 60 B 60 START 60 A 90 S A 60 A 120 S RIGHT 60 S B 90 B 60 B 90 B 60')
s.do('START 60 DOWN*3 A 100 S')
s.sheet(4)
s=W('/home/claude/w/out/m9.gba','t17b','/home/claude/w/st18.ss')
s.do('B 60 B 60 START 60 A 90 S A 60 A 120 S RIGHT 60 S B 90 B 60 B 90 B 60 START 60 DOWN*3 A 100 S')
s.sheet(4)
