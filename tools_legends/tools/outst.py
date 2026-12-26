"""外（30ばんどうろ）に出て、メニューの項目を開いた状態を作る"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from tour import *
import adv
def out(rom,mp,x,y,tag):
    b=boot(rom,'out'+tag,'/tmp/rr_field_%s.ss'%rom);g=b.g
    b.script(sp(0)+b'\x39'+bytes([*adv.MP[mp],255])+h16(x)+h16(y)+b'\x27\x02');g.run(500);g.save_state('/tmp/o_%s_%s.ss'%(tag,rom));return b,g
if __name__=='__main__':
    for rom in('jp','m9'):
        b,g=out(rom,'Route30_hns',int(sys.argv[1]),int(sys.argv[2]),'r30');g.shot('/tmp/o_%s.png'%rom)
        for i,n in((2,'dexnav'),(3,'party')):
            g.load_state('/tmp/o_r30_%s.ss'%rom)
            g.hold('START');g.run(4);g.hold('none');g.run(50)
            for q in range(i):g.hold('DOWN');g.run(4);g.hold('none');g.run(10)
            # カーソルは前の場所をおぼえているので一番上から
            g.hold('A');g.run(4);g.hold('none');g.run(240);g.save_state('/tmp/o_%s_%s.ss'%(n,rom));g.shot('/tmp/o_%s_%s.png'%(n,rom))
