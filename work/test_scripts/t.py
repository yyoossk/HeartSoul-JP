import sys,os,shutil; sys.path.insert(0,'/home/claude/kjtest')
os.environ['ROMELF']='/tmp/reg/rom.elf'
from bot import Bot
mode=sys.argv[1]; out='/tmp/t7/'+mode; os.makedirs(out,exist_ok=True)
shutil.copy('/tmp/pg/k/cur.sav',out+'/c.sav')
b=Bot('/tmp/reg/rom.gba',out+'/c.sav','-',outdir=out)
b.wait(2)
for i in range(400):
    if b.in_overworld() and not b.busy() and i>40: break
    b.press('A',2,20)
b.wait(60)
def tp(mid,x,y):
    n,g=b.mapid[mid]; sb=b.sb1()
    b.cmd('w8 %x %x'%(sb+8,g)); b.cmd('w8 %x %x'%(sb+9,n)); b.cmd('w8 %x ff'%(sb+10))
    b.cmd('w16 %x %x'%(sb+12,x)); b.cmd('w16 %x %x'%(sb+14,y)); b.cmd('w16 %x %x'%(sb+4,x)); b.cmd('w16 %x %x'%(sb+6,y))
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_ContinueSavedGame']|1)); b.wait(200)
def fly(dx,dy,flag):
    b.go_map('MAP_CELADON_CITY'); b.wait(30); b.set_flag(flag)
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_OpenFlyMap']|1)); b.wait(90)
    for k in (['L']*(-dx) if dx<0 else ['R']*dx)+(['U']*(-dy) if dy<0 else ['D']*dy): b.press(k,2,12)
    b.press('A',2,10); b.wait(800); print('flew',mapid(),b.player())
def party2():
    P=b.S['gPlayerParty']; d=b.rd(P,100)
    for i in range(0,100,4): b.cmd('w32 %x %x'%(P+100+i, int.from_bytes(d[i:i+4],'little')))
    b.cmd('w8 %x 2'%b.S['gPlayerPartyCount'])
def setcoins(v):
    key=b.r32(b.r32(b.S['gSaveBlock2Ptr'])+172)&0xffff
    b.cmd('w16 %x %x'%(b.sb1()+1176,v^key))
def talk(x,y,d):
    b.goto([(x,y)]); b.press(d,2,10); b.press('A',2,20)
def mapid(): return b.maps.get(b.mapkey(),{}).get('id')
def shots(tag,n=1,gap=20):
    for i in range(n): b.wait(gap); b.shot_now(tag)
if mode=='fly':
    b.go_map('MAP_CELADON_CITY'); b.wait(30)
    for f in ('FLAG_VISITED_ROUTE4','FLAG_VISITED_ROUTE10','FLAG_VISITED_CERULEAN_CITY'): b.set_flag(f)
    for seq,tag in ((['L','U','U','U'],'r4road'),(['L','L','L','U','U','U'],'r4pc')):
        b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_OpenFlyMap']|1)); b.wait(90); b.shot_now('open')
        for k in seq: b.press(k,2,12)
        b.shot_now(tag+'_cur'); b.press('A',2,10); shots(tag,6,30)
        print(tag,'->',mapid(),b.player())
        if tag=='r4road':
            for i in range(3): b.press('B',2,30)
            b.wait(120)
elif mode=='fly2':
    b.go_map('MAP_CELADON_CITY'); b.wait(30)
    for f in ('FLAG_VISITED_ROUTE4','FLAG_VISITED_ROUTE10'): b.set_flag(f)
    for dx in range(1,7):
        b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_OpenFlyMap']|1)); b.wait(90)
        for k in ['L']*dx+['U','U','U']: b.press(k,2,12)
        b.shot_now('c%d'%dx); b.press('A',2,10); b.wait(240)
        print(dx,'->',mapid(),b.player()); b.shot_now('a%d'%dx)
        if mapid()!='MAP_CELADON_CITY': break
        for i in range(2): b.press('B',2,30)
        b.wait(150)
elif mode.startswith('fx'):
    dx=int(mode[2:])
    b.go_map('MAP_CELADON_CITY'); b.wait(30)
    for f in ('FLAG_VISITED_ROUTE4','FLAG_VISITED_ROUTE10'): b.set_flag(f)
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_OpenFlyMap']|1)); b.wait(90)
    for k in ['L']*dx+['U','U','U']: b.press(k,2,12)
    b.shot_now('c'); b.press('A',2,10)
    for i in range(8): b.wait(100); b.shot_now('a')
    print(mode,'->',mapid(),b.player())
elif mode=='forest2':
    fly(-7,2,'FLAG_VISITED_VIRIDIAN_CITY'); b.go_map('MAP_VIRIDIAN_FOREST'); b.goto([(2,60),(3,60),(2,59),(3,59),(4,60)]); print(mapid(),b.player()); shots('f',1)
    for k in 'UUUUUUUUUU': b.press(k,16,4)
    shots('g',1)
    for k in 'DDDDDDDDDDDDDDD': b.press(k,16,4)
    shots('h',1)
elif mode=='prize2':
    key=b.r32(b.r32(b.S['gSaveBlock2Ptr'])+172)&0xffff
    KI=b.sb1()+1380+944
    for i in range(40):
        if b.r16(KI+i*4)==0:
            b.cmd('w16 %x %x'%(KI+i*4,718)); b.cmd('w16 %x %x'%(KI+i*4+2,1^key)); print('coincase slot',i); break
    b.set_flag('FLAG_KJ_GOT_COIN_CASE'); b.go_map('MAP_CELADON_CITY_GAME_CORNER_PRIZE_ROOM'); setcoins(9999); print(mapid(),b.player())
    talk(4,4,'U'); shots('t',3,40)
    for i in range(6): b.press('A',2,40); b.shot_now('p')
    print('party',b.r8(b.S['gPlayerPartyCount']))
elif mode=='daycare2':
    fly(3,-3,'FLAG_VISITED_CERULEAN_CITY'); b.go_map('MAP_ROUTE5_POKEMON_DAY_CARE'); party2(); print(mapid(),b.player(),'party',b.r8(b.S['gPlayerPartyCount']))
    talk(4,5,'U')
    for i in range(30): b.press('A',2,40); b.shot_now('d')
    print('party after',b.r8(b.S['gPlayerPartyCount']), 'dc species', b.r16(b.r32(b.S['gSaveBlock3Ptr'])+52))
elif mode=='safari':
    fly(1,6,'FLAG_VISITED_FUCHSIA_CITY'); b.go_map('MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE'); print(mapid(),b.player())
    b.goto([(4,3)])
    for i in range(20): b.press('A',2,40); b.shot_now('e')
    b.wait(200); print('in',mapid(),b.player())
    b.cmd('w16 %x 1'%b.S['gSafariZoneStepCounter'])
    for k in 'DUDU': b.press(k,16,10)
    for i in range(20): b.press('A',2,40); b.shot_now('x')
    b.wait(200); print('out',mapid(),b.player(), 'var', b.var('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE'))
    for i in range(10): b.press('A',2,30)
    for k in 'DDDD': b.press(k,16,10)
    b.wait(120); print('city',mapid(),b.player())
    for k in 'UUU': b.press(k,16,10)
    for i in range(6): b.wait(30); b.shot_now('re')
    print('re',mapid(),b.player(),b.busy())
elif mode=='key':
    b.go_map('MAP_CELADON_CITY_POKEMON_CENTER_1F')
    b.press('START',2,30); b.shot_now('m'); b.press('DOWN',2,10); b.press('DOWN',2,10); b.press('DOWN',2,10); b.shot_now('m2'); b.press('A',2,90); b.shot_now('bag')
    for i in range(5): b.press('RIGHT',2,30); b.shot_now('pk%d'%i)
    for i in range(5): b.press('DOWN',2,12)
    b.shot_now('sel'); b.press('A',2,30); b.shot_now('menu'); b.press('A',2,60)
    for i in range(4): b.wait(30); b.shot_now('msg')
elif mode=='jar':
    fly(3,-3,'FLAG_VISITED_CERULEAN_CITY'); b.go_map('MAP_CERULEAN_CITY_HOUSE5'); print(mapid(),b.player())
    objs=[o for o in b.objects() if o['lid'] not in (0,0xFF,0xFE)]; o=objs[0]; print(o['x'],o['y'])
    adj=[(o['x']+dx,o['y']+dy) for dx,dy in((0,1),(1,0),(-1,0),(0,-1))]
    b.goto(adj); px,py,_=b.player()
    d={(0,-1):'UP',(0,1):'DOWN',(-1,0):'LEFT',(1,0):'RIGHT'}.get((o['x']-px,o['y']-py),'UP')
    b.press(d,2,10); b.press('A',2,40)
    for i in range(12): b.shot_now('j'); b.press('A',2,40)
    print('jar flag', b.flag('FLAG_KJ_GOT_POWDER_JAR'))
elif mode=='stuck':
    fly(1,6,'FLAG_VISITED_FUCHSIA_CITY')
    b.set_var('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE',2)
    b.go_map('MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE'); 
    for i in range(6): b.wait(30); b.shot_now('s')
    print('after enter',mapid(),b.player(),'var',b.var('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE'),'busy',b.busy())
    for k in 'UUULL': b.press(k,16,6)
    print('moved',b.player()); b.shot_now('mv')
elif mode=='balls':
    fly(1,6,'FLAG_VISITED_FUCHSIA_CITY'); b.go_map('MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE')
    b.goto([(4,3)])
    for i in range(20): b.press('A',2,40)
    b.wait(200); print('in',mapid(),b.player())
    b.cmd('w8 %x 0'%b.S['gNumSafariBalls'])
    import time
    b.set_var('VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE',2)
    b.cmd('w32 %x %x'%(b.S['gMain']+4,b.S['CB2_ReturnToField']|1)) if False else None
    # ボールが 0 のとき あるくと おわる（SafariZoneCheck）— かわりに スクリプトを よぶ
    for k in 'DUDUDU': b.press(k,16,10)
    for i in range(20): b.press('A',2,40); b.shot_now('x')
    b.wait(200); print('out',mapid(),b.player())
elif mode=='forest':

    b.go_map('MAP_VIRIDIAN_FOREST'); print(mapid(),b.player())
    b.goto([(1,59),(2,59),(3,59),(2,60),(3,62)]); print(b.player()); shots('f',1)
    for k in 'LLLLDDD': b.press(k,16,4)
    shots('g',1)
elif mode=='prize':
    key=b.r32(b.r32(b.S['gSaveBlock2Ptr'])+172)&0xffff
    KI=b.sb1()+1380+944
    for i in range(40):
        if b.r16(KI+i*4)==0:
            b.cmd('w16 %x %x'%(KI+i*4,718)); b.cmd('w16 %x %x'%(KI+i*4+2,1^key)); print('coincase slot',i); break
    b.set_flag('FLAG_KJ_GOT_COIN_CASE'); b.go_map('MAP_CELADON_CITY_GAME_CORNER_PRIZE_ROOM'); print(mapid(),b.player())
    b.cmd('w16 %x %x'%(b.sb1()+0 if False else 0,0)) if False else None
    import struct
    # coins via SetCoins: write gSaveBlock1Ptr->coins is encrypted; call script? use flag item coin case
    objs=[o for o in b.objects() if o['lid'] not in (0,0xFF)]
    print([(o['lid'],o['x'],o['y']) for o in objs])
elif mode=='daycare':
    b.go_map('MAP_ROUTE5_POKEMON_DAY_CARE'); print(mapid(),b.player())
    objs=[o for o in b.objects() if o['lid'] not in (0,0xFF)]
    print([(o['lid'],o['x'],o['y']) for o in objs])
b.save(out+'/end.ss')
os._exit(0)
