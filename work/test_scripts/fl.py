import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
for sav in sys.argv[1:]:
    shutil.copy(sav,'/tmp/t8/fl.sav')
    b=Bot('/tmp/reg/rom.gba','/tmp/t8/fl.sav','-',outdir='/tmp/t8/fl')
    b.wait(2)
    for i in range(300):
        if b.in_overworld() and not b.busy() and i>40: break
        b.press('A',2,20)
    print(sav, b.maps.get(b.mapkey(),{}).get('id'),'END',b.flag(0x964),'START',b.flag(0x963),'RED',b.flag(0x23B),'johto',b.flag('FLAG_KJ_JOHTO_STARTED'),'champK',b.flag('FLAG_KJ_KANTO_CHAMPION'),flush=True)
    try: b.cmd('quit')
    except Exception: pass
os._exit(0)
