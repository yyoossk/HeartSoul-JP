import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
t=T(); g=t.g
def c(fn,*a): return int(t.g.call(sy[fn]|1,*a).split()[0],16)
t.script(t.warp('MAP_SEVEN_ISLAND_SEVAULT_CANYON_TANOBY_KEY',0)); g.run(300)
print(t.loc())
for x,y in [(7,2),(9,8),(5,8),(9,6),(5,6),(10,4),(4,4)]:
    print((x,y),hex(c('MapGridGetMetatileBehaviorAt',x+7,y+7)))
