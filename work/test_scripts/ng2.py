import sys,os; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
out='/tmp/t7/ng'; os.makedirs(out,exist_ok=True)
if os.path.exists(out+'/c.sav'): os.remove(out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
mapid=lambda: b.maps.get(b.mapkey(),{}).get('id')
names={v:n for n,v in b.S.items()}
seenchal=False
import subprocess
_nm=subprocess.run(['/home/claude/tc/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-nm','/tmp/reg/rom.elf'],capture_output=True,text=True).stdout.split('\n')
_ci=[int(l.split()[0],16) for l in _nm if l.endswith(' CB2_InitChallengeMenu')][0]
CHT=[int(l.split()[0],16) for l in _nm if l.endswith(' Task_ProcessInput') and 0<int(l.split()[0],16)-_ci<0x3000][0]
print('CHT',hex(CHT))
for i in range(1200):
    cb=names.get(b.cb2(),'')
    if any((b.r32(b.S['gTasks']+40*t)&~1)==CHT for t in range(8)):
        seenchal=True
        for r in range(8): b.press('R',2,20)
        b.press('U',2,20); b.shot_now('chal'); b.press('A',2,40); b.shot_now('chal2'); b.press('A',2,60); b.shot_now('chal3'); continue
    k='A' if i%9 else 'START'
    b.press(k,2,14)
    if i%30==0 or i<40:
        b.shot_now('ng'); print(i, cb, mapid() if b.in_overworld() else 'x', flush=True)
    if b.in_overworld() and not b.busy() and i>100:
        b.wait(60)
        if b.in_overworld() and not b.busy(): break
print('END',mapid(),b.player()); b.shot_now('end'); b.save(out+'/new.ss')
import shutil
os._exit(0)
