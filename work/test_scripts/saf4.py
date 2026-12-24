import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
sav,area,out=sys.argv[1],sys.argv[2],sys.argv[3]; os.makedirs(out,exist_ok=True)
shutil.copy(sav,out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
print('gate',b.var('VAR_SAFARI_ZONE_GATE_STATE'),'saf',b.var('VAR_SAFARI_ZONE_STATE'),flush=True)
b.set_var('VAR_SAFARI_ZONE_GATE_STATE',4)
n,g=b.mapid['MAP_SAFARI_ZONE_GATE_SAFARI_ZONE_ENTRANCE_HNS']; sb1=b.r32(b.S['gSaveBlock1Ptr'])
b.cmd('w16 %x 9'%(sb1+4)); b.cmd('w16 %x 5'%(sb1+6))
b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x 9'%(sb1+12)); b.cmd('w16 %x 5'%(sb1+14))
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
print('at',mapid(),b.player(),flush=True); b.shot_now('gate')
for i in range(4): b.cmd('p U 16'); b.wait(10)
for i in range(60):
    b.press('A',2,20)
    if mapid()!='MAP_SAFARI_ZONE_GATE_SAFARI_ZONE_ENTRANCE_HNS' and b.in_overworld() and not b.busy(): break
b.wait(60); b.shot_now('in')
print('in',mapid(),b.player(),'balls',b.r8(b.S['gNumSafariBalls']),'steps',b.r16(b.S['gSafariZoneStepCounter']),flush=True)
b.go_map(area); print('area',mapid(),b.player(),flush=True)
gt=b.grass_tiles(); x,y,_=b.player()
pairs=[(a,c) for a,c in gt if (a+1,c) in gt]; pairs.sort(key=lambda t: abs(t[0]-x)+abs(t[1]-y))
if pairs: b.goto([pairs[0]])
for rnd in range(4):
  for k in range(80):
    b.cmd('p R 16'); b.cmd('p L 16')
    if b.in_battle(): break
  print('battle',b.in_battle(),hex(b.r32(b.S['gBattleTypeFlags'])),flush=True)
  for k in range(150):
    b.wait(10)
    if k%3==0: b.shot_now('b%d'%rnd)
    if k>15 and k%6==0: b.press('A',2,10)
    c=b.cb2()
    if k%15==0: print(rnd,k,[n for n,v in b.S.items() if v==c][:1],mapid(),flush=True)
    if b.in_overworld() and k>30: break
print('end',hex(b.cb2()),mapid())
os._exit(0)
