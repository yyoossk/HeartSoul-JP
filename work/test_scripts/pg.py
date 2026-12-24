import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
shutil.copy('/tmp/t7/ng/c.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','/tmp/t7/ng/new.ss',outdir=out)
b.wait(2)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
b.go_map('MAP_PALLET_TOWN_PLAYERS_HOUSE_1F'); b.handle_busy(); b.wait(30); b.handle_busy()
print('at',mapid(),b.player(),'pokenav',b.flag('FLAG_SYS_POKENAV_GET'),flush=True)
b.save(out+'/gear.ss'); shutil.copy(out+'/c.sav',out+'/gear.sav')
b.press('S',2,30); b.shot_now('menu')
os._exit(0)
