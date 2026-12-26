import sys,struct; sys.path.insert(0,'/tmp/sev'); from lib import *
from PIL import Image
t=T('/tmp/sev/ev_late.ss'); g=t.g
g.call(sy['FullyUnlockFameChecker']|1)
A=0x203FA00
code=struct.pack('<8H',0xb500,0x4803,0x4903,0x4a04,0x4696,0x4708,0xbc01,0x4700)+struct.pack('<3I',sy['CB2_ReturnToField']|1,sy['UseFameChecker']|1,(A+12)|1)
open('/tmp/aud2/_cp.bin','wb').write(code); g.cmd('poke','%X'%A,'/tmp/aud2/_cp.bin')
t.script(b'\x23'+struct.pack('<I',A|1)); g.run(150)
sh=[]
def s(): g.shot('/tmp/aud2/_p.png'); sh.append(Image.open('/tmp/aud2/_p.png').copy())
g.press('START'); g.run(90); s()
for i in range(17): g.press('DOWN'); g.run(70); s()
for i in range(6): g.press('UP'); g.run(70); s()
g.press('START'); g.run(90); s(); g.press('B'); g.run(90); s()
S=Image.new('RGB',(120*8,80*((len(sh)+7)//8)))
for i,x in enumerate(sh): S.paste(x.resize((120,80)),(120*(i%8),80*(i//8)))
S.save('/tmp/aud2/fcpick.png')
