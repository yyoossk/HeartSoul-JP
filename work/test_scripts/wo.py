import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out=sys.argv[2]; os.makedirs(out,exist_ok=True); shutil.copy(sys.argv[1],out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
for k in range(6): b.press('B',2,20)
b.wait(60)
s3=b.r32(b.S['gSaveBlock3Ptr'])+16
if not os.environ.get('FAST'): b.cmd('w8 %x %x'%(s3,b.r8(s3)|0x20))
n,g=b.mapid['MAP_INDIGO_PLATEAU_POKEMON_CENTER_1F']; sb1=b.r32(b.S['gSaveBlock1Ptr'])
x,y=13,14
b.cmd('w16 %x %x'%(sb1+4,x)); b.cmd('w16 %x %x'%(sb1+6,y))
b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,x)); b.cmd('w16 %x %x'%(sb1+14,y))
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
print('in pc',b.player(),flush=True)
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_WhiteOut']|1))
for i in range(120):
    b.wait(10); 
    if i%3==0: b.shot_now('w')
    if i>20 and i%4==0: b.press('A',2,10)
names={v:n for n,v in b.S.items()}
print('end',b.player(),'cb2',names.get(b.cb2()),'busy',b.busy(),'script',b.script_running(),flush=True)
for k in range(4): b.cmd('p L 16'); b.wait(10)
print('moved',b.player(),flush=True); b.shot_now('end')
os._exit(0)
