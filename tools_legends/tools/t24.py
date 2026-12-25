import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','ga','/home/claude/w/st20.ss')
def give(up,ten):
    s.do(('B 40 START 60 UP*4 A 60 DOWN*2 A 60 A 60 UP*%d A 60 RIGHT UP*%d S A 60 A 60 A 60 A 60 A 60 A 60 A 60 S'+' A 60'*26+' S B 60 S B 60 B 60')%(up,ten))
give(6-1,5)   # ヒトカゲ系
s.do('START 60 A 60 DOWN*2 A 60 DOWN A 100 S B 40 B 40 B 40')
s.do('START 60 DOWN A 90 S B 90 B 60')
s.do('START 60 UP S A 60 S B 60 B 60')
s.g.save_state('st22.ss');s.sheet(4)
