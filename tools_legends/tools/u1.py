import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','dbg','/home/claude/w/st22.ss')
s.do('START 60 S'+' DOWN 20 S'*8)
s.sheet(5)
