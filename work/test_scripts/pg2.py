import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
st,out,keys=sys.argv[1],sys.argv[2],sys.argv[3]; os.makedirs(out,exist_ok=True)
shutil.copy(st.replace('.ss','.sav'),out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav',st,outdir=out)
b.wait(2)
for i,k in enumerate(keys.split(',')):
    if k.startswith('w'): b.wait(int(k[1:]))
    else: b.press(k,2,40)
    b.shot_now('k%02d_%s'%(i,k))
os._exit(0)
