import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
t=T(); g=t.g
def c(fn,*a): return int(t.g.call(sy[fn]|1,*a).split()[0],16)
t.script(t.warp('MAP_SIX_ISLAND_RUIN_VALLEY',255,24,25)+b'\x5a'); g.run(300)
g.hold('UP'); g.run(2); g.hold('none'); g.run(30)
print('pos',t.pos(),'check',c('CutMoveRuinValleyCheck'))
print('before mt',hex(c('MapGridGetMetatileIdAt',31,31)))
g.call(sy['CutMoveOpenDottedHoleDoor']|1); g.run(30)
print('after mt',hex(c('MapGridGetMetatileIdAt',31,31)),'beh',hex(c('MapGridGetMetatileBehaviorAt',31,31)))
g.shot('/tmp/aud2/cut.png')
# とびらへ　あるく
for k in ['UP']*3: g.hold(k); g.run(18); g.hold('none'); g.run(10)
g.run(200); print('loc',t.loc(),t.pos())
