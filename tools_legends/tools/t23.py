import sys;sys.path.insert(0,'/home/claude/w/tools')
from walk import W
s=W('/home/claude/w/out/jp.gba','r','/home/claude/w/st20.ss')
print(s.pos(),[hex(s.g.r32(0x20009b8+4*i)) for i in range(12)])
s.warp('CherrygroveCity_PokemonCenter_hns',7,6);s.shot();print(s.pos());s.do('A 60 S');s.sheet(4)
