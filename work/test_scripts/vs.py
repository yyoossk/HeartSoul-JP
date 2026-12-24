import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out=sys.argv[2]; os.makedirs(out,exist_ok=True); shutil.copy(sys.argv[1],out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and i>60: break
    b.press('A' if i<60 else 'B',2,20)
for k in range(6): b.press('B',2,20)
b.wait(60)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
def warp(area,x,y):
    n,g=b.mapid[area]; sb1=b.r32(b.S['gSaveBlock1Ptr'])
    b.cmd('w16 %x %x'%(sb1+4,x)); b.cmd('w16 %x %x'%(sb1+6,y))
    b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,x)); b.cmd('w16 %x %x'%(sb1+14,y))
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
warp(sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
if len(sys.argv)>6: b.go_map(sys.argv[6]); b.handle_busy()
if len(sys.argv)>8: b.goto([(int(sys.argv[7]),int(sys.argv[8]))]); b.handle_busy()
print('at',mapid(),b.player(),'objs',[(o['lid'],o['x'],o['y']) for o in b.objects()],flush=True)
sb1=b.r32(b.S['gSaveBlock1Ptr']); b.cmd('w16 %x %x'%(sb1+0x49A,714))
b.shot_now('before')
b.press('s',2,10)
for i in range(30):
    b.wait(10); b.shot_now('v')
b.press('A',2,30); b.wait(30)
for k in range(4): b.cmd('p U 16'); b.wait(20); b.shot_now('walk')
for i in range(40):
    b.wait(10)
    if b.in_battle(): print('BATTLE',flush=True); b.shot_now('battle'); break
os._exit(0)
