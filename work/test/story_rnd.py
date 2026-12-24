# ランダム（やせい・トレーナー・1-3せだい）と　てきの　こたいち・どりょくちを　しらべる
import os, struct
from bot import Bot
ROM='/tmp/reg/rom.gba'
START_STATE='/tmp/t7/ng/new.ss'; START_SAV='/tmp/t7/ng/c.sav'
ORD=['GAEM','GAME','GEAM','GEMA','GMAE','GMEA','AGEM','AGME','AEGM','AEMG','AMGE','AMEG','EGAM','EGMA','EAGM','EAMG','EMGA','EMAG','MGAE','MGEA','MAGE','MAEG','MEGA','MEAG']
def decode(b, addr):
    d=b.rd(addr,0x50); pers,otid=struct.unpack('<II',d[:8])
    if pers==0 and otid==0: return None
    key=pers^otid
    raw=b''.join(struct.pack('<I',struct.unpack('<I',d[0x20+4*k:0x24+4*k])[0]^key) for k in range(12))
    o=ORD[pers%24]; sub=lambda c: raw[o.index(c)*12:o.index(c)*12+12]
    sp=struct.unpack('<H',sub('G')[:2])[0]&0x7ff
    ev=list(sub('E')[:6]); iv=struct.unpack('<I',sub('M')[4:8])[0]
    ivs=[(iv>>(5*i))&31 for i in range(6)]
    return sp,ivs,ev
def enemy(b):
    out=[]
    for i in range(6):
        m=decode(b,b.S['gEnemyParty']+i*0x64)
        if m: out.append(m)
    return out
_orig=Bot.battle
def battle(self):
    for k in range(30):
        if enemy(self): break
        self.wait(10)
    self.log('ENEMY', 'trainer' if self.r32(self.S['gBattleTypeFlags'])&8 else 'wild', self.r32(self.S['gTrainerBattleParameter']+2)&0xffff if 'gTrainerBattleParameter' in self.S else '', enemy(self))
    return _orig(self)
Bot.battle=battle
def setchal(b):
    s3=b.r32(b.S['gSaveBlock3Ptr'])+16
    mode=os.environ.get('CHAL','wild,trainer,gen3,iv,ev')
    w=lambda o,v: b.cmd('w8 %x %x'%(s3+o,v))
    if 'wild' in mode: w(4,b.r8(s3+4)|0x02)
    if 'gen3' in mode: w(5,b.r8(s3+5)|0x80)
    if 'trainer' in mode: w(5,b.r8(s3+5)|0x02)
    if 'iv' in mode: w(10,(b.r8(s3+10)&~0x18)|0x08)
    if 'ev' in mode: w(10,(b.r8(s3+10)&~0x60)|0x20)
    if 'nuz' in mode: w(6,b.r8(s3+6)|4); w(11,b.r8(s3+11)|0x0c)
    b.log('CHAL', mode, [hex(b.r8(s3+i)) for i in range(4,12)])
    return True
def party(b):
    b.log('PARTY', [m[0] for m in [decode(b,b.S['gPlayerParty']+i*0x64) for i in range(6)] if m])
    return True
def enc(b, n=3):
    for r in range(n):
        gt=b.grass_tiles(); x,y,_=b.player()
        pairs=[(a,c) for a,c in gt if (a+1,c) in gt]; pairs.sort(key=lambda t: abs(t[0]-x)+abs(t[1]-y))
        if pairs: b.goto([pairs[0]])
        for k in range(200):
            b.cmd('p R 16'); b.cmd('p L 16')
            if b.in_battle(): break
        b.wait(200)
        b.log('ENC', r, b.maps.get(b.mapkey(),{}).get('id'), enemy(b), 'blocked', b.r8(b.S['NuzlockeIsCaptureBlocked']), 'sc', b.r8(b.S['NuzlockeIsSpeciesClauseActive']), 'fl', b.rd(b.r32(b.S['gSaveBlock3Ptr'])+16+12,16).hex())
        b.shot_now('enc%d'%r)
        for k in range(40):
            if not b.in_battle(): break
            b.press('B',2,10); b.cmd('p R 4'); b.cmd('p D 4'); b.press('A',2,30)
        b.handle_busy()
    return True
from story_kanto import oak_intro, pallet_lady
STEPS0=[('setchal',),('oak_intro',),('talk','BulbasaurBall'),('busy',),('party',),('map','MAP_PALLET_TOWN'),('pallet_lady',),('map','MAP_ROUTE1'),('enc',3)]
STEPS=STEPS0[:5]+[('map','MAP_PALLET_TOWN'),('pallet_lady',),('map','MAP_VIRIDIAN_CITY_MART'),('busy',),('map','MAP_PALLET_TOWN_PROFESSOR_OAKS_LAB'),('talk','ProfOak'),('busy',),('map','MAP_ROUTE22'),('enc',2)]
