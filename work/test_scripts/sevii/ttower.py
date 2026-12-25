import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
STATUS=sy['sGlobalScriptContextStatus']
for mode in range(4):
    t=T('/tmp/sev/ev_late.ss'); g=t.g
    t.script(t.warp('MAP_TRAINER_TOWER_LOBBY',255,9,4)); g.run(400)
    g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy['TrainerTower_Lobby_EventScript_EntryTrigger'])
    for i in range(8): t.press('A',24)
    g.shot(f'/tmp/sev/tm_{mode}.png')
    t.press('A',40); g.shot(f'/tmp/sev/tm_{mode}.png')
    for i in range(mode): t.press('DOWN',12)
    t.press('A',30)
    for i in range(12): t.press('A',24)
    t.script(t.warp('MAP_TRAINER_TOWER_1F',1))
    g.run(300)
    pc=int(g.cmd('reg',15),16)
    lay=g.r16(sy['gMapHeader']+0x12)
    g.shot(f'/tmp/sev/tt_{mode}.png')
    print('mode',mode,t.loc(),'layout',lay,'pc',hex(pc),'cb',hex(t.cb()),flush=True)
