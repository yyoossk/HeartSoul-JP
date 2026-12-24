import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
sav,out=sys.argv[1],sys.argv[2]; os.makedirs(out,exist_ok=True)
shutil.copy(sav,out+'/c.sav')
b=Bot(os.environ.get('ROMGBA','/tmp/reg/rom.gba'),out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and i>60: break
    b.press('A' if i<60 else 'B',2,20)
for k in range(12): b.press('B',2,20)
b.wait(60)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
print('at',mapid(),b.player(),'party',b.party_hp(),flush=True)
print('objs',[(o['lid'],o['x'],o['y'],o.get('gfx')) for o in b.objects()][:12])
b.shot_now('boot'); b.save(out+'/boot.ss'); shutil.copy(out+'/c.sav',out+'/boot.sav')
os._exit(0)
