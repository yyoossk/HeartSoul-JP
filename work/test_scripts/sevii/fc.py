import sys,struct; sys.path.insert(0,'/tmp/sev'); from lib import *
from PIL import Image
t=T('/tmp/sev/ev_late.ss'); g=t.g; shots=[]
def sh():
    g.shot('/tmp/aud2/_f.png'); shots.append(Image.open('/tmp/aud2/_f.png').copy())
mode=sys.argv[1]
if mode=='full': g.call(sy['FullyUnlockFameChecker']|1)
A=0x203FA00
code=struct.pack('<8H',0xb500,0x4803,0x4903,0x4a04,0x4696,0x4708,0xbc01,0x4700)+struct.pack('<3I',sy['CB2_ReturnToField']|1,sy['UseFameChecker']|1,(A+12)|1)
open('/tmp/aud2/_c.bin','wb').write(code); g.cmd('poke','%X'%A,'/tmp/aud2/_c.bin')
t.script(b'\x23'+struct.pack('<I',A|1)); g.run(150); sh()
keys=sys.argv[2].split(',') if len(sys.argv)>2 else ['DOWN','DOWN','A','RIGHT','A','A','B','START','DOWN','B','B']
for k in keys:
    g.press(k); g.run(70); sh()
g.run(150); sh(); print('ow', t.ow())
W=Image.new('RGB',(960,160*((len(shots)+3)//4)))
for i,s in enumerate(shots): W.paste(s,(240*(i%4),160*(i//4)))
W.save(f'/tmp/aud2/fc_{mode}.png')
