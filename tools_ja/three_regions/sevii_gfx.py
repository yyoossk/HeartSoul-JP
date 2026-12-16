# ナナシマ（FRLG）の人の見た目を ハート＆ソウルの絵に おきかえる
import json,re,glob
M={'BREAKABLE_ROCK_FRLG':'BREAKABLE_ROCK_HNS','CUTTABLE_TREE_FRLG':'CUTTABLE_TREE_HNS','PUSHABLE_BOULDER_FRLG':'PUSHABLE_BOULDER_HNS',
'CABLE_CLUB_RECEPTIONIST':'LINK_RECEPTIONIST_HNS','UNION_ROOM_RECEPTIONIST':'LINK_RECEPTIONIST_HNS','HIKER_FRLG':'HIKER_HNS',
'WOMAN_1_FRLG':'WOMAN_1_HNS','WOMAN_2_FRLG':'WOMAN_2_HNS','WOMAN_3_FRLG':'WOMAN_3_HNS','ROCKET_M':'ROCKET_M_HNS','ROCKET_F':'ROCKET_F_HNS',
'SAILOR_FRLG':'SAILOR_HNS','MAN':'MAN_HNS','BIKER':'BIKER_HNS','OLD_MAN_1':'OLD_MAN_HNS','OLD_MAN_2':'OLD_MAN_2_HNS','LASS_FRLG':'LASS_HNS',
'LITTLE_GIRL_FRLG':'LITTLE_GIRL_HNS','LITTLE_BOY_FRLG':'LITTLE_BOY_HNS','TRAINER_TOWER_DUDE':'BATTLE_TOWER_TRAINER_DUDE_HNS','NURSE_FRLG':'NURSE_HNS',
'SEAGALLOP':'SS_TIDAL','ROCKER':'ROCKER_HNS','MG_DELIVERYMAN':'MYSTERY_EVENT_DELIVERYMAN_HNS','OLD_WOMAN_FRLG':'OLD_WOMAN_HNS',
'PICNICKER_FRLG':'PICNICKER_HNS','BALDING_MAN':'BALDING_MAN_HNS','BUG_CATCHER_FRLG':'BUG_CATCHER_HNS','CAMPER_FRLG':'CAMPER_HNS',
'BATTLE_GIRL':'BATTLE_GIRL_HNS','SWIMMER_F_WATER':'SWIMMER_F_HNS','SWIMMER_M_WATER':'SWIMMER_M_HNS','SWIMMER_F_LAND':'SWIMMER_F_LAND_HNS',
'SWIMMER_M_LAND':'SWIMMER_M_HNS','FAT_MAN_FRLG':'FAT_MAN_HNS','CLERK':'MART_EMPLOYEE_HNS','BLACKBELT':'BLACK_BELT_HNS','BEAUTY_FRLG':'BEAUTY_HNS',
'FISHER':'FISHERMAN_HNS','COOLTRAINER_F':'COOLTRAINER_F_HNS','COOLTRAINER_M':'COOLTRAINER_M_HNS','YOUNGSTER_FRLG':'YOUNGSTER_HNS',
'GENTLEMAN_FRLG':'GENTLEMAN_HNS','SCIENTIST':'SCIENTIST_M_HNS','BOY':'BOY_2_HNS','TUBER_F_FRLG':'TUBER_F_HNS','TUBER_M_WATER':'TUBER_M_SWIMMING_HNS',
'SUPER_NERD':'SUPER_NERD_HNS','CHEF':'COOK_HNS','CHANNELER':'CHANNELER_HNS','GBA_KID':'GAMEBOY_KID_HNS','BLUE':'BLUE_HNS','BILL':'BILL_HNS',
'LORELEI':'COOLTRAINER_F_HNS','CAPTAIN':'CAPTAIN_HNS','WORKER_M':'WORKER_M_HNS','CELIO':'SCIENTIST_M_HNS','RUBY':'ITEM_BALL_HNS','SAPPHIRE':'ITEM_BALL_HNS'}
MON={'DODUO':'DODUO','NIDORAN_F':'NIDORAN_F','NIDORAN_M':'NIDORAN_M','PSYDUCK':'PSYDUCK','CHANSEY':'CHANSEY','WIGGLYTUFF':'WIGGLYTUFF','SEEL':'SEEL',
'PIKACHU_FRLG':'PIKACHU','SLOWPOKE':'SLOWPOKE','SLOWBRO':'SLOWBRO','MEOWTH':'MEOWTH','JIGGLYPUFF':'JIGGLYPUFF','PIDGEOT':'PIDGEOT','FEAROW':'FEAROW',
'LAPRAS_DOLL':'LAPRAS','MOLTRES':'MOLTRES','MACHOKE':'MACHOKE'}
def conv(g):
    k=g.replace('OBJ_EVENT_GFX_','')
    if k in M: return 'OBJ_EVENT_GFX_'+M[k]
    if k in MON: return 'OBJ_EVENT_GFX_MON_BASE+SPECIES_'+MON[k]
    return g
names=[l.strip() for l in open('data/maps/hns_extra.txt') if l.strip() and not l.startswith(('#','LAYOUT'))]
n=0
for nm in names:
    p='data/maps/%s/map.json'%nm; m=json.load(open(p)); ch=False
    for o in m.get('object_events',[]):
        g=o.get('graphics_id','')
        if conv(g)!=g: o['graphics_id']=conv(g); ch=True; n+=1
    if ch: open(p,'w').write(json.dumps(m,indent=2,ensure_ascii=False)+'\n')
files=['data/maps/%s/scripts.inc'%x for x in names]+['data/scripts/sevii_common.inc','data/scripts/trainers_sevii.inc','data/scripts/trainer_tower.inc']
rx=re.compile(r'\bOBJ_EVENT_GFX_(%s)\b'%'|'.join(sorted(list(M)+list(MON),key=len,reverse=True)))
k=0
for f in files:
    s=open(f,encoding='utf-8').read(); t=rx.sub(lambda mm: conv(mm.group(0)),s)
    if t!=s: open(f,'w',encoding='utf-8').write(t); k+=1
print('objects',n,'script files',k)
