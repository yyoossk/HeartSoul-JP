"""図鑑を全部うめ、道具をいろいろ持った状態を作り、スタートメニューの各項目を開いた状態を保存する: rich.py → /tmp/rr_<項目>_<rom>.ss"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from adv import *
N=['debug','dex','dexnav','party','bag','gear','card','save','opt']
def dexall(g,sb1):
    C=sb1+0x3a7f;b=g.read(sb1,0x3b20)
    n=0xBF
    for a in(C-n,C):
        for k in range(129):g.w8(a+k,255)
    return n
if __name__=='__main__':
    for rom in('jp','m9'):
        b=Bot(rom,None,'rr'+rom);g=b.g;g.load_state('/tmp/adv_a_last.ss');b.settle(20000,'A');b.run(60)
        print(rom,'図鑑のバイト数',dexall(g,b.sb()))
        g.save_state('/tmp/rr_field_%s.ss'%rom)
        for i,n in enumerate(N):
            g.load_state('/tmp/rr_field_%s.ss'%rom);b.press('START',50)
            for q in range(i):b.press('DOWN',10)
            b.press('A',200);g.save_state('/tmp/rr_%s_%s.ss'%(n,rom))
