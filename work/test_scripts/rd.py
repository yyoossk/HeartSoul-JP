import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out='/tmp/t7/rd'; os.makedirs(out,exist_ok=True); shutil.copy('/tmp/us/u2.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
print('at',mapid(),b.player())
print('badges',[i for i in range(1,17) if b.flag('FLAG_BADGE%02d_GET'%i)])
for v in ['VAR_NUM_BADGES','VAR_SSAQUA_STATE','VAR_TRIGGER_ELM_ROCKET_CALL','VAR_NEWBARKTOWN_LABSTATE','VAR_BAOBA_QUEST_STATE','VAR_RADIO_TOWER_STATE','VAR_MAHOGANY_TOWN_STATE']:
    try: print(v,b.var(v))
    except Exception as e: print(v,'?')
for f in ['FLAG_DEFEATED_CIANWOOD_GYM','FLAG_DEFEATED_MAHOGANY_TOWN_GYM','FLAG_DEFEATED_OLIVINE_CITY_GYM','FLAG_HIDE_DOJO_CHUCK','FLAG_VISITED_VERMILION_CITY','FLAG_KJ_JOHTO_STARTED','FLAG_RETURNED_MACHINE_PART','FLAG_SYS_GAME_CLEAR','FLAG_DEFEATED_BLACKTHORN_GYM']:
    try: print(f,b.flag(f))
    except Exception: print(f,'?')
os._exit(0)
