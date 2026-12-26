import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
from PIL import Image
shots=[]
for fl,ty in (('MAP_TRAINER_TOWER_1F',0),('MAP_TRAINER_TOWER_3F',2),('MAP_TRAINER_TOWER_2F',1)):
    t=T('/tmp/sev/ev_late.ss'); g=t.g
    def sb3(): return g.r32(sy['gSaveBlock3Ptr'])
    b=sb3()+0x160; g.w32(b,ty); r=b+4+12*ty
    g.w32(r,100); g.w32(r+4,0xFFFFFF); g.w8(r+8,int(fl[-2])-1); g.w8(r+10,0x20)
    t.script(t.sv(0x410b,1)+t.warp(fl,0)); g.run(400)
    lab='TrainerTower_EventScript_DoubleBattleTriggerTop' if ty==1 else 'TrainerTower_EventScript_SingleBattleTrigger'
    g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy[lab])
    for i in range(14):
        g.run(30)
        if i in (3,6,9,12): g.shot('/tmp/aud2/_t.png'); shots.append(Image.open('/tmp/aud2/_t.png').copy())
        g.press('A')
W=Image.new('RGB',(960,160*3))
for i,s in enumerate(shots): W.paste(s,(240*(i%4),160*(i//4)))
W.save('/tmp/aud2/ttsp.png')
