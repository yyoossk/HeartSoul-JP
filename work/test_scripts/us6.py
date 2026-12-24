import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/regm/rom.elf'
from bot import Bot
sav,area,out=sys.argv[1],sys.argv[2],sys.argv[3]; os.makedirs(out,exist_ok=True)
shutil.copy(sav,out+'/c.sav')
b=Bot('/tmp/regm/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
print('at',mapid(),b.player(),flush=True)
for i in range(4): b.cmd('p U 16'); b.wait(10)
for i in range(60):
    b.press('A',2,20); b.shot_now('ent')
    if mapid()!='MAP_SAFARI_ZONE_GATE_SAFARI_ZONE_ENTRANCE_HNS' and b.in_overworld() and not b.busy(): break
b.wait(60); b.shot_now('in')
print('in',mapid(),b.player(),'balls',b.r8(b.S['gNumSafariBalls']),'steps',b.r16(b.S['gSafariZoneStepCounter']),flush=True)
b.go_map(area); print('area',mapid(),b.player(),flush=True)
gt=b.grass_tiles(); x,y,_=b.player()
pairs=[(a,c) for a,c in gt if (a+1,c) in gt]; pairs.sort(key=lambda t: abs(t[0]-x)+abs(t[1]-y))
if pairs: b.goto([pairs[0]])
names={v:n for n,v in b.S.items()}
ok2={'CB2_Overworld','BattleMainCB2','CB2_HandleStartBattle','CB2_EndSafariBattle','CB2_BagMenuRun','CB2_InitBattle','CB2_ReturnToField','CB2_LoadMap','CB2_LoadMap2'}
for rnd in range(1):
  for k in range(80):
    b.cmd('p R 16'); b.cmd('p L 16')
    if b.in_battle(): break
  print('battle',b.in_battle(),hex(b.r32(b.S['gBattleTypeFlags'])),flush=True)
  for k in range(150):
    b.wait(10)
    if k%3==0: b.shot_now('b%d'%rnd)
    if k>15 and k%6==0: b.press('A',2,10)
    c=b.cb2()
    if k==20: print('BM',[(b.r16(b.S['gBattleMons']+136*i), b.r16(b.S['gBattleMons']+136*i+32)) for i in range(4)], 'party', [b.r16(b.S['gPlayerParty']+0x64*i) for i in range(6)],flush=True)
    if k%15==0: print(rnd,k,[n for n,v in b.S.items() if v==c][:1],mapid(),flush=True)
    if b.in_overworld() and k>30: break
    if names.get(c) not in ok2: print('ODD',names.get(c,hex(c)),flush=True)
print('end',hex(b.cb2()),mapid())
os._exit(0)
