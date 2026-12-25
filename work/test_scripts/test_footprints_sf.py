# 砂の上から横向きの階段をのぼるときの足あとを確かめる
# 使い方: python3 test_footprints.py <ROM と pokehns.elf のあるフォルダ> <harness のフォルダ> [nm]
#   例: python3 test_footprints.py . tools_hns/harness arm-none-eabi-nm
# 直っていれば「合格」、直っていなければ「不合格」と出る
import sys,struct,subprocess
d,h=sys.argv[1:3];nm=sys.argv[3] if len(sys.argv)>3 else 'arm-none-eabi-nm'
M=open(d+'/pokehns.gba','rb').read();sy={}
for l in subprocess.run([nm,d+'/pokehns.elf'],capture_output=True,text=True).stdout.split('\n'):
    p=l.split()
    if len(p)==3:sy[p[2]]=int(p[0],16)
# 1. 表を直接見る（向き 5〜8 も正しい動きを指しているか）
ok=True
for n in('sAnimTable_SandFootprints','sAnimTable_DeepSandFootprints'):
    w=struct.unpack_from('<9I',M,sy[n]&0x1ffffff);r=w[5:]==(w[3],w[4],w[3],w[4]);ok&=r
    print(n,'向き5〜8:','あり' if r else 'ない（表の外を読んで止まる）')
if not ok:print('不合格');sys.exit(1)
# 2. 実際に動かす：13ばんどうろで、つれているポケモンがボールから出る瞬間に階段をのぼる
sys.path.insert(0,h);from gba import GBA
g=GBA(d+'/pokehns.gba');A=0x203F900
def press(k,n):g.hold(k);g.run(4);g.hold('none');g.run(n)
def script(b):
    open('/tmp/_s.bin','wb').write(b);g.cmd('poke','%X'%A,'/tmp/_s.bin');g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%A)
g.run(300)
# ソウルフレイム: さいしょの　せってい画面などが　あるので、ボタンを　おして　ゲームの　はじめまで　すすめる
OW={sy['CB2_Overworld']}
for i in range(700):
    press('START' if i%9==0 else ('R' if i%5==0 else 'A'),14)
    if i>500 and (g.r32(sy['gMain']+4)&~1) in OW: break
for i in range(20): press('B',20)
o=sy['gObjectEvents'];sp=sy['gSprites'];cb=sy['UpdateFootprintsTireTracksFieldEffect']|1
pos=lambda:((g.r32(o+16)&0xffff)-7,(g.r32(o+16)>>16)-7)
warp=b'\x39\x00\x35\xff'+struct.pack('<2h',56,22)+b'\x27\x02'
script(warp);g.run(300)
g.cmd('call','%X'%(sy['CreateScriptedWildMon']|1),'96 32 0')
open('/tmp/_m.bin','wb').write(g.read(sy['gEnemyParty'],100));g.cmd('poke','%X'%sy['gPlayerParty'],'/tmp/_m.bin');g.w8(sy['gPlayerPartyCount'],1)
script(warp);g.run(300)
if pos()!=(56,22):print('13ばんどうろに行けなかった',pos());sys.exit(2)
g.hold('DOWN');g.run(14);g.hold('none');g.run(16)
g.hold('LEFT');done=False;seen=False
for f in range(200):
    g.run(1)
    if pos()==(52,23) and not done:
        for q in range(16):
            a=o+0x24*q
            if g.r8(a)&1 and g.r8(a+8)==0xfe:g.w8(a+1,g.r8(a+1)|0x20);g.w8(a,1);done=True
    if any(g.r32(sp+0x44*i+0x1c)==cb and g.r8(sp+0x44*i+0x2a)>4 for i in range(64)):seen=True
g.hold('none');x=pos()
print('ななめの足あとが出た:','はい' if seen else 'いいえ','／止まった場所',x)
if not seen:print('ななめの足あとが出なかったので、確かめられなかった');sys.exit(2)
print('合格' if x[1]==22 and x[0]<50 else '不合格');sys.exit(0 if x[1]==22 and x[0]<50 else 1)
