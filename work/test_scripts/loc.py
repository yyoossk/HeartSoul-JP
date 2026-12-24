import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
sav=sys.argv[1]; out='/tmp/t7/loc_'+os.path.basename(sav); os.makedirs(out,exist_ok=True)
shutil.copy(sav,out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60); print(sav, b.maps.get(b.mapkey(),{}).get('id'), 'party', b.r8(b.S['gPlayerPartyCount']))
os._exit(0)
