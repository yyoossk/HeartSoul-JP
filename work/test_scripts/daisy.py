import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out='/tmp/t7/daisy'; os.makedirs(out,exist_ok=True); shutil.copy(sys.argv[1],out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
print('champ',b.flag('FLAG_KJ_KANTO_CHAMPION'),'johto',b.flag('FLAG_KJ_JOHTO_STARTED'))
b.set_flag('FLAG_KJ_KANTO_CHAMPION'); b.set_var(0x4084,600)
n,g=b.mapid['MAP_PALLET_TOWN_RIVALS_HOUSE']; sb1=b.r32(b.S['gSaveBlock1Ptr'])
for o,v in [(4,5),(6,6)]: b.cmd('w16 %x %x'%(sb1+o,v))
b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x 5'%(sb1+12)); b.cmd('w16 %x 6'%(sb1+14))
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
print(b.player(), [(o['x'],o['y'],o['lid']) for o in b.objects()])
b.set_var(0x4084,600)
d=[o for o in b.objects() if o['lid']==1]
if d: b.talk_at(d[0]['x'],d[0]['y'])
seq='AAAAAAAAAAAAAAAAAAAAAAAAAAA'
for i in range(40):
    b.press('A',2,50); b.shot_now('d')
os._exit(0)
