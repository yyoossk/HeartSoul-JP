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
n,g=b.mapid[area]; sb1=b.r32(b.S['gSaveBlock1Ptr']); W=sb1+8; P=sb1+4
b.cmd('w16 %x %x'%(P,int(sys.argv[4]))); b.cmd('w16 %x %x'%(P+2,int(sys.argv[5])))
b.cmd('w8 %x %x'%(W,g)); b.cmd('w8 %x %x'%(W+1,n)); b.cmd('w8 %x ff'%(W+2)); b.cmd('w16 %x %x'%(W+4,int(sys.argv[4]))); b.cmd('w16 %x %x'%(W+6,int(sys.argv[5])))
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
print('at',mapid(),b.player()); b.shot_now('arr')
b.set_flag('FLAG_SYS_SAFARI_MODE'); b.cmd('w8 %x 30'%b.S['gNumSafariBalls']); b.cmd('w16 %x 500'%b.S['gSafariZoneStepCounter'])
exec(sys.argv[6]) if len(sys.argv)>6 else None
gt=b.grass_tiles(); x,y,_=b.player()
pairs=[(a,c) for a,c in gt if (a+1,c) in gt]; pairs.sort(key=lambda t: abs(t[0]-x)+abs(t[1]-y))
print('grass',pairs[:2])
if pairs: b.goto([pairs[0]])
for k in range(80):
    b.cmd('p R 16'); b.cmd('p L 16')
    if b.in_battle(): break
print('battle',b.in_battle(),'btype',hex(b.r32(b.S['gBattleTypeFlags'])))
for k in range(200):
    b.wait(10); b.shot_now('b')
    if k in (20,30,40,50) or (k>60 and k%8==0): b.press('A',2,10)
    c=b.cb2()
    if k%10==0: print(k,hex(c),[n for n,v in b.S.items() if v==c][:2],flush=True)
c=b.cb2(); print('after cb2',hex(c), [n for n,v in b.S.items() if v==c][:3])
os._exit(0)
