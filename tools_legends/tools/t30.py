import sys;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
k=sys.argv[1];r='m9' if k[0]=='m' else 'jp'
import os
st='st22.ss'
s=run(k,bytes.fromhex('2991082994082980086c02'),r,st)
if k[1:]=='dex':
    s.do('START 60 DOWN A 120 DOWN*3 S A 120 S RIGHT 60 S RIGHT 60 S RIGHT 60 S B 90 START 60 S B 60 SELECT 90 S B 90 B 90 B 60')
if k[1:]=='nav':
    s.warp('Route29_hns',65,19);s.do('START 60 DOWN*2 A 120 S DOWN 20 S A 60 S B 90 B 60 START 60 S UP*0 DOWN*4 A 90 S DOWN*2 A 90 S A 60 S')
s.sheet(4)
