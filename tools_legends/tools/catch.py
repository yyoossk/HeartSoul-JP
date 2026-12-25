# catch.py: マスターボールで つかまえる流れ
import sys;sys.path.insert(0,'/home/claude/w/tools')
from wb import wild
MB=b'\x1a\x00\x80\x04\x00\x1a\x01\x80\x05\x00\x09\x00'
def aim(s):
    g=s.g;g.hold('L');g.run(6);g.hold('L,UP');g.run(6);g.hold('L');g.run(6);g.hold('none');g.run(20);s.do('A 30')
