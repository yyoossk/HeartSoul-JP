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
def warp(x,y):
    n,g=b.mapid[area]; sb1=b.r32(b.S['gSaveBlock1Ptr'])
    b.cmd('w16 %x %x'%(sb1+4,x)); b.cmd('w16 %x %x'%(sb1+6,y))
    b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,x)); b.cmd('w16 %x %x'%(sb1+14,y))
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
warp(15,15)
gt=b.grass_tiles(); pairs=[(a,c) for a,c in gt if (a+1,c) in gt]
print('grass',len(pairs),pairs[:3],flush=True)
if not pairs: os._exit(0)
inner=[(a,c) for a,c in gt if all(q in gt for q in [(a+1,c),(a-1,c),(a,c+1),(a,c-1),(a+1,c+1),(a-1,c-1),(a+1,c-1),(a-1,c+1)])] or pairs
T=inner[len(inner)//2]; print("target",T,flush=True); warp(*T); b.shot_now("warped")
print('at',mapid(),b.player(),flush=True)
b.set_flag('FLAG_SYS_SAFARI_MODE'); b.cmd('w8 %x 30'%b.S['gNumSafariBalls'])
names={v:n for n,v in b.S.items()}
ok={'CB2_Overworld','BattleMainCB2','CB2_HandleStartBattle','CB2_EndSafariBattle','CB2_LoadMap','CB2_ReturnToField','CB2_ReturnToFieldLocal','CB2_ReturnToFieldContinueScriptPlayMapMusic','CB2_ReturnToFieldContinueScript','CB2_LoadMap2','CB2_InitBattle','CB2_InitBattleInternal'}
nb=0
for rnd in range(int(sys.argv[4])):
  b.cmd('w16 %x 500'%b.S['gSafariZoneStepCounter'])
  for k in range(120):
    [b.cmd('p %s 16'%d) for d in 'RLDURLUD'[ (k%2)*4:(k%2)*4+4]]
    if b.in_battle() or b.busy(): break
  if not b.in_battle():
    print('nobattle',b.player(),b.script_running(),b.busy()); b.shot_now('nb')
    for j in range(40):
      b.press('B',2,10); b.shot_now('call')
      c=b.cb2(); nm=names.get(c,hex(c))
      if nm not in ok: print('CB',nm,flush=True)
      if not b.busy(): break
    print('after call',b.player(),names.get(b.cb2()),flush=True); continue
  nb+=1; seen=set(); bad=False
  for k in range(400):
    b.wait(6); c=b.cb2(); nm=names.get(c,hex(c)); seen.add(nm)
    if nm not in ok: bad=True
    if k%5==0: b.shot_now('r%d'%rnd)
    if k>40 and k%10==0: b.cmd('p R 4'); b.cmd('p D 4'); b.press('A',2,6); b.press('A',2,6)
    if b.in_overworld() and k>30: break
  print(rnd,'seen',sorted(seen),'BAD' if bad else '',flush=True)
  if bad: break
print('battles',nb)
os._exit(0)
