import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
t=T(); g=t.g
def sb3(): return g.r32(sy['gSaveBlock3Ptr'])
t.script(t.warp('MAP_TRAINER_TOWER_ROOF',0)); g.run(300)
b=sb3()+0x160
g.w32(b,0)  # challenge 0
r=b+4
g.w32(r,5*60*60+30*60)   # timer 5:30
g.w32(r+4,0x00FFFFFF)    # bestTime large
g.w8(r+8,8); g.w8(r+10,0x20)  # floorsCleared 8, validated
print('loc',t.loc())
g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy['TrainerTower_EventScript_SpeakToOwner'])
for i in range(40):
    g.run(20)
    if i%4==0: g.shot(f'/tmp/aud2/tt_{i:02d}.png')
    g.press('A')
print('rec after', hex(g.r32(r)), hex(g.r32(r+4)), g.r8(r+8), hex(g.r8(r+10)))
