import json,re,sys
exec(open('/home/claude/fr/jptext.py').read().split('# --- pokefirered')[0])
sys.path.insert(0,'/tmp/aud'); from files import *
F=json.load(open('/tmp/aud/fuzzy.json'))
OV={'FiveIsland_LostCave_Room10_Text_SelphyDefeat':0x16eac9,'FiveIsland_LostCave_Room10_Text_MayIAskYouToTakeMeHome':0x16eadd,
'FiveIsland_Meadow_Text_DoorNeedsTwoPasswords':0x17a6b4,'FiveIsland_MemorialPillar_Text_ScrubScrub':0x17aa4f,
'FiveIsland_MemorialPillar_Text_YourMonsLookHealthy':0x17aa59,'FiveIsland_MemorialPillar_Text_ThisIsWhereIBuriedMyOnix':0x17aa71,
'FourIsland_IcefallCave_Back_Text_ShutItLadyLeaveUsBe':0x16cd9d,'FourIsland_IcefallCave_Back_Text_LoreleiPlayerHelpMeKickPoachersOut':0x16cdbd,
'FourIsland_IcefallCave_Back_Text_GruntIntro':0x16ce2c,'FourIsland_IcefallCave_Back_Text_GruntDefeat':0x16ce4e,
'FourIsland_IcefallCave_Back_Text_LoreleiWhereHaveYouTakenMons':0x16ce58,'FourIsland_IcefallCave_Back_Text_NotTellingYouThat':0x16ce9d,
'FourIsland_IcefallCave_Back_Text_LoreleiWellDeepFreezeYou':0x16ceb2,'FourIsland_IcefallCave_Back_Text_OkayRocketWareHouseFiveIsland':0x16cf03,
'OneIsland_Text_BillLetsGoSeeCelio':0x173cfc,
'OneIsland_PokemonCenter_1F_Text_CelioCantBelieveYouCameOut':0x18fdb3,'OneIsland_PokemonCenter_1F_Text_BillHowsYourResearchComing':0x18fdc9,
'OneIsland_PokemonCenter_1F_Text_ThisIsMyBuddyCelio':0x18fded,'OneIsland_PokemonCenter_1F_Text_PlayerIsRisingPokemonChamp':0x18fe0a,
'OneIsland_PokemonCenter_1F_Text_PlayerIsReigningPokemonChamp':0x18fe29,'OneIsland_PokemonCenter_1F_Text_CelioThatsReallyImpressive':0x18fe44,
'OneIsland_PokemonCenter_1F_Text_BillBringMeUpToSpeed':0x18fe76,'OneIsland_PokemonCenter_1F_Text_CelioPCsCantLinkWithYours':0x18fe8c,
'OneIsland_PokemonCenter_1F_Text_BillLetMeHelpYou':0x18fec9,'OneIsland_PokemonCenter_1F_Text_CanYouDeliverThisMeteoritePlayer':0x18fefd,
'OneIsland_PokemonCenter_1F_Text_AcceptedMeteoriteFromBill':0x18ff8b,'OneIsland_PokemonCenter_1F_Text_CelioPleaseTakeThis':0x18ffa2,
'OneIsland_PokemonCenter_1F_Text_PassLetsYouTravelBetweenIslands':0x18ffc4,'OneIsland_PokemonCenter_1F_Text_ReceivedExtraPageForTownMap':0x18ffec,
'OneIsland_PokemonCenter_1F_Text_ReceivedTownMap':0x190008,'OneIsland_PokemonCenter_1F_Text_BillCatchYouLater':0x19001a,
'OneIsland_PokemonCenter_1F_Text_ObtainedTriPass':0x1908e7,
'SevenIsland_House_Room2_Text_MatchEndedUpDraw':0x18f2b4,'SevenIsland_House_Room1_Text_DrawWasIt':0x18f2c6,
'SevenIsland_House_Room1_Text_AstoundingBattle':0x18f303,'SevenIsland_House_Room1_Text_FeelYourDisappointment':0x18f35e,
'SevenIsland_SevaultCanyon_House_Text_ChanseyDanceJoinIn':0x192d22,'SevenIsland_SevaultCanyon_House_Text_WouldYouLikeToDance':0x192d43,
'SevenIsland_SevaultCanyon_House_Text_ComeOnDance':0x192d4b,'SevenIsland_SevaultCanyon_House_Text_DancedChanseyDance':0x192d51,
'SevenIsland_SevaultCanyon_House_Text_YoureAllChipperNow':0x192d64,
'SixIsland_DottedHole_SapphireRoom_Text_FoundSapphire':0x16d9ff,'SixIsland_DottedHole_SapphireRoom_Text_IWasRightInTailingYou':0x16da10,
'SixIsland_DottedHole_SapphireRoom_Text_SellToTeamRocketTellPassword':0x16da3f,
'SixIsland_RuinValley_Text_CantFigureOutHowToGetInside':0x17b19b,'SixIsland_RuinValley_Text_IFoundThisPlace':0x17b1b2,
'ThreeIsland_DunsparceTunnel_Text_StruckGoldThisIsForYou':0x16ec60,'ThreeIsland_DunsparceTunnel_Text_ThatsANugget':0x16ecba,
'ThreeIsland_DunsparceTunnel_Text_WhoopsBagCrammedFull':0x16ecee,
'TrainerTower_Lobby_Text_TrainersUpToFloorNum':0x16e0ae,'TrainerTower_Lobby_Text_TrainersUpEighthFloor':0x16e0eb,
'TrainerTower_Lobby_Text_LikeToChallengeTrainers':0x16e129,'TrainerTower_Lobby_Text_StartClockGetSetGo':0x16e13f,
'TrainerTower_Lobby_Text_PleaseVisitUsAgain':0x16e176,'TrainerTower_Lobby_Text_TooBadComeBackTryAgain':0x16e183,
'TwoIsland_JoyfulGameCorner_Text_PleaseHelpFindLostelle':0x190c7e,'TwoIsland_JoyfulGameCorner_Text_IsThisOnlyThreeIsland':0x190d01,
'TwoIsland_JoyfulGameCorner_Text_ThisIsTwoIslandMoveIt':0x190d54,'TwoIsland_JoyfulGameCorner_Text_TheseIslandsAreConfusing':0x190d8b,
'TwoIsland_JoyfulGameCorner_Text_PunkScuffedUpMyFloor':0x190da7,
'SixIsland_WaterPath_Text_SamirDefeat':0x17af87}
SKIP={'SevenIsland_House_Room1_Text_StrVar1_1','SevenIsland_House_Room1_Text_StrVar1_2','SevenIsland_House_Room1_Text_StrVar1_3','FourIsland_House1_Text_FatMan'}
miss=[m[1] for m in json.load(open('/tmp/aud/textdiff.json'))['miss']]+['SixIsland_WaterPath_Text_SamirDefeat']
def tostr(t):
    parts=re.split(r'(\\[nlp])',t); out=[];cur=''
    for p in parts:
        cur+=p
        if p in ('\\n','\\l','\\p'): out.append(cur); cur=''
    if cur: out.append(cur)
    return ''.join(f'\t.string "{x}"\n' for x in out)
eng={}
import glob
for f in glob.glob('/home/claude/pokefirered/data/maps/*/text.inc'):
    s=open(f).read()
    for m in re.finditer(r'(?m)^(\w+)::\n((?:\s*\.string\s+".*"\n)+)',s): eng[m.group(1)]=m.group(2)
done=0; report=[]
for f in FILES:
    s=open(f).read(); ch=False
    for k in miss:
        if k in SKIP: continue
        m=re.search(r'(?m)^('+k+r'::?\n)((?:\s*\.string\s+".*"\n)+)',s)
        if not m: continue
        a=OV.get(k, int(F[k][0][1],16) if k in F else None)
        t=decode(a)[0]
        if '{PLAYER}' in eng.get(k,'') and '{PLAYER}' not in t: t=t.replace('{STR_VAR_1}','{PLAYER}')
        new=tostr(t)
        if new!=m.group(2):
            s=s[:m.start(2)]+new+s[m.end(2):]; ch=True; done+=1; report.append((k,t[:60]))
    if ch: open(f,'w').write(s)
print('おきかえ',done)
for r in report: print(r[0][-45:],'|',r[1].replace('\\n','/').replace('\\l','/').replace('\\p','//'))
