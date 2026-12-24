import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/regk/rom.elf'
from bot import Bot
out=sys.argv[1]; os.makedirs(out,exist_ok=True); shutil.copy('/tmp/us/u.sav',out+'/c.sav')
b=Bot('/tmp/regk/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
b.cmd('p U 16'); b.wait(90); b.shot_now('k0')
for k in ['A','w','D','w','D','w','D','w','A','w']:
    if k=='w': b.wait(60); b.shot_now('k')
    else: b.press(k,2,10)
os._exit(0)
