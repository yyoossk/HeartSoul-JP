import sys,struct; sys.path.insert(0,'/tmp/sev'); from lib import *
t=T('/tmp/sev/ev_late.ss'); g=t.g
def fc():
    b=g.r32(sy['gSaveBlock3Ptr'])+0x194
    out=[]
    for i in range(16):
        v=g.r16(b+2*i); out.append((v&3,(v>>2)&0xfff))
    return out
print('before',fc()[:3])
g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy['ViridianCity_School_EventScript_PokemonJournal'])
for i in range(30): g.run(20); g.press('A')
print('after',fc()[:3])
g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy['PewterCity_Gym_EventScript_BrockIntro'] if 'PewterCity_Gym_EventScript_BrockIntro' in sy else '%X'%sy['ViridianCity_School_EventScript_PokemonJournal'])
