import sys,struct,os; sys.path.insert(0,'/tmp/sev'); from lib import *
from PIL import Image
lo,hi=int(sys.argv[1]),int(sys.argv[2])
OUT='/tmp/aud2/fcall'; os.makedirs(OUT,exist_ok=True)
t=T('/tmp/sev/ev_late.ss'); g=t.g
g.call(sy['FullyUnlockFameChecker']|1)
A=0x203FA00
code=struct.pack('<8H',0xb500,0x4803,0x4903,0x4a04,0x4696,0x4708,0xbc01,0x4700)+struct.pack('<3I',sy['CB2_ReturnToField']|1,sy['UseFameChecker']|1,(A+12)|1)
open(f'/tmp/aud2/_c{lo}.bin','wb').write(code); g.cmd('poke','%X'%A,f'/tmp/aud2/_c{lo}.bin')
t.script(b'\x23'+struct.pack('<I',A|1)); g.run(150)
def sh(n): g.shot(f'{OUT}/{n}.png')
def k(x,n=60): g.press(x); g.run(n)
for i in range(lo): k('DOWN',20)
path=['A','RIGHT','RIGHT','DOWN','LEFT','LEFT']
for p in range(lo,hi):
    g.run(40); sh(f'p{p:02d}_list')
    k('A',70); sh(f'p{p:02d}_grid')
    for j,mv in enumerate(['','RIGHT','RIGHT','DOWN','LEFT','LEFT']):
        if mv: k(mv,40)
        k('A',90)
        for pg in range(4):
            sh(f'p{p:02d}_i{j}_{pg}'); k('A',90)
    k('B',60)
    # 絵（START）
    k('START',90); sh(f'p{p:02d}_pic'); k('B',90)
    k('DOWN',40)
print('done',lo,hi, 'cb', hex(g.r32(sy['gMain']+4)))
