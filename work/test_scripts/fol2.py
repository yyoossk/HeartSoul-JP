import sys,os,shutil,struct; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
ORD=['GAEM','GAME','GEAM','GEMA','GMAE','GMEA','AGEM','AGME','AEGM','AEMG','AMGE','AMEG','EGAM','EGMA','EAGM','EAMG','EMGA','EMAG','MGAE','MGEA','MAGE','MAEG','MEGA','MEAG']
sav,out,area,x,y=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),int(sys.argv[5])
species=[208,249,250,321,382,383,384,25]
os.makedirs(out,exist_ok=True); shutil.copy(sav,out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and i>60: break
    b.press('A' if i<60 else 'B',2,20)
for k in range(8): b.press('B',2,20)
def setsp(sp):
    a=b.S['gPlayerParty']; d=bytearray(b.rd(a,0x50)); pers,otid=struct.unpack('<II',d[:8]); key=pers^otid
    raw=bytearray(b''.join(struct.pack('<I',struct.unpack('<I',d[0x20+4*k:0x24+4*k])[0]^key) for k in range(12)))
    gi=ORD[pers%24].index('G')*12
    old=struct.unpack('<H',raw[gi:gi+2])[0]; struct.pack_into('<H',raw,gi,(old&~0x7ff)|sp)
    ck=sum(struct.unpack('<24H',raw))&0xffff
    enc=b''.join(struct.pack('<I',struct.unpack('<I',raw[4*k:4*k+4])[0]^key) for k in range(12))
    for k in range(12): b.cmd('w32 %x %x'%(a+0x20+4*k,struct.unpack('<I',enc[4*k:4*k+4])[0]))
    b.cmd('w16 %x %x'%(a+0x1c,ck))
def warp():
    n,g=b.mapid[area]; sb1=b.r32(b.S['gSaveBlock1Ptr'])
    for o,v in ((4,x),(6,y)): b.cmd('w16 %x %x'%(sb1+o,v))
    b.cmd('w8 %x %x'%(sb1+8,g)); b.cmd('w8 %x %x'%(sb1+9,n)); b.cmd('w8 %x ff'%(sb1+10)); b.cmd('w16 %x %x'%(sb1+12,x)); b.cmd('w16 %x %x'%(sb1+14,y))
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_LoadMap']|1)); b.wait(200)
for sp in species:
    setsp(sp); warp()
    for k in range(4): b.press('B',2,10)
    print(sp,'player',b.player(),[(o['lid'],o['x'],o['y'],o.get('gfx')) for o in b.objects() if o['lid'] in (254,255)],flush=True)
    for d,nm in (('R','r'),('U','u'),('L','l'),('D','d')):
        b.cmd('p %s 16'%d); b.cmd('p %s 16'%d); b.wait(12); b.shot_now('s%d_%s'%(sp,nm))
os._exit(0)
