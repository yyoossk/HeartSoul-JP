import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
STATUS=sy['sGlobalScriptContextStatus']
def busy(t): return t.g.r8(STATUS)!=2 or not t.ow()
def tower(g):
    a=g.r32(sy['gSaveBlock3Ptr'])+0x160; d=g.read(a,52); mode=struct.unpack_from('<I',d,0)[0]
    r=[struct.unpack_from('<IIBBB',d,4+12*i) for i in range(4)]; return mode,r
def run_until_idle(t,maxf=12000):
    g=t.g; idle=0
    for f in range(0,maxf,20):
        if busy(t):
            k=['B','LEFT','UP','A','A','A','DOWN','A','A'][(f//20)%9] if t.cb()==sy['BattleMainCB2'] else 'A'
            g.hold(k); g.run(4); g.hold('none'); g.run(16); idle=0
            if f%1200==0 and f<9000: g.shot(f'/tmp/sev/tq_{f//1200}.png')
        else:
            g.run(20); idle+=1
            if idle>4: return f
    return None
mode=int(sys.argv[1])
t=T('/tmp/sev/ev_late.ss'); g=t.g
t.script(t.warp('MAP_TRAINER_TOWER_LOBBY',255,9,4)); g.run(400)
g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy['TrainerTower_Lobby_EventScript_EntryTrigger'])
for i in range(8): t.press('A',24)
t.press('A',40)
for i in range(mode): t.press('DOWN',12)
t.press('A',30)
for i in range(12): t.press('A',24)
print('start',tower(g))
t.script(t.warp('MAP_TRAINER_TOWER_1F',1)); g.run(500)
trig={0:'TrainerTower_EventScript_SingleBattleTrigger',1:'TrainerTower_EventScript_DoubleBattleTriggerTop',2:'TrainerTower_EventScript_SingleBattleTrigger',3:'TrainerTower_EventScript_SingleBattleTrigger'}[mode]
g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy[trig])
print('battle end frames',run_until_idle(t)); g.shot(f'/tmp/sev/tp_{mode}.png')
print('after 1F',tower(g), t.loc())
