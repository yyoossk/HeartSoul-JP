import sys; sys.path.insert(0,'/tmp/sev'); from lib import *
t=T(); g=t.g
VAR=0x4106
def var(v):
    return g.r16(sy['gSaveBlock3Ptr'] and 0) if 0 else None
g.call(sy['EnableNationalPokedex']|1)
t.script(t.sf(0x3c6)+t.sv(VAR,3)+t.warp('MAP_ONE_ISLAND_POKEMON_CENTER_1F',255,15,7)); g.run(400)
print('はじめ',t.loc(),t.pos())
def getvar(v):
    # VAR_RESULT に　うつして　よむ
    t.script(b'\x19'+struct.pack('<HH',0x800D,v)); g.run(3); return g.r16(sy['gSpecialVar_Result'])
def talk(tag,n=60,ans='A'):
    t.press('UP',20); t.press('A',30)
    for i in range(n):
        t.press(ans,16)
        if i%15==0: g.shot(f'/tmp/sev/c_{tag}_{i:02d}.png')
    for i in range(6): t.press('B',16)
    print(tag,'var',getvar(VAR),t.loc(),t.pos(),flush=True)
talk('ruby_req')
t.script(t.sf(0x2007)); g.run(10)
talk('ruby_give',90)
t.script(t.sf(0x2081)); g.run(10)
talk('sapphire',120)
