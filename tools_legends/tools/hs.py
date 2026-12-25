import sys;sys.path.insert(0,'/home/claude/w/tools')
from sc import run
from boss import give,H
from wb import slot
V=int(sys.argv[4],16)
def go(rom,fol,tag):
    sc=slot(0,fol,70)+slot(1,150,100,None,[94,58,85,105])+slot(2,143,100)+b'\x16'+H(V,2)+b'\x2a'+H(0x3d)+b'\x2a'+H(0x3e)+b'\x39'+bytes([24,49,255])+H(10,14)+b'\x27\x02'
    s=run(tag,sc,rom);s.do('300 S UP/40 60 S');return s
if __name__=='__main__':
    rom,fol,tag=sys.argv[1],int(sys.argv[2]),sys.argv[3];s=go(rom,fol,tag)
    for i in range(48):s.do('A 60')
    s.do('B 60 B 60 B 60');s.i=[]
    for _ in range(5):s.step('UP')
    s.do('60 S');s.g.save_state('/tmp/hoo_%s.ss'%tag);s.do(' A 60 S'*23);print(s.pos());s.sheet(8)
