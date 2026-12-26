import sys,struct; sys.path.insert(0,'/tmp/sev'); from lib import *
from PIL import Image
t=T('/tmp/sev/ev_late.ss'); g=t.g; shots=[]
def sh(): g.shot('/tmp/aud2/_b.png'); shots.append(Image.open('/tmp/aud2/_b.png').copy())
t.script(b'\x44'+struct.pack('<HH',725,1)); g.run(30)
keys=sys.argv[1].split(',')
for k in keys:
    if k.startswith('w'): g.run(int(k[1:])); continue
    g.press(k); g.run(45); sh()
g.run(60); sh(); print('ow',t.ow())
S=Image.new('RGB',(960,160*((len(shots)+3)//4)))
for i,s in enumerate(shots): S.paste(s,(240*(i%4),160*(i//4)))
S.save('/tmp/aud2/fcbag.png')
