import sys,os; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out='/tmp/t7/ng'; os.makedirs(out,exist_ok=True)
if os.path.exists(out+'/c.sav'): os.remove(out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
for i in range(900):
    k='A' if i%9 else 'START'
    b.press(k,2,14)
    if i%30==0:
        b.shot_now('ng'); print(i, mapid() if b.in_overworld() else 'x', flush=True)
    if b.in_overworld() and not b.busy() and i>100:
        b.wait(60)
        if b.in_overworld() and not b.busy(): break
print('END',mapid(),b.player()); b.shot_now('end'); b.save(out+'/new.ss')
import shutil
os._exit(0)
