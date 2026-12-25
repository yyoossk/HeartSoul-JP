import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
mode=sys.argv[1]
t=T(); g=t.g
s=t.sv(0x4060,3)+t.sf(0x3c4)
if mode!='nopass': s+=t.sv(0x4106,1)
t.script(s+t.warp('MAP_VERMILION_CITY',255,24,34)); g.run(400)
print('はじめ',t.loc(),t.pos())
t.press('UP',20); t.press('A',30)
seen=[]
ans=sys.argv[2] if len(sys.argv)>2 else 'A'
for i in range(260):
    k='A'
    if i==3 and ans=='B': k='B'
    t.press(k,16)
    if i%10==0: g.shot(f'/tmp/sev/v_{mode}_{i:03d}.png')
    m=t.loc()
    if not seen or seen[-1]!=m: seen.append(m); print(i,m,flush=True)
print('ながれ',seen)
