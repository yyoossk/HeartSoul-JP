import sys,re;sys.path.insert(0,'/home/claude/w/tools')
k=sys.argv[1]
from sc import run
if k in('cred','credm'):
    import struct
    s=run(k,b'\x25'+struct.pack('<H',int(sys.argv[2]) if len(sys.argv)>2 else 619)+b'\x02','m9' if k=='credm' else 'jp');s.do('60 S'+' 200 S'*62)
if k in('title',):
    from play import S
    s=S('/home/claude/w/out/jp.gba','ktitle');s.do('300 S 200 S 200 S 200 S 400 S 300 S')
if k=='gymb':
    s=run(k,bytes.fromhex('2991082994082980086c02'));s.warp('VioletCity_Gym_hns',9,5);s.do('UP'+' A 60'*7+' S'+' A 60 S'*15)
if k=='evo':
    s=run(k,bytes.fromhex('2991082994082980086c02'));s.do('START 60 DOWN A 120 DOWN*3 A 120 RIGHT 60 RIGHT 60 RIGHT 60 S B 90')
if k=='bag2':
    from walk import W
    s=W('/home/claude/w/out/jp.gba','k'+k,'/home/claude/w/st26.ss');s.do('700 R 60 S B 60 SELECT 60 S B 60 S')
s.sheet(9 if k[:4]=='cred' else 4)
if k=='dr':
    # ドラゴン/ゴースト（ドラパルト系）と 2タイプの相手をならべて見る
    pass
