import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
def c(fn,*a): return int(t.g.call(sy[fn]|1,*a).split()[0],16)
t=T(); g=t.g
t.script(t.warp('MAP_FOUR_ISLAND_ICEFALL_CAVE_1F',0)); g.run(300)
print('loc',t.loc())
C=[(8,3),(10,5),(15,5),(8,9),(9,9),(16,9),(8,10),(9,10),(8,14)]
for x,y in C:
    b=c('MapGridGetMetatileBehaviorAt',x+7,y+7); mt=c('MapGridGetMetatileIdAt',x+7,y+7)
    print((x,y),'beh',hex(b),'thin',c('MetatileBehavior_IsThinIce',b),'mt',hex(mt))
print('cracked id behavior', hex(c('MetatileBehavior_IsCrackedIce', 0)))
for mtid in (0x35A,0x35B):
    g.call(sy['MapGridSetMetatileIdAt']|1,8+7,14+7,mtid)
    b=c('MapGridGetMetatileBehaviorAt',8+7,14+7); print(hex(mtid),'beh',hex(b),'cracked',c('MetatileBehavior_IsCrackedIce',b))
# 歩いて: (8,9)の　左　(7,9) から　右へ
t.script(t.warp('MAP_FOUR_ISLAND_ICEFALL_CAVE_1F',255,7,9)); g.run(300)
print('at',t.loc())
def step(k): g.hold(k); g.run(18); g.hold('none'); g.run(20)
step('RIGHT'); print('after1 mt',hex(c('MapGridGetMetatileIdAt',15,16)))
step('LEFT'); step('RIGHT'); g.run(200); print('after2',t.loc())
