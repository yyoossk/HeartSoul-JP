import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('out/jp.gba','pr','/tmp/adv_%s_last.ss'%sys.argv[1]);s.do('10 '+sys.argv[2]);s.sheet(6)
if len(sys.argv)>3:s.g.save_state('/tmp/adv_%s_last.ss'%sys.argv[1])
