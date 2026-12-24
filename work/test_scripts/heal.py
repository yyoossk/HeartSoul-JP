import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
rom=sys.argv[4] if len(sys.argv)>4 else '/tmp/reg/rom'
os.environ['ROMELF']=rom+'.elf'
from bot import Bot
out=sys.argv[2]; os.makedirs(out,exist_ok=True); shutil.copy(sys.argv[1],out+'/c.sav')
b=Bot(rom+'.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
for k in range(6): b.press('B',2,20)
b.wait(60)
s3=b.r32(b.S['gSaveBlock3Ptr'])+16
0 if os.environ.get("FAST") else b.cmd("w8 %x %x"%(s3,b.r8(s3)|0x20))
area,x,y=sys.argv[3].split(',')
n,g=b.mapid[area]; sb1=b.r32(b.S['gSaveBlock1Ptr'])
b.cmd('w16 %x %x'%(sb1+4,int(x))); b.cmd('w16 %x %x'%(sb1+6,int(y)))
b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,int(x))); b.cmd('w16 %x %x'%(sb1+14,int(y)))
b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(240)
print(b.player(),'parties',b.r8(b.S['gPlayerPartyCount']))
b.face('U'); b.press('A',2,40); b.press('A',2,40)
for i in range(60):
    b.wait(8); b.shot_now('h')
    if i%10==9: b.press('A',2,10)
os._exit(0)
