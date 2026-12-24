import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out='/tmp/t7/pm'; os.makedirs(out,exist_ok=True); shutil.copy('/tmp/pg/j/cur.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
seq=['START','w','D','D','A','w','A','w','D','D','D','D','w','A','w']
for k in seq:
    if k=='w': b.wait(50); b.shot_now('s')
    else: b.press(k,2,10)
os._exit(0)
