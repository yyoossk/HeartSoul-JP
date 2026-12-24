import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out='/tmp/t7/tod'; os.makedirs(out,exist_ok=True); shutil.copy(sys.argv[1],out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60); b.shot_now('before')
s3=b.r32(b.S['gSaveBlock3Ptr'])+16+2
print('mode',b.r8(s3)>>6, 'tod', b.r8(b.S['gTimeOfDay']))
b.cmd('w8 %x %x'%(s3,(b.r8(s3)&0x3f)|0xc0))
b.wait(60); b.shot_now('set'); print('tod after set',b.r8(b.S['gTimeOfDay']))
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240); b.shot_now('reload'); print('tod reload',b.r8(b.S['gTimeOfDay']))
os._exit(0)
