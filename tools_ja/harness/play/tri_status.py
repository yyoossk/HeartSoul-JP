# scen_hns.py の py コマンドで よむ: py exec(open('tri_status.py').read())
# いまの マップ・いち・てもちの かず、ミシロまわりの すすみぐあい、まわりの ひとを だす
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath('tri_status.py')))
from ev_hns import ev
V=lambda n: int(g.call(SYM['VarGet']|1,ev(n)).split()[0],16)
print('map',curmap(),ppos(),'party',g.r8(SYM['gPlayerPartyCount']))
for n in ['VAR_NEWBARKTOWN_LABSTATE','VAR_LITTLEROOT_TOWN_STATE','VAR_ROUTE101_STATE','VAR_BIRCH_LAB_STATE','VAR_LITTLEROOT_RIVAL_STATE','VAR_LITTLEROOT_INTRO_STATE']:
    print(n,V(n))
for i in range(16):
    ob=SYM['gObjectEvents']+i*0x24
    if g.r8(ob)&1: print(' obj',i,'pos',g.r16(ob+0x10)-7,g.r16(ob+0x12)-7,'facing',g.r8(ob+0x18)&0xF,'lid',g.r8(ob+8))
