import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out='/tmp/t7/dowse'; os.makedirs(out,exist_ok=True)
shutil.copy('/tmp/pg/k/cur.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
key=b.r32(b.r32(b.S['gSaveBlock2Ptr'])+172)&0xffff
KI=b.sb1()+1380+944
for slot in range(40):
    if b.r16(KI+slot*4)==0:
        b.cmd('w16 %x %x'%(KI+slot*4,712)); b.cmd('w16 %x %x'%(KI+slot*4+2,1^key)); break
print('slot',slot)
b.set_flag('FLAG_KJ_HIDE_ROUTE_16_SNORLAX'); b.go_map('MAP_ROUTE16'); b.goto([(31,13)]); print('at',mapid(),b.player(),'flag',b.flag('FLAG_KJ_HIDDEN_ITEM_ROUTE16_LEFTOVERS'))
b.press('START',2,30)
for k in range(3): b.press('DOWN',2,10)
b.press('A',2,90)
for k in range(5): b.press('RIGHT',2,30)
for k in range(slot): b.press('DOWN',2,10)
b.shot_now('sel'); b.press('A',2,30); b.shot_now('menu'); b.press('A',2,10)
for k in range(30): b.wait(20); b.shot_now('u')
for k in range(6): b.press('A',2,40); b.shot_now('v')
print('flag after',b.flag('FLAG_KJ_HIDDEN_ITEM_ROUTE16_LEFTOVERS'),'busy',b.busy())
os._exit(0)
