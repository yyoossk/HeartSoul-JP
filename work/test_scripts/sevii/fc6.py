import sys,struct,re; sys.path.insert(0,'/tmp/sev'); from lib import *
from PIL import Image
item=725
t=T('/tmp/sev/ev_late.ss'); g=t.g; shots=[]
def sh():
    g.shot('/tmp/aud2/_f.png'); shots.append(Image.open('/tmp/aud2/_f.png').copy())
t.script(b'\x44'+struct.pack('<HH',item,1)); g.run(30)   # additem
sb=g.r32(sy['gSaveBlock1Ptr'])
off=int(sys.argv[1],0)
g.w16(sb+off,item)
print('reg',g.r16(sb+off),'has',g.call(sy['CheckBagHasItem']|1,item,1))
g.press('SELECT'); g.run(150); sh()
for k in ['DOWN','A','B','B']:
    g.press(k); g.run(80); sh()
g.run(200); sh(); print('ow', t.ow(), t.loc())
g.press('SELECT'); g.run(150); sh(); g.press('B'); g.run(200); sh(); print('ow2', t.ow())
W=Image.new('RGB',(960,160*((len(shots)+3)//4)))
for i,s in enumerate(shots): W.paste(s,(240*(i%4),160*(i//4)))
W.save('/tmp/aud2/fc_reg.png')
