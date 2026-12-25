import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
k=sys.argv[1]
s=W('/tmp/jp_ball.gba','k'+k,'/home/claude/w/st26.ss');s.do('700')
if k=='bag':s.do('R 60 S RIGHT 60 S RIGHT 60 S B 60 S B 60 SELECT 60 S B 60 S B 60 S')
if k=='thr':s.do('A 60 A 90 60 A 90 90 L 60 S A 60 S 60 S 60 S 60 S 60 S 60 S 60 S A 90 S A 90 S A 90 S A 90 S A 90 S')
if k=='thr2':s.do('L 60 S A 60 S 60 S 60 S L 60 A 90 S 60 S 60 S 60 S A 90 S A 90 S A 90 S A 90 S A 90 S')
s.sheet(4)
