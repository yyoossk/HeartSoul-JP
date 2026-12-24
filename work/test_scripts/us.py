import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out=sys.argv[1]; os.makedirs(out,exist_ok=True); shutil.copy('/tmp/us/u.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
print('at',mapid(),b.player(),'safari',b.flag('FLAG_SYS_SAFARI_MODE'),'balls',b.r8(b.S['gNumSafariBalls']),flush=True)
b.shot_now('start')
os._exit(0)
