import sys,struct; sys.path.insert(0,'/home/claude/heartsoul-jp/tools_ja/harness')
from gba import GBA
from PIL import Image
g=GBA('/home/claude/heartsoul-jp/pokehns.gba'); g.load_state('/tmp/s/wakaba.ss')
g.call(0x08210fb4|1,150,100,0)
g.call(0x081c3118|1,0x02035ad8,94,0)
g.call(0x081c3118|1,0x02035ad8,94,0)
import re
mg=open('/home/claude/heartsoul-jp/include/constants/map_groups.h').read()
m=re.search(r'MAP_RUSTBORO_CITY_GYM\s*=\s*\((\d+) \| \((\d+) << 8\)\)',mg); num,grp=int(m.group(1)),int(m.group(2))
g.call(0x0819b5a0|1,grp,num,0); g.call(0x08147658|1); g.run(300)
g.call(0x0820dde0|1,0x082c4c6a)
shots=[]
for i in range(14):
    g.press('A',4,40)
for t in range(300):
    g.press('A',4,40)
    if t%25==0: f='/tmp/s/rx%02d.png'%t; g.shot(f); shots.append(f)
for k in range(40): g.press('A',4,40)
f='/tmp/s/rxend.png'; g.shot(f); shots.append(f)
FG=0x08120c28|1
def flag(x): return int(g.call(FG,x).split()[0],16)
E=0x3000
print('HOENN_BADGE01',flag(E+0xF00),'HnS BADGE01',flag(0x860+0x20))
im=Image.new('RGB',(240*4,160*((len(shots)+3)//4)))
for i,f in enumerate(shots): im.paste(Image.open(f),(240*(i%4),160*(i//4)))
im.save('/tmp/s/rox.png')
