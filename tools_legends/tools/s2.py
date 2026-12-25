import sys;sys.path.insert(0,'/home/claude/heartsoul-jp/tools_hns/harness');sys.path.insert(0,'tools')
from gba import GBA
# break on RenderText font function: scan IWRAM/heap for template currentChar pointer into text
g=GBA('out/m9.gba');g.run(400)
for i in range(3):g.press('START');g.run(150)
g.press('A');g.run(20)
import struct
for t in range(60):
    g.run(2)
    d=g.read(0x02000000,0x40000);e=g.read(0x03000000,0x8000)
    for base,b in((0x02000000,d),(0x03000000,e)):
        for o in range(0,len(b)-0x34,4):
            v=struct.unpack_from('<I',b,o)[0]
            if 0x08470000<=v<0x08471000:print(t,hex(base+o),b[o:o+0x34].hex())
    if t>8:break
g.close()
