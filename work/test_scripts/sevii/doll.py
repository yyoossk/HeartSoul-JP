import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
def fg(f): return int(t.g.call(sy['FlagGet']|1,f).split()[0],16)&1
for n in (0,200):
    t=T(); g=t.g
    g.call(sy['SetGameStat']|1,10,n)
    t.script(t.warp('MAP_FOUR_ISLAND_LORELEIS_HOUSE',0)); g.run(300)
    print(n,t.loc(),[fg(f) for f in range(0xb78,0xb80)])
    g.shot(f'/tmp/aud2/doll{n}.png')
