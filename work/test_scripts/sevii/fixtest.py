import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
def sb3var(g,v): return g.r16(g.r32(sy['gSaveBlock3Ptr'])+0x100+(v-0x4100)*2)
def vget(t,v):
    t.script(b'\x19'+struct.pack('<HH',0x800D,v)); t.g.run(3); return t.g.r16(sy['gSpecialVar_Result'])
which=sys.argv[1]
if which=='pc':
    for setit in (1,0):
        t=T(); g=t.g
        s=(t.sf(0x20AA) if setit else b'')+t.warp('MAP_ONE_ISLAND_POKEMON_CENTER_1F',255,9,5); t.script(s); g.run(400)
        g.cmd('call','%X'%(sy['ScriptContext_SetupScript']|1),'%X'%sy['EventScript_PC']); g.run(90)
        g.shot(f'/tmp/sev/pc_{setit}.png'); print('pc',setit,t.loc())
elif which=='tanoby':
    for setit in (0,1):
        t=T('/tmp/sev/ev_late.ss'); g=t.g
        s=(t.sf(0x2086) if setit else b'')
        # 0x2088 は　あとで　ただしい　ばんごうに　おきかえる
        t.script(s+t.warp('MAP_SEVEN_ISLAND_TANOBY_RUINS_MONEAN_CHAMBER',255,11,14)); g.run(400)
        r=g.call(sy['GetCurrentMapWildMonHeaderId']|1); print('tanoby flag',setit,'header',r.split()[0] if r else r, t.loc())
elif which=='selphy':
    t=T('/tmp/sev/ev_late.ss'); g=t.g
    t.script(t.sv(0x410E,25)+t.sv(0x4110,0)+t.warp('MAP_FIVE_ISLAND',0)); g.run(400)
    print('before',vget(t,0x410E),vget(t,0x4110))
    for i in range(130):
        for k in ('LEFT','RIGHT'):
            g.hold(k); g.run(16); g.hold('none'); g.run(4)
    print('after',hex(vget(t,0x410E)),vget(t,0x4110))
elif which=='size':
    t=T(); g=t.g
    d0=vget(t,0x4040)
    g.call(sy['GetMagikarpSizeRecordInfo']|1); g.call(sy['GetHeracrossSizeRecordInfo']|1)
    print('VAR_DAYS',d0,vget(t,0x4040),'magikarp',hex(vget(t,0x4112)),'heracross',hex(vget(t,0x4111)))
