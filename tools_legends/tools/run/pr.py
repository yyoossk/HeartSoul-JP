import sys;sys.path.insert(0,'/home/claude/w/tools')
from play import S
s=S('out/jp.gba','pr','/tmp/adv_%s_last.ss'%sys.argv[1]);s.do('10 S '+sys.argv[2]);s.sheet(6)
