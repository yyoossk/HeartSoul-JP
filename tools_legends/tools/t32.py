import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('/home/claude/w/out/jp.gba','new')
s.do('400 START 150 START 150 S A 200 S'+' A 90 S'*22);s.sheet(6)
