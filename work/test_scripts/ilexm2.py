import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/kitwt/pokehns.elf'
from bot import Bot
out=sys.argv[1]; v=int(sys.argv[2]); os.makedirs(out,exist_ok=True); shutil.copy('/tmp/us/u.sav',out+'/c.sav')
b=Bot('/tmp/kitwt/pokehns.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and i>60: break
    b.press('A' if i<60 else 'B',2,20)
for k in range(6): b.press('B',2,20)
b.wait(60)
b.set_var('VAR_ILEX_FOREST_FARFETCHD',v); b.clear_flag('FLAG_HIDE_ILEX_FOREST_KIMONO')
print('pre',b.var('VAR_ILEX_FOREST_FARFETCHD'),b.flag('FLAG_HIDE_ILEX_FOREST_KIMONO'),flush=True)
n,g=b.mapid['MAP_ILEX_FOREST_HNS']; sb1=b.r32(b.S['gSaveBlock1Ptr']); x,y=52,9
for o,val in ((4,x),(6,y)): b.cmd('w16 %x %x'%(sb1+o,val))
b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,x)); b.cmd('w16 %x %x'%(sb1+14,y))
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
print('post',b.var('VAR_ILEX_FOREST_FARFETCHD'),b.flag('FLAG_HIDE_ILEX_FOREST_KIMONO'),b.maps.get(b.mapkey(),{}).get('id'),flush=True)
for k in range(10): b.press('B',2,20)
b.set_var('VAR_ILEX_FOREST_FARFETCHD',3); b.clear_flag('FLAG_HIDE_ILEX_FOREST_KIMONO')
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
print('post2',b.var('VAR_ILEX_FOREST_FARFETCHD'),b.flag('FLAG_HIDE_ILEX_FOREST_KIMONO'),flush=True)
print('objs',[(o['lid'],o['x'],o['y']) for o in b.objects()],flush=True)
b.cmd('p R 16'); b.wait(20); b.shot_now('a')
b.press('A',2,10)
for i in range(30):
    b.wait(20); b.shot_now('t'); b.press('A',2,10)
print('var',b.var('VAR_ILEX_FOREST_FARFETCHD'),'hide',b.flag('FLAG_HIDE_ILEX_FOREST_KIMONO'),'busy',b.busy(),flush=True)
os._exit(0)
