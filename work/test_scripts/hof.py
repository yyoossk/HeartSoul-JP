import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out=sys.argv[1]; os.makedirs(out,exist_ok=True); shutil.copy('/tmp/us/u2.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and i>60: break
    b.press('A' if i<60 else 'B',2,20)
for k in range(6): b.press('B',2,20)
b.wait(60)
b.set_var('VAR_COMPLETED_LUGIA',3); b.set_var('VAR_COMPLETED_HO_OH',3)
b.clear_flag('FLAG_CAUGHT_LUGIA'); b.clear_flag('FLAG_CAUGHT_HO_OH'); b.clear_flag('FLAG_IS_CHAMPION'); b.set_flag('FLAG_HIDE_LUGIA'); b.set_flag('FLAG_HIDE_HO_OH')
b.set_var('VAR_LEAGUE_STATE',6)
print('before',b.var('VAR_COMPLETED_LUGIA'),b.var('VAR_COMPLETED_HO_OH'),'johto',b.flag('FLAG_KJ_JOHTO_STARTED'),flush=True)
n,g=b.mapid['MAP_POKEMON_LEAGUE_HALL_OF_FAME_HNS']; sb1=b.r32(b.S['gSaveBlock1Ptr']); x,y=5,11
for o,v in ((4,x),(6,y)): b.cmd('w16 %x %x'%(sb1+o,v))
b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,x)); b.cmd('w16 %x %x'%(sb1+14,y))
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
names={v:k for k,v in b.S.items()}
for i in range(200):
    b.press('A',2,20)
    if b.var('VAR_COMPLETED_LUGIA')!=3 or b.flag('FLAG_IS_CHAMPION'): b.wait(60); break
print('after',b.var('VAR_COMPLETED_LUGIA'),b.var('VAR_COMPLETED_HO_OH'),'hide',b.flag('FLAG_HIDE_LUGIA'),b.flag('FLAG_HIDE_HO_OH'),'champ',b.flag('FLAG_IS_CHAMPION'),'cb2',names.get(b.cb2()),flush=True)
os._exit(0)
