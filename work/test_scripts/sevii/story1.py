# カツラに　勝ったあと → マサキと　1のしまへ　の　ながれ
import sys,struct,subprocess,re
sys.path.insert(0,'/home/claude/hhar'); from gba import GBA
SRC='/home/claude/sf'
sy={}
for l in subprocess.run(['/home/claude/tc/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-nm','/tmp/reg/rom.elf'],capture_output=True,text=True).stdout.split('\n'):
    p=l.split()
    if len(p)==3: sy.setdefault(p[2],int(p[0],16))
hdr=open(SRC+'/include/constants/map_groups.h').read()
C={m.group(1):(int(m.group(3)),int(m.group(2))) for m in re.finditer(r'(MAP_\w+)\s*=\s*\((\d+) \| \((\d+) << 8\)\)',hdr)}
R={v:k for k,v in C.items()}
g=GBA('/tmp/reg/rom.gba'); g.load_state('/tmp/sev/boot0.ss'); A=0x203F900
def press(k,n):g.hold(k);g.run(4);g.hold('none');g.run(n)
def script(b):
    open('/tmp/sev/_st.bin','wb').write(b+b'\x02');g.cmd('poke','%X'%A,'/tmp/sev/_st.bin');g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%A)
sf=lambda f: b'\x29'+struct.pack('<H',f)
sv=lambda v,x: b'\x16'+struct.pack('<HH',v,x)
def loc():
    sb=g.r32(sy['gSaveBlock1Ptr']); return R.get((g.r8(sb+8),g.r8(sb+9)),(g.r8(sb+8),g.r8(sb+9)))
gr,mn=C['MAP_CINNABAR_ISLAND']
script(sf(0xa82)+sf(0x88e)+sv(0x40d9,1)+b'\x39'+bytes([gr,mn,1])+struct.pack('<2h',-1,-1)+b'\x27')
g.run(400); print('はじめ',loc(),flush=True)
seen=[]; 
for i in range(900):
    press('A',16)
    m=loc()
    if not seen or seen[-1]!=m: seen.append(m); print(i,m,flush=True); g.shot(f'/tmp/sev/s1_{len(seen)}.png')
    if i%60==0: g.shot(f'/tmp/sev/s1_t{i}.png')
print('ながれ',seen)
