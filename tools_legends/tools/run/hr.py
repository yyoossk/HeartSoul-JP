import sys,struct;sys.path.insert(0,'/home/claude/w/tools')
from play import S
import subprocess
d,tag=sys.argv[1:3]
sy={}
for l in subprocess.run(['/tmp/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-nm',d+'/pokehns.elf'],capture_output=True,text=True).stdout.split('\n'):
    p=l.split()
    if len(p)==3:sy[p[2]]=int(p[0],16)
s=S(d+'/pokehns.gba',tag);g=s.g
P=bytes.fromhex('fbffffba')*8
g.run(300)
def cb(n):g.w32(sy['gMain']+4,sy[n]|1);g.w8(sy['gMain']+0x438,0)
s.do('A 60 START 60 A 60 START 100 A 60')
cb('CB2_NewGame');g.run(300);s.shot()
print('newgame',hex(g.r32(sy['gMain']+4)),hex(sy['CB2_Overworld']))
o=sy['gObjectEvents'];pos=lambda:((g.r32(o+16)&0xffff)-7,(g.r32(o+16)>>16)-7)
s.do('A 40 A 40 A 40 A 40 A 60 S')
for k in range(3):
    b=bytes([0x39,0,53,0xff])+struct.pack('<2h',56,22)+b'\x27\x02';open('/tmp/hs.bin','wb').write(b)
    a=0x203F900;g.cmd('poke','%X'%a,'/tmp/hs.bin');g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%a);g.run(300);s.shot();print(pos())
    if pos()==(56,22):break
f=sy['gSaveBlock1Ptr'];
def walk(k,n):
    g.hold(k)
    for i in range(n):
        g.run(1)
        if g.read(0x6010000,0x7000).count(P)>8:print('壊れた',pos());s.shot();s.sheet(4);sys.exit()
    g.hold('none');g.run(16)
K=sys.argv[3] if len(sys.argv)>3 else ''
fl=sy.get('FlagSet')
if K:g.cmd('call','%X'%(fl|1),'%X'%0x890 if 0 else sys.argv[4])
walk('DOWN',14);print(pos());
for i in range(3):walk('LEFT'+K,150);print(pos());s.shot();walk('RIGHT',110);print(pos())
s.shot();s.sheet(4)
