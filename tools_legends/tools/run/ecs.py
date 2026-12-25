import sys;src=open('/home/claude/w/tools/run/hr.py').read().split("f=sy['gSaveBlock1Ptr']")[0]
exec(src)
s.i=[] if hasattr(s,'i') else None
def cbk():return hex(g.r32(sy['gMain']+4))
sb=g.r32(sy['gSaveBlock1Ptr'])
import subprocess
g.cmd('call','%X'%(sy['DoEasyChatScreen']|1),'5 203F800 %X 3'%(sy['CB2_ReturnToField']|1));g.run(200)
s.do(sys.argv[3]);s.sheet(4)
