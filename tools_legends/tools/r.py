import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
# r.py state keys cols [save] [rom]
s=W('/home/claude/w/out/%s.gba'%(sys.argv[5] if len(sys.argv)>5 else 'jp'),'r','/home/claude/w/'+sys.argv[1]);s.do(sys.argv[2]);s.sheet(int(sys.argv[3]))
if len(sys.argv)>4 and sys.argv[4]!='-':s.g.save_state('/home/claude/w/'+sys.argv[4])
