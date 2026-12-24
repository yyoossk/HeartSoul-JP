import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out='/tmp/t7/ball'; os.makedirs(out,exist_ok=True); shutil.copy('/tmp/pc_fire/step002.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','/tmp/pc_fire/step002.ss',outdir=out)
b.wait(10); print(b.player())
b.goto([(8,5)]); b.face('U'); print(b.player())
for i in range(14):
    b.press('A',2,50); b.shot_now('t')
os._exit(0)
