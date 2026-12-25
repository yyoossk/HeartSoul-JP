import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
state=sys.argv[1]
t=T(); g=t.g
# つよい　ポケモンを　3びき
g.cmd('call','%X'%(sy['CreateScriptedWildMon']|1),'%X'%150,'%X'%100,'0'); g.run(2)
mon=g.read(sy['gEnemyParty'],100)
buf=mon*6; open('/tmp/sev/_p.bin','wb').write(buf); g.cmd('poke','%X'%sy['gPlayerParty'],'/tmp/sev/_p.bin'); g.w8(sy['gPlayerPartyCount'],6)
mv=b''.join(b'\x7b'+bytes([i,slot])+struct.pack('<H',m) for i in range(6) for slot,m in enumerate((94,58,85,53)))
t.script(mv); g.run(10)
s=b''
for f in range(0x888,0x890): s+=t.sf(f)   # BADGE09..16
s+=t.sf(0xa82)+t.sf(0x2084)+t.sf(0x2085)
if state=='early': s+=t.sv(0x4106,1)+t.sv(0x40d9,2)
else:
    s+=t.sf(0x3c6)+t.sv(0x4106,5)+t.sv(0x40d9,4)
    g.call(sy['EnableNationalPokedex']|1)
t.script(s); g.run(10)
print('count',g.r8(sy['gPlayerPartyCount'])); g.save_state(f'/tmp/sev/ev_{state}.ss'); print('ok',state)
