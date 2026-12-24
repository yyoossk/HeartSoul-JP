# 3ちほうばん のテスト用（やせいの レベルあわせ）
#   python3 levelscale_wild.py <state.ss> "<テスト>"
# まえに newgame_hns.py / superteam_hns.py で つくった state を つかう
#   テスト = "ジョウト:カントー:ホウエン:殿堂入り3つ:MAP_xxx;..."
import os
_D=os.path.dirname(os.path.abspath(__file__))
import sys,struct
exec(open(os.path.join(_D,'levelscale_trainers.py')).read().split("for t in tests.split(';'):")[0])
rom=open(os.path.join(_D,'../../../pokehns.gba'),'rb').read()
def R32(a): return struct.unpack_from('<I',rom,a-0x8000000)[0]
H=SYM['gWildMonHeaders']
def find(mp):
    grp,num=mapno(mp); i=0
    while True:
        a=H+i*84; gg,nn=rom[a-0x8000000],rom[a-0x8000000+1]
        if gg==0xFF and nn==0xFF: return None
        if (gg,nn)==(grp,num): return a
        i+=1
for t in tests.split(';'):
    jb,kb,hb,L,mp=t.split(':')
    setprog(int(jb),int(kb),int(hb),[c=='1' for c in L])
    a=find(mp)
    land=next((R32(a+4+20*k) for k in range(4) if R32(a+4+20*k)),0)
    wp=R32(land+4)
    sh=C(SYM['LevelScale_WildShift']|1,wp,0)
    if sh>=0x80000000: sh-=1<<32
    out=[]
    for k in range(12):
        o=wp-0x8000000+k*4; mn,mx,spc=rom[o],rom[o+1],struct.unpack_from('<H',rom,o+2)[0]
        lo=max(2,mn+sh); hi=max(2,mx+sh)
        s2=C(SYM['LevelScale_Devolve']|1,spc,lo) if sh<0 else spc
        out.append(f'{sp.get(s2,s2)}{lo}-{hi}')
    print(f'J{jb}K{kb}H{hb}L{L} {mp} cap={C(SYM["LevelScale_WildCap"]|1)} shift={sh}:',' '.join(dict.fromkeys(out)))
