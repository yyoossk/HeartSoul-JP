import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/regm/rom.elf'
from bot import Bot
out=sys.argv[2]; os.makedirs(out,exist_ok=True); shutil.copy(sys.argv[1],out+'/c.sav')
b=Bot('/tmp/regm/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
def warp(area,x,y):
    n,g=b.mapid[area]; sb1=b.r32(b.S['gSaveBlock1Ptr'])
    b.cmd('w16 %x %x'%(sb1+4,x)); b.cmd('w16 %x %x'%(sb1+6,y))
    b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,x)); b.cmd('w16 %x %x'%(sb1+14,y))
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
if len(sys.argv)>3 and sys.argv[3]: warp(sys.argv[3],int(sys.argv[4]),int(sys.argv[5]))
s3=b.r32(b.S['gSaveBlock3Ptr'])+16+2
for k in sys.argv[6].split(','):
    if k=='w': b.wait(40); b.shot_now('s'); names={v:n for n,v in b.S.items()}; c=b.cb2(); print('cb2',names.get(c,hex(c)),'state',b.r8(b.S['gMain']+1080),'tasks',[names.get(b.r32(b.S['gTasks']+40*i),hex(b.r32(b.S['gTasks']+40*i))) for i in range(16) if b.r8(b.S['gTasks']+40*i+4)],flush=True)
    elif k.startswith('W'): b.wait(int(k[1:]))
    else: b.press(k,2,8)
os._exit(0)
