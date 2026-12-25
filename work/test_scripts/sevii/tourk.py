# ナナシマの　マップへ　順に　ワープして、ちゃんと　入れるか・止まらないかを　しらべる
import sys,json,re,struct,subprocess
sys.path.insert(0,'/home/claude/hhar'); from gba import GBA
SRC='/home/claude/sf'; rom='/tmp/reg/rom.gba'; elf='/tmp/reg/rom.elf'
part,np_=int(sys.argv[1]),int(sys.argv[2])
sy={}
for l in subprocess.run(['/home/claude/tc/xpack-arm-none-eabi-gcc-14.2.1-1.1/bin/arm-none-eabi-nm',elf],capture_output=True,text=True).stdout.split('\n'):
    p=l.split()
    if len(p)==3: sy.setdefault(p[2],int(p[0],16))
hdr=open(SRC+'/include/constants/map_groups.h').read()
C={m.group(1):(int(m.group(3)),int(m.group(2))) for m in re.finditer(r'(MAP_\w+)\s*=\s*\((\d+) \| \((\d+) << 8\)\)',hdr)}
names=[l.strip() for l in open(SRC+'/data/maps/kj_frlg_maps.txt').read().split('\n')[:253] if l.strip()]
L=[]
for n in names:
    j=json.load(open(f'{SRC}/data/maps/{n}/map.json'))
    w=(j.get('warp_events') or [{'x':5,'y':5}])[0]
    g,m=C[j['id']]; L.append((j['id'],g,m,w['x'],w['y']))
L=L[part::np_]
g=GBA(rom); A=0x203F900
def press(k,n):g.hold(k);g.run(4);g.hold('none');g.run(n)
def script(b):
    open(f'/tmp/sev/_s{part}.bin','wb').write(b);g.cmd('poke','%X'%A,f'/tmp/sev/_s{part}.bin');g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%A)
ow={sy[k] for k in ('CB2_Overworld','CB2_OverworldBasic') if k in sy}
g.run(300)
for i in range(1500):
    press('START' if i%9==0 else ('R' if i%5==0 else 'A'),14)
    cb=g.r32(sy['gMain']+4)&~1
    if cb in ow and i>150 and g.r8(sy['gScriptContextStatus'] if 'gScriptContextStatus' in sy else sy['gMain'])!=99:
        sb1=g.r32(sy['gSaveBlock1Ptr'])
        if (g.r8(sb1+8),g.r8(sb1+9))!=(0,0) or i>600: break
print('START',i,flush=True)
for i in range(20): press('B',20)
g.save_state(f'/tmp/sev/bootk{part}.ss')
import os
only=os.environ.get('ONLY')
if only: L=[t for t in L if t[0] in only.split(',')]
bad=0
for mid,gr,mn,x,y in L:
    g.load_state(f'/tmp/sev/bootk{part}.ss')
    script(b'\x39'+bytes([gr,mn])+b'\xff'+struct.pack('<2h',x,y)+b'\x27\x02')
    g.run(400)
    sb1=g.r32(sy['gSaveBlock1Ptr'])
    cg,cm=g.r8(sb1+8),g.r8(sb1+9); cb=g.r32(sy['gMain']+4)&~1
    ok=(cg,cm)==(gr,mn) and cb in ow
    if not ok:
        bad+=1; g.run(600); cb2=g.r32(sy['gMain']+4)&~1; print('  +600フレーム後',hex(cb2),'pc',hex(g.pc()),flush=True)
    print(('OK ' if ok else 'NG ')+mid,(gr,mn),(cg,cm),hex(cb),flush=True)
    if ok: g.shot(f'/tmp/sev/shotk/{mid}.png')
    else:
        g.shot(f'/tmp/sev/shotk/NG_{mid}.png')
        for i in range(6): press('B',20)
print('NG数',bad)
