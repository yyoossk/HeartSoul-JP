PalletTown_PlayersHouse_1F_Frlg_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, PalletTown_PlayersHouse_1F_OnFrame_KJ
	.byte 0

@ カントー＆ジョウト: カントーの殿堂入りのあと　それから3ねん……　オーキドはかせに　よばれる
PalletTown_PlayersHouse_1F_OnFrame_KJ:
	map_script_2 VAR_TEMP_9, 0, KJ_EventScript_ThreeYearsLater
	map_script_2 VAR_TEMP_9, 1, PalletTown_PlayersHouse_1F_EventScript_MomCallsKj
	.2byte 0

PalletTown_PlayersHouse_1F_EventScript_Mom::
	lock
	faceplayer
PalletTown_PlayersHouse_1F_EventScript_MomTalkKj::
	goto_if_set FLAG_KJ_BEAT_RIVAL_IN_OAKS_LAB, PalletTown_PlayersHouse_1F_EventScript_MomHeal
	checkplayergender
	call_if_eq VAR_RESULT, MALE, PalletTown_PlayersHouse_1F_EventScript_MomOakLookingForYouMale
	call_if_eq VAR_RESULT, FEMALE, PalletTown_PlayersHouse_1F_EventScript_MomOakLookingForYouFemale
	call_if_unset FLAG_SYS_POKENAV_GET, PalletTown_PlayersHouse_1F_EventScript_MomGivePokeGearKj
	call_if_unset FLAG_SYS_B_DASH, PalletTown_PlayersHouse_1F_EventScript_MomGiveShoesKj
	closemessage
	applymovement LOCALID_PLAYERS_HOUSE_1F_MOM, Common_Movement_FaceOriginalDirection
	waitmovement 0
	release
	end

PalletTown_PlayersHouse_1F_EventScript_MomOakLookingForYouMale::
	msgbox PalletTown_PlayersHouse_1F_Text_AllBoysLeaveOakLookingForYou
	return

PalletTown_PlayersHouse_1F_EventScript_MomOakLookingForYouFemale::
	msgbox PalletTown_PlayersHouse_1F_Text_AllGirlsLeaveOakLookingForYou
	return

PalletTown_PlayersHouse_1F_EventScript_MomHeal::
	msgbox PalletTown_PlayersHouse_1F_Text_YouShouldTakeQuickRest
	closemessage
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox PalletTown_PlayersHouse_1F_Text_LookingGreatTakeCare
	release
	end

@ Displays special text if interacted with from side or back (which are normally inaccessible)
PalletTown_PlayersHouse_1F_EventScript_TV::
	lockall
	goto_if_eq VAR_FACING, DIR_NORTH, PalletTown_PlayersHouse_1F_EventScript_TVScreen
	msgbox PalletTown_PlayersHouse_1F_Text_OopsWrongSide
	releaseall
	end

PalletTown_PlayersHouse_1F_EventScript_TVScreen::
	checkplayergender
	call_if_eq VAR_RESULT, MALE, PalletTown_PlayersHouse_1F_EventScript_TVScreenMale
	call_if_eq VAR_RESULT, FEMALE, PalletTown_PlayersHouse_1F_EventScript_TVScreenFemale
	releaseall
	end

PalletTown_PlayersHouse_1F_EventScript_TVScreenMale::
	msgbox PalletTown_PlayersHouse_1F_Text_MovieOnTVFourBoysOnRailroad
	return

PalletTown_PlayersHouse_1F_EventScript_TVScreenFemale::
	msgbox PalletTown_PlayersHouse_1F_Text_MovieOnTVGirlOnBrickRoad
	return

PalletTown_PlayersHouse_1F_Text_AllBoysLeaveOakLookingForYou::
	.string "おかあさん“…　そうね\n"
	.string "おとこのこは　いつか\l"
	.string "たびに　でるもの　なのよ\l"
	.string "うん…　テレビの　はなしよ！\p"
	.string "そういえば\n"
	.string "となりの　オーキドはかせが\l"
	.string "あなたを　よんでたわよ$"

PalletTown_PlayersHouse_1F_Text_AllGirlsLeaveOakLookingForYou::
	.string "おかあさん“…　そうね\n"
	.string "おんなのこって　いつも\l"
	.string "たびを　ゆめみて　いるものよ\l"
	.string "うん…　テレビの　はなしよ！\p"
	.string "そういえば\n"
	.string "となりの　オーキドはかせが\l"
	.string "あなたを　よんでたわよ$"

PalletTown_PlayersHouse_1F_Text_YouShouldTakeQuickRest::
	.string "おかあさん“{PLAYER}…！\n"
	.string "すこし　やすんで　いったら\l"
	.string "どうかしら…？\l"
	.string "…　…　…$"

PalletTown_PlayersHouse_1F_Text_LookingGreatTakeCare::
	.string "おかあさん“あらあら！\n"
	.string "あなたも　ポケモンも\l"
	.string "げんき　いっぱいね！\l"
	.string "それじゃ　きを　つけて！\l"
	.string "いってらっしゃい！$"

PalletTown_PlayersHouse_1F_Text_MovieOnTVFourBoysOnRailroad::
	.string "テレビで　えいがを　やってる！\n"
	.string "おとこのこが　４にん\l"
	.string "せんろのうえを　あるいてる…\p"
	.string "…　ぼくも　もう　いかなきゃ！$"

PalletTown_PlayersHouse_1F_Text_MovieOnTVGirlOnBrickRoad::
	.string "テレビで　えいがを　やってる！\n"
	.string "おさげの　おんなのこが\l"
	.string "れんがの　みちを　あるいてる…\p"
	.string "…もう　いかなきゃ！$"

PalletTown_PlayersHouse_1F_Text_OopsWrongSide::
	.string "みえない……$"

@ カントー＆ジョウト: さいしょに　おかあさんから　ポケギアと　ランニングシューズを　もらう
PalletTown_PlayersHouse_1F_EventScript_MomGivePokeGearKj::
	msgbox PalletTown_PlayersHouse_1F_Text_MomTakeThisKj
	playfanfare MUS_REGISTER_MATCH_CALL
	message PalletTown_PlayersHouse_1F_Text_ObtainedPokeGearKj
	waitmessage
	waitfanfare
	setflag FLAG_SYS_POKENAV_GET
	setflag FLAG_HAS_MATCH_CALL
	setflag FLAG_RECEIVED_POKENAV
	setflag FLAG_ADDED_MATCH_CALL_TO_POKENAV
	msgbox PalletTown_PlayersHouse_1F_Text_ExplainPokeGearKj
	return

PalletTown_PlayersHouse_1F_EventScript_MomGiveShoesKj::
	msgbox PalletTown_PlayersHouse_1F_Text_WearShoesKj
	playfanfare MUS_OBTAIN_ITEM
	message PalletTown_PlayersHouse_1F_Text_SwitchShoesKj
	waitmessage
	waitfanfare
	setflag FLAG_RECEIVED_RUNNING_SHOES
	setflag FLAG_SYS_B_DASH
	msgbox PalletTown_PlayersHouse_1F_Text_ExplainShoesKj
	return

PalletTown_PlayersHouse_1F_Text_MomTakeThisKj::
	.string "おかあさん“そうそう！\n"
	.string "たびに　でるなら\l"
	.string "これを　もって　いきなさい！$"

PalletTown_PlayersHouse_1F_Text_ObtainedPokeGearKj::
	.string "{PLAYER}は\n"
	.string "ポケギアを　てにいれた！$"

PalletTown_PlayersHouse_1F_Text_ExplainPokeGearKj::
	.string "おかあさん“でんわばんごうは\n"
	.string "メモリーに　はいってるの\p"
	.string "わたしの　ばんごうも\n"
	.string "いれて　おいたわよ\p"
	.string "こまった　ときは\n"
	.string "いつでも　でんわしてね！$"

PalletTown_PlayersHouse_1F_Text_WearShoesKj::
	.string "おかあさん“それと\n"
	.string "ランニングシューズも\l"
	.string "わすれないでね！$"

PalletTown_PlayersHouse_1F_Text_SwitchShoesKj::
	.string "{PLAYER}は　ランニングシューズに\n"
	.string "はきかえた！$"

PalletTown_PlayersHouse_1F_Text_ExplainShoesKj::
	.string "おかあさん“これを　はいて\n"
	.string "Bボタンを　おすと\l"
	.string "はやく　はしれるわよ！$"

@ カントー＆ジョウト: 2かいから　おりてくると　おかあさんに　よばれて　じぶんから　ちかづく（ポケギアを　もらう　まえ）
PalletTown_PlayersHouse_1F_EventScript_MomCallsKj::
	setvar VAR_TEMP_9, 2
	goto_if_set FLAG_SYS_POKENAV_GET, PalletTown_PlayersHouse_1F_EventScript_MomCallsEndKj
	getplayerxy VAR_0x8004, VAR_0x8005
	goto_if_ne VAR_0x8004, 10, PalletTown_PlayersHouse_1F_EventScript_MomCallsEndKj
	goto_if_ne VAR_0x8005, 2, PalletTown_PlayersHouse_1F_EventScript_MomCallsEndKj
	lockall
	playse SE_PIN
	applymovement LOCALID_PLAYERS_HOUSE_1F_MOM, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_PLAYERS_HOUSE_1F_MOM, Common_Movement_FaceRight
	waitmovement 0
	msgbox PalletTown_PlayersHouse_1F_Text_MomCallsKj
	closemessage
	applymovement LOCALID_PLAYER, PalletTown_PlayersHouse_1F_Movement_ToMomKj
	waitmovement 0
	goto PalletTown_PlayersHouse_1F_EventScript_MomTalkKj
	end

PalletTown_PlayersHouse_1F_EventScript_MomCallsEndKj::
	end

PalletTown_PlayersHouse_1F_Movement_ToMomKj:
	walk_down
	walk_down
	walk_left
	face_left
	step_end

PalletTown_PlayersHouse_1F_Text_MomCallsKj::
	.string "おかあさん“あら　{PLAYER}！\n"
	.string "ちょっと　こっちに　いらっしゃい！$"
