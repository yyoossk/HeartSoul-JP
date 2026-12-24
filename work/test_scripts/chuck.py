import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
mode=sys.argv[1]; out='/tmp/t7/ch_'+mode; os.makedirs(out,exist_ok=True); shutil.copy('/tmp/us/u2.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
def warp(area,x,y):
    n,g=b.mapid[area]; sb1=b.r32(b.S['gSaveBlock1Ptr'])
    b.cmd('w16 %x %x'%(sb1+4,x)); b.cmd('w16 %x %x'%(sb1+6,y))
    b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,x)); b.cmd('w16 %x %x'%(sb1+14,y))
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
if mode=='chuck':
    warp('MAP_CIANWOOD_GYM_HNS',10,4); print('at',mapid(),b.player(),flush=True)
    b.cmd('p U 16'); b.wait(20); b.cmd('p U 16'); b.wait(30)
    for i in range(60):
        b.press('A',2,20)
        if i%3==0: b.shot_now('c')
        if b.in_battle(): break
    print('battle',b.in_battle(),'hidedojo',b.flag('FLAG_HIDE_DOJO_CHUCK'),flush=True)
    b.wait(200); b.shot_now('bt')
else:
    b.set_flag('FLAG_DEFEATED_CIANWOOD_GYM'); b.set_flag('FLAG_BADGE05_GET')
    warp('MAP_MAHOGANYTOWN_HNS',17,22); print('at',mapid(),flush=True)
    for i in range(40):
        b.wait(20)
        if i%2==0: b.shot_now('m')
        if b.busy(): b.press('A',2,10)
    print('call var',b.var('VAR_TRIGGER_ELM_ROCKET_CALL'),'mahog',b.var('VAR_MAHOGANY_TOWN_STATE'),flush=True)
os._exit(0)
