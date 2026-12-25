import subprocess,sys
X='/tmp/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-'
def build(addr):
    d='/home/claude/w/hook/'
    subprocess.check_call([X+'gcc','-mthumb','-mcpu=arm7tdmi','-Os','-ffreestanding','-nostdlib','-fno-builtin','-Wl,-Ttext=%#x'%addr,'-Wl,-e,KbHook','-Wl,--build-id=none','-T',d+'l.ld','-o',d+'h.elf',d+'hook.c','-lgcc'])
    subprocess.check_call([X+'objcopy','-O','binary',d+'h.elf',d+'h.bin'])
    sy={}
    for l in subprocess.check_output([X+'nm',d+'h.elf'],text=True).split('\n'):
        f=l.split()
        if len(f)==3:sy[f[2]]=int(f[0],16)
    return open(d+'h.bin','rb').read(),sy
