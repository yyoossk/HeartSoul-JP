import sys,struct,subprocess,re,os
sys.path.insert(0,'/home/claude/hhar'); from gba import GBA
SRC='/home/claude/sf'
sy={}
for l in subprocess.run(['/home/claude/tc/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-nm','/tmp/reg/rom.elf'],capture_output=True,text=True).stdout.split('\n'):
    p=l.split()
    if len(p)==3: sy.setdefault(p[2],int(p[0],16))
hdr=open(SRC+'/include/constants/map_groups.h').read()
C={m.group(1):(int(m.group(3)),int(m.group(2))) for m in re.finditer(r'(MAP_\w+)\s*=\s*\((\d+) \| \((\d+) << 8\)\)',hdr)}
R={v:k for k,v in C.items()}
A=0x203F900
class T:
    def __init__(s,boot='/tmp/sev/boot.ss'):
        s.g=GBA('/tmp/reg/rom.gba')
        if boot and os.path.exists(boot): s.g.load_state(boot)
    def press(s,k,n=16): g=s.g; g.hold(k);g.run(4);g.hold('none');g.run(n)
    def script(s,b):
        open(f'/tmp/sev/_x{os.getpid()}.bin','wb').write(b+b'\x02');s.g.cmd('poke','%X'%A,f'/tmp/sev/_x{os.getpid()}.bin');s.g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%A)
    @staticmethod
    def sf(f): return b'\x29'+struct.pack('<H',f)
    @staticmethod
    def sv(v,x): return b'\x16'+struct.pack('<HH',v,x)
    @staticmethod
    def warp(m,wid=255,x=-1,y=-1): gr,mn=C[m]; return b'\x39'+bytes([gr,mn,wid])+struct.pack('<2h',x,y)+b'\x27'
    def loc(s):
        g=s.g; sb=g.r32(sy['gSaveBlock1Ptr']); k=(g.r8(sb+8),g.r8(sb+9)); return R.get(k,k)
    def pos(s):
        g=s.g; sb=g.r32(sy['gSaveBlock1Ptr']); return (g.r16(sb),g.r16(sb+2))
    def cb(s): return s.g.r32(sy['gMain']+4)&~1
    def ow(s): return s.cb() in (sy['CB2_Overworld'],sy['CB2_OverworldBasic'])
def mkboot(path='/tmp/sev/boot.ss'):
    t=T(None); g=t.g; g.run(300)
    for i in range(700):
        t.press('START' if i%9==0 else ('R' if i%5==0 else 'A'),14)
        if i>500 and t.ow(): break
    for i in range(20): t.press('B',20)
    g.save_state(path); return t
if __name__=='__main__': mkboot(); print('boot ok')
