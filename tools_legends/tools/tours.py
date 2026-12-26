"""tour.py で回る画面の一覧: python3 tools/tours.py 名前…（なしで全部）"""
import sys;sys.path.insert(0,'/home/claude/w/tools')
from tour import *
F='/tmp/rr_field_%s.ss'
mart=b'\x86'  # うしろに一覧の番地
def items(b,L):
    g=b.g;p='/tmp/_it.bin';open(p,'wb').write(struct.pack('<%dH'%(len(L)+1),*L,0));g.cmd('poke','203FA00',p)
def script_mart(L):
    def pre(b):items(b,L);b.script(b'\x86'+struct.pack('<I',0x203FA00)+b'\x02')
    return pre
L8=lambda a,b=0,c=0:sv(0x8004,a)+sv(0x8005,b)+sv(0x8006,c)
T_={
 'fly':('/tmp/o_party_%s.ss',b'','(RDADD)A.RRUULLLLLDDDD'),
 'pmail':('/tmp/o_party_%s.ss',b'','(RDDA)DDDA.DDAABAB'),
 'dn':('/tmp/o_dexnav_%s.ss',b'','RRDDLRRRSB'),
 'pc':(F,sp(63)+b'\x27\x02','DDDDUUUU'+'AA'+'.'+'DRDLUA'+'DDDDD'+'BB'),
 'pc_2':(F,sp(63)+b'\x27\x02','(DDA)'+'.UADDDDDDAB'),
 'pcitem':(F,sp(254)+b'\x27\x02','DDDUUUAADDBBADDABB'),
 'map':(F,sp(255)+b'\x27\x02','DDDDLLLLUUURR'),
 'clock':(F,sp(158)+b'\x27\x02','.UUA.DA'),
 'clockv':(F,sp(159)+b'\x27\x02','..'),
 'hofpc':(F,sp(267)+b'\x27\x02','ALRAB'),
 'relearn':(F,L8(0)+sp(228)+b'\x27\x02','DDRLAA.'),
 'del':(F,L8(0)+sp(224)+b'\x27\x02','DDDRLA'),
 'easy':(F,L8(0)+sp(99)+b'\x27\x02','ARDADDABB'),
 'easy2':(F,L8(4)+sp(99)+b'\x27\x02','A.DDDRRBB'),
 'volt':(F,sp(667)+b'\x27\x02','A.DRAAEAABB'),
 'roul':(F,L8(0)+sp(166)+b'\x27\x02','A.DRAAB'),
 'bpshop':(F,sp(466)+b'\x27\x02','DDDA'),'bpshop2':(F,sp(467)+b'\x27\x02','DDDDD'),'bpshop3':(F,sp(471)+b'\x27\x02','DDDDD'),'bpshop4':(F,sp(472)+b'\x27\x02','DDDDD'),
 'kurt':(F,sp(473)+b'\x27\x02','DDDDDA'),'bpball':(F,sp(470)+b'\x27\x02','DDDD'),'powder':(F,sp(478)+sp(474)+b'\x27\x02','DDDDD'),
 'linkrec':(F,sp(200)+b'\x27\x02','.'),'jump':(F,sp(432)+b'\x27\x02','.'),'dodrio':(F,sp(434)+b'\x27\x02','.'),'crush':(F,sp(520)+b'\x27\x02','.'),
 'rank':(F,L8(0)+sp(443)+b'\x27\x02','.'),'hill':(F,sp(527)+b'\x27\x02','.'),'blendrec':(F,sp(263)+b'\x27\x02','.'),
 'hof':(F,sp(618)+b'\x27\x02','(..........)(..........)(..........)(..........)AA'),
}
def item(b,L):
    '''手持ちの道具のポケット（はじめから数える）を入れかえる'''
T_.update({
 'dexinfo':('/tmp/rr_dex_%s.ss',b'','A(R)(R)LR(R)(R)(R)B'),
 'dexst':('/tmp/rr_dex_%s.ss',b'','(ARR)ADDARADRAAR(R)AB'),
 'dexsr':('/tmp/rr_dex_%s.ss',b'','EADDDDABDADDDDABDADDDABDADDDABDADDAB'),
 'dexsr2':('/tmp/rr_dex_%s.ss',b'','(EADDADAD)(DDDDDDD)A.A'),
 'dexmenu':('/tmp/rr_dex_%s.ss',b'','SDDDA'),
 'radio':('/tmp/rr_gear_%s.ss',b'','(DDDA)RRRRRRRRRRRRRRRRRRRRRRRRRRRRRR'),
 'gearcond':('/tmp/rr_gear_%s.ss',b'','(DADA)DDDDADDB'),
 'call':('/tmp/rr_gear_%s.ss',b'','(DDA)AA.AAAAAA.'),
 'call2':('/tmp/rr_gear_%s.ss',b'','(DDADDDD)ADA.R'),
 'dexnav':('/tmp/rr_dexnav_%s.ss',b'','RRDDLASAB'),
 'debug':('/tmp/rr_debug_%s.ss',b'','DDDDDD'),
 'card':('/tmp/rr_card_%s.ss',b'','AAB'),
 'save':('/tmp/rr_save_%s.ss',b'','AA..'),
 'nick':(F,L8(0)+sp(151)+b'\x27\x02','ERRRDDAAEAAEAASA'),
 'stgmove':(F,sp(63)+b'\x27\x02','(A)ADDDDAB(UU)A.DDDAB'),
 'stgitem':(F,sp(63)+b'\x27\x02','(DDDA)AA.DDAB'),
 'stgsum':(F,sp(63)+b'\x27\x02','(A)ADA.RRR'),
})
T_.update({
 'easy':(F,L8(0)+sp(98)+b'\x27\x02','A.DDADDAR.ASDDA'),
 'easy6':(F,L8(5)+sp(98)+b'\x27\x02','A.EADRRAABB'),
 'nick1':(F,L8(0)+sp(161)+b'\x27\x02','ERERDDAAEAAEAASA'),
 'nick2':(F,L8(0)+sp(162)+b'\x27\x02','ERERDDAAEAAEAASA'),
 'roul':(F,L8(0)+sp(165)+b'\x27\x02','A.DRAA.B'),
 'slot':(F,b'\x89'+h16(1)+b'\x27\x02','.EB.DAAAAA.B'),
 'blend':(F,L8(0)+sp(164)+b'\x27\x02','A.A'),
 'trade1':(F,L8(0,5)+sp(257)+sp(258)+b'\x27\x02','(..........)(............)(............)(............)(............)(............)(............)(............)(..........)A.A'),
 'boxname':(F,sp(63)+b'\x27\x02','(AU)DDADDDA..'),
 'boxwall':(F,sp(63)+b'\x27\x02','(AUA)DDADA'),
 'mark':(F,sp(63)+b'\x27\x02','(AADDD)AADADDDA'),
})
BT={
 'b1':('wild','BBRBLBSBEBrBlB'),
 'b2':('wild','DRRARDLUADDDDB'),
 'b3':('wild','A...........A......'),
 'b4':('wild2','RRDA......'),
 'evo':('evo','A..........A..A..A.A.AAA..........AAAAA'),
 'dbl':('wd','BDARA.....DA......A......EBr'),
 'evo2':('evo','BB'),
 'weak':('weak','A..........A...A...A...........'),
 'st':('st','A......DA......RA......(U)A.......E'),
 'megas':('mega','RADA.........A.......'),
 'bag':('wild','rrrrrlBrDARARA....'),
 'ball':('low','(r)RRDDA..'),
 'ball2':('low','A............'),
 'b5':('ghost','A.................'),
}
MARTS={'mart1':[1,2,3,4,20,21,22,23,24,25],'mart2':list(range(26,60))}
if __name__=='__main__':
    for n in sys.argv[1:] or [*T_,*MARTS]:
        if n in BT:tour(n,'/tmp/bs_%s_%%s.ss'%BT[n][0],b'',BT[n][1],mx=50)
        elif n in MARTS:tour(n,F,None,'ADDDUAUUARRAAB',pre=script_mart(MARTS[n]))
        else:
            st,s,k=T_[n];tour(n,st,s,k)
