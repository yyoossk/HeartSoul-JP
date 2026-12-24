import os
ROM='/tmp/reg/rom.gba'
START_STATE='/tmp/t7/ng/new.ss'; START_SAV='/tmp/t7/ng/c.sav'
def setchal(b):
    s3=b.r32(b.S['gSaveBlock3Ptr'])+16
    mode=os.environ.get('CHAL','')
    if 'fire' in mode: b.cmd('w8 %x %x'%(s3+7,(b.r8(s3+7)&0xe0)|11))
    if 'rand' in mode: b.cmd('w8 %x %x'%(s3+5,b.r8(s3+5)|0x40))
    if 'nuz' in mode: b.cmd('w8 %x %x'%(s3+6,b.r8(s3+6)|4))
    b.log('CHAL', mode, [hex(b.r8(s3+i)) for i in range(4,9)])
    return True
def party(b):
    b.log('PARTY', [(m.get('species'),m.get('level')) for m in b.party()], 'startnuz', b.flag('FLAG_START_NUZLOCKE'), 'pokeget', b.flag('FLAG_SYS_POKEMON_GET'))
    b.shot_now('party')
    return True
STEPS=[('setchal',),('oak_intro',),('talk','BulbasaurBall'),('busy',),('party',),('map','MAP_PALLET_TOWN'),('pallet_lady',),('map','MAP_VIRIDIAN_CITY_MART'),('map','MAP_PALLET_TOWN_PROFESSOR_OAKS_LAB'),('talk','ProfOak'),('busy',),('party',)]
from story_kanto import oak_intro, pallet_lady
import struct
ORD=['GAEM','GAME','GEAM','GEMA','GMAE','GMEA','AGEM','AGME','AEGM','AEMG','AMGE','AMEG','EGAM','EGMA','EAGM','EAMG','EMGA','EMAG','MGAE','MGEA','MAGE','MAEG','MEGA','MEAG']
def species_list(b):
    n=b.r8(b.S['gPlayerPartyCount']); out=[]
    for i in range(n):
        d=b.rd(b.S['gPlayerParty']+i*0x64,0x50)
        pers,otid=struct.unpack('<II',d[:8]); key=pers^otid
        raw=b''.join(struct.pack('<I',struct.unpack('<I',d[0x20+4*k:0x24+4*k])[0]^key) for k in range(12))
        o=ORD[pers%24].index('G'); sp=struct.unpack('<H',raw[o*12:o*12+2])[0]&0x7ff
        out.append(sp)
    return out
def party(b):
    b.log('PARTY', species_list(b), 'startnuz', b.flag('FLAG_START_NUZLOCKE'), 'pokeget', b.flag('FLAG_SYS_POKEMON_GET'))
    b.shot_now('party')
    return True
def enc(b, n=2):
    for r in range(n):
        gt=b.grass_tiles(); x,y,_=b.player()
        pairs=[(a,c) for a,c in gt if (a+1,c) in gt]; pairs.sort(key=lambda t: abs(t[0]-x)+abs(t[1]-y))
        if pairs: b.goto([pairs[0]])
        for k in range(150):
            b.cmd('p R 16'); b.cmd('p L 16')
            if b.in_battle(): break
        b.wait(200)
        s3=b.r32(b.S['gSaveBlock3Ptr'])+16
        b.log('ENC', r, 'inbattle', b.in_battle(), 'blocked', b.r8(b.S['NuzlockeIsCaptureBlocked']), 'flags', b.rd(s3+16,16).hex() if False else '', 'startnuz', b.flag('FLAG_START_NUZLOCKE'))
        b.shot_now('enc%d'%r)
        # にげる
        for k in range(40):
            if not b.in_battle(): break
            b.press('B',2,10); b.cmd('p R 4'); b.cmd('p D 4'); b.press('A',2,30)
        b.handle_busy()
    return True
STEPS=STEPS+[('map','MAP_ROUTE1'),('enc',3)]
if os.environ.get('SHORT'): STEPS=STEPS[:5]
