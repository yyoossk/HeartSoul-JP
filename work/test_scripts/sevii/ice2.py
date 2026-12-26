import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
t=T(); g=t.g
def c(fn,*a): return int(t.g.call(sy[fn]|1,*a).split()[0],16)
t.script(t.warp('MAP_FOUR_ISLAND_ICEFALL_CAVE_1F',255,7,9)); g.run(300)
print('at',t.loc(), c('MapGridGetMetatileIdAt',15,16))
def step(k): g.hold(k); g.run(18); g.hold('none'); g.run(20)
step('RIGHT'); g.run(20); print('after1 mt',hex(c('MapGridGetMetatileIdAt',15,16)))
step('LEFT'); step('RIGHT'); g.run(300); print('after2',t.loc())
g.shot('/tmp/aud2/ice.png')
