# イベントの命令（asm/macros/event.inc の書き方）をその場で組んで、RAM に置いて動かす
import subprocess,re,os
R='/home/claude/HeartSoul-JP/';A='/home/claude/tc/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-'
ELF='/tmp/reg/rom.elf'
def asm(body,addr):
    src=open(R+'data/event_scripts.s').read()
    i=src.index('.section');head=src[:i]
    t='/tmp/w/rs_%d.s'%os.getpid();open(t,'w').write(head+'\t.section script_data, "aw", %progbits\n\t.global _start\n_start:\n'+body+'\n')
    o=t[:-2]
    c=f"cd {R}; tools/preproc/preproc -s {t} charmap.txt | arm-none-eabi-cpp -I include -Wno-trigraphs -DMODERN=1 -DTESTING=0 -DPOKEMON_HNS - | tools/preproc/preproc -ie {t} charmap.txt | arm-none-eabi-as -mcpu=arm7tdmi -march=armv4t -meabi=5 --defsym MODERN=1 --defsym POKEMON_HNS=1 -o {o}.o && arm-none-eabi-ld -R {ELF} -Ttext 0x8000000 --section-start=script_data={addr:#x} -e 0 -o {o}.elf {o}.o && arm-none-eabi-objcopy -O binary -j script_data {o}.elf {o}.bin"
    r=subprocess.run(c,shell=True,capture_output=True,text=True,env=dict(os.environ,PATH=os.path.dirname(A)+':'+os.environ['PATH']))
    assert r.returncode==0,r.stderr[-1500:]
    return open(o+'.bin','rb').read()
def run(b,body,wait=60):
    addr=b.S['gHeap']+0x1C000-0x1000
    d=asm(body,addr);d+=bytes(-len(d)%4)
    b.cmd(*['w32 %x %x'%(addr+i,int.from_bytes(d[i:i+4],'little')) for i in range(0,len(d),4)])
    c=SYM['sGlobalScriptContext']
    b.cmd('w32 %x 0'%(c+4),'w32 %x %x'%(c+8,addr),'w8 %x 0'%c,'w8 %x 1'%(c+1),'w8 %x 1'%SYM['sLockFieldControls'],'w8 %x 0'%SYM['sGlobalScriptContextStatus'])
    b.wait(wait)
SYM={l.split()[2]:int(l.split()[0],16) for l in subprocess.run([A+'nm',ELF],capture_output=True,text=True).stdout.split('\n') if len(l.split())==3}
