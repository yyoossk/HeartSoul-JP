import sys,struct; sys.path.insert(0,'/tmp/sev'); from lib import *
from PIL import Image
t=T('/tmp/sev/ev_late.ss'); g=t.g
g.call(sy['FullyUnlockFameChecker']|1)
A=0x203FA00
code=struct.pack('<8H',0xb500,0x4803,0x4903,0x4a04,0x4696,0x4708,0xbc01,0x4700)+struct.pack('<3I',sy['CB2_ReturnToField']|1,sy['UseFameChecker']|1,(A+12)|1)
open('/tmp/aud2/_cl.bin','wb').write(code); g.cmd('poke','%X'%A,'/tmp/aud2/_cl.bin')
t.script(b'\x23'+struct.pack('<I',A|1)); g.run(150)
sh=[]
def s(): g.shot('/tmp/aud2/_l.png'); sh.append(Image.open('/tmp/aud2/_l.png').crop((0,16,90,112)).copy())
s()
for i in range(17): g.press('DOWN'); g.run(30); s()
for i in range(17): g.press('UP'); g.run(30); s()
S=Image.new('RGB',(90*12,96*3))
for i,x in enumerate(sh): S.paste(x,(90*(i%12),96*(i//12)))
S.save('/tmp/aud2/fclist.png')
