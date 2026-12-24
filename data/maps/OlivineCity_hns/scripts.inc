OlivineCity_hns_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, OlivineCity_MapScript_OnTransition
	map_script MAP_SCRIPT_ON_RESUME, SetTimeEncounters
	map_script MAP_SCRIPT_ON_FRAME_TABLE, OlivineCity_OnFrame
	.byte 0

OlivineCity_MapScript_OnTransition::
	setflag FLAG_VISITED_OLIVINE_CITY  @ 3ちほうばん: そらをとぶの ばしょ（どの みちから きても）
	callnative SetTimeBasedEncounters
	goto_if_ge VAR_OLIVINE_CITY_STATE, 5, OlivineCity_MapScript_ClearWeather
	end

OlivineCity_MapScript_ClearWeather::
	setweather WEATHER_NONE
	end

OlivineCity_OnFrame::
	map_script_2 VAR_SAFARI_ZONE_GATE_STATE, 1, OlivineCity_EventScript_BaobaCall
	map_script_2 VAR_TRIGGER_ELM_ROCKET_CALL, 1, Mahoganytown_EventScript_RocketTrigger
	.2byte 0

OlivineCity_EventScript_BaobaCall::
	lock
	setspeaker OlivineCity_Text_BaobaName
	pokenavcall OlivineCity_Text_Baoba
	waitmessage
	delay 30
	setvar VAR_SAFARI_ZONE_GATE_STATE, 2
	release
	end

OlivineCity_Text_BaobaName:
	.string "バオバ$"

OlivineCity_Text_Baoba:
	.string "{PLAYER}くん！\pえんちょうの　バオバだ\pまたせて　わるかったね\nついに　サファリゾーンが\lオープン　したんだ！\pばしょは　わかるかな？\pタンバシティの　どうくつの\nなかに　ゲートが　あるだろう？\pそこを　ぬけて　すこし　あるけば\nすぐに　サファリゾーンが\lみえて　くるはずだ！\pちょっと　とおいけど\nぜひ　あそびに　きてね！$"

@ 3ちほうばん（トライ）: ここで していた じゅんびは あたらしい ゲームの ときに する（new_game.inc から よぶ）。
@ トライでは ほかの みち（ほかの ちほうからの どうくつ など）から まちに はいれるので、ここを とおらないと
@ まちの はなしが すすまなかったり、あとで とおると すすみぐあいが もどったり していた
OlivineCity_EventScript_CityTrigger::
	end

OlivineCity_EventScript_CityTrigger_Setup:: @FLAGHEAP
	setflag FLAG_HIDE_OLIVINE_CITY_GYM_JASMINE
	setflag FLAG_HIDE_OLIVINE_SILVER
	clearflag FLAG_SAFARI_ZONE_WEST_EXPANSION
	clearflag FLAG_SAFARI_ZONE_EAST_EXPANSION
	clearflag FLAG_HIDE_BATTLEFRONTIER_ENGINEER
	clearflag FLAG_HIDE_LIGHTHOUSE_JASMINE
	clearflag FLAG_HIDE_WHIRL_ISLANDS_TENTACRUEL
	setvar VAR_GETFLY, 0
	
	setvar VAR_OLIVINE_CITY_STATE, 1

	@cianwood flags
	setvar VAR_SUICUNE_ENCOUNTERS, 1
	clearflag FLAG_HIDE_CIANWOOD_SUICUNE
	setflag FLAG_HIDE_CIANWOOD_EUSINE
	setvar VAR_CIANWOOD_CITY_STATE, 1
	return

OlivineCity_EventScript_SilverTrigger::
	lock
	clearflag FLAG_HIDE_OLIVINE_SILVER
	opendoor 11, 27
	addobject LOCALID_OLIVINE_SILVER
	playbgm MUS_HG_ENCOUNTER_RIVAL, FALSE
	delay 20 
	closedoor 11, 27
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call_if_eq VAR_TEMP_1, 28, OlivineCity_EventScript_SilverWalkToPlayer1
	call_if_eq VAR_TEMP_1, 29, OlivineCity_EventScript_SilverWalkToPlayer2
	call_if_eq VAR_TEMP_1, 30, OlivineCity_EventScript_SilverWalkToPlayer3
	msgbox OlivineCity_Text_SilverEncounter, MSGBOX_DEFAULT
	closemessage
	call_if_eq VAR_TEMP_1, 28, OlivineCity_EventScript_SilverLeaveAdjust1
	call_if_eq VAR_TEMP_1, 29, OlivineCity_EventScript_SilverLeaveAdjust2
	call_if_eq VAR_TEMP_1, 30, OlivineCity_EventScript_SilverLeaveAdjust2
	applymovement LOCALID_OLIVINE_SILVER, OlivineCity_Movement_SilverLeave
	waitmovement 0
	setvar VAR_OLIVINE_CITY_STATE, 2
	setflag FLAG_HIDE_OLIVINE_SILVER
	removeobject LOCALID_OLIVINE_SILVER
	fadedefaultbgm
	release
	end

OlivineCity_EventScript_SilverWalkToPlayer1::
	applymovement LOCALID_OLIVINE_SILVER OlivineCity_Movement_SilverWalkToPlayer1
	waitmovement 0
	return

OlivineCity_EventScript_SilverWalkToPlayer2::
	applymovement LOCALID_OLIVINE_SILVER OlivineCity_Movement_SilverWalkToPlayer2
	waitmovement 0
	return

OlivineCity_EventScript_SilverWalkToPlayer3::
	applymovement LOCALID_OLIVINE_SILVER OlivineCity_Movement_SilverWalkToPlayer3
	waitmovement 0
	return

OlivineCity_EventScript_SilverLeaveAdjust1::
	applymovement LOCALID_OLIVINE_SILVER Common_Movement_WalkDown1
	waitmovement 0
	return

OlivineCity_EventScript_SilverLeaveAdjust2::
	applymovement LOCALID_OLIVINE_SILVER Common_Movement_WalkUp1
	waitmovement 0
	return

OlivineCity_Movement_SilverWalkToPlayer1:
	walk_down
	walk_right
	walk_right
	walk_right
	step_end
OlivineCity_Movement_SilverWalkToPlayer2:
	walk_down
	walk_down
	walk_right
	walk_right
	walk_right
	step_end
OlivineCity_Movement_SilverWalkToPlayer3:
	walk_down
	walk_down
	walk_down
	walk_right
	walk_right
	walk_right
	step_end


OlivineCity_Movement_SilverLeave:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	walk_up
	step_end

OlivineCity_Text_SilverEncounter:
	.string "また　おまえか？\nそう　けいかい　するなよ\pおまえ　みたいな　よわい\nやつは　あいてに　しない\pよわいと　いえば　この　まちの\nジムリーダーは　いなくて\lとうだいで　びょうきの\lポケモンの　せわを　してるらしい\pふん！　くだらない！\nびょうきの　ポケモンなんか\lほうって　おけば　いい！\pたたかえない　ポケモンに\nかちなんか　ない！\pおまえも　とうだいで\nしゅぎょう　したら　どうだ？\pすこしは　ましな\nトレーナーに　なれるかもな！$"

OlivineCity_EventScript_Sailor1::
	lock
	faceplayer
	msgbox OlivineCity_Text_Sailor1, MSGBOX_DEFAULT
	closemessage
	release
	end

OlivineCity_EventScript_Sailor2::
	lock
	faceplayer
	msgbox OlivineCity_Text_Sailor2, MSGBOX_DEFAULT
	closemessage
	release
	end

OlivineCity_EventScript_Youngster::
	lock
	faceplayer
	msgbox OlivineCity_Text_YoungsterPokegear, MSGBOX_DEFAULT
	closemessage
	release
	end

OlivineCity_EventScript_Machoke::
	lock
	faceplayer
	waitse
	playmoncry SPECIES_MACHOKE, CRY_MODE_NORMAL
	msgbox OlivineCity_Text_Machoke, MSGBOX_DEFAULT
	waitmoncry
	release
	end

OlivineCity_EventScript_Sign::
	lock
	msgbox OlivineCity_Text_Sign, MSGBOX_SIGN
	end

OlivineCity_EventScript_PortSign::
	lock
	msgbox OlivineCity_Text_PortSign, MSGBOX_SIGN
	end

OlivineCity_EventScript_CafeSign::
	msgbox OlivineCity_Text_CafeSign, MSGBOX_SIGN
	end

OlivineCity_EventScript_GymSign::
	lock
	msgbox OlivineCity_Text_GymSign, MSGBOX_SIGN
	end

OlivineCity_EventScript_LighthouseSign::
	lock
	msgbox OlivineCity_Text_LighthouseSign, MSGBOX_SIGN
	end

OlivineCity_EventScript_Item_ChargeBeam::
	finditem ITEM_TM_CHARGE_BEAM
	end

OlivineCity_EventScript_EonTicketWoman::
	lock
	faceplayer
	checkitem ITEM_AURORA_TICKET
	goto_if_eq VAR_RESULT, TRUE, OlivineCity_EventScript_EonTicketWomanAfter
	goto_if_set FLAG_IS_KANTO_CHAMPION, OlivineCity_EventScript_EonTicketWomanChamp
	msgbox OlivineCity_Text_EonTicketWoman1, MSGBOX_DEFAULT
	closemessage
	release
	end

OlivineCity_EventScript_EonTicketWomanChamp::
	msgbox OlivineCity_Text_EonTicketWoman2, MSGBOX_DEFAULT
	giveitem ITEM_AURORA_TICKET
	call OlivineCity_EventScript_EonTicketWomanOldSeaMap
	closemessage
	release
	end

OlivineCity_EventScript_EonTicketWomanAfter::
	call OlivineCity_EventScript_EonTicketWomanOldSeaMap
	msgbox OlivineCity_Text_EonTicketWoman3, MSGBOX_DEFAULT
	closemessage
	release
	end

@ 3ちほうばん: ふしぎな おくりもの でしか もらえない こだいのかいずも ここで わたす
OlivineCity_EventScript_EonTicketWomanOldSeaMap::
	goto_if_set FLAG_RECEIVED_OLD_SEA_MAP, OlivineCity_EventScript_EonTicketWomanOldSeaMapEnd
	goto_if_set FLAG_CAUGHT_MEW, OlivineCity_EventScript_EonTicketWomanOldSeaMapEnd
	checkitem ITEM_OLD_SEA_MAP
	goto_if_eq VAR_RESULT, TRUE, OlivineCity_EventScript_EonTicketWomanOldSeaMapEnd
	msgbox OlivineCity_Text_EonTicketWomanOldSeaMap, MSGBOX_DEFAULT
	giveitem ITEM_OLD_SEA_MAP
	goto_if_eq VAR_RESULT, FALSE, OlivineCity_EventScript_EonTicketWomanOldSeaMapEnd
	setflag FLAG_ENABLE_SHIP_FARAWAY_ISLAND
	setflag FLAG_RECEIVED_OLD_SEA_MAP
	msgbox OlivineCity_Text_EonTicketWomanOldSeaMapPort, MSGBOX_DEFAULT
OlivineCity_EventScript_EonTicketWomanOldSeaMapEnd::
	return

OlivineCity_Text_CafeSign:
	.string "アサギ　しょくどう\nうみの　おとこが　ちからの　つく\lりょうりを　たべる　みせ$"

OlivineCity_Text_EonTicketWoman1:
	.string "わたしの　なまえは　クルミ！\pなんて　うそ！　でも　クルミちゃんの\nラジオばんぐみ　だいすきなの！$"

OlivineCity_Text_EonTicketWoman2:
	.string "あなた　{PLAYER}さん　でしょ！！！\pうそ！　チャンピオンだわ！\pクルミちゃんの　ラジオで\nあなたの　こと　きいたの！\pはい　これ　どうぞ！$"

OlivineCity_Text_EonTicketWomanOldSeaMap:
	.string "それと　これも　あげる！\nふるい　ちず　みたい　なんだけど\pクルミちゃんの　ラジオで\nさいはての　しまの　はなしを\lしてたの　おもいだしちゃった！$"

OlivineCity_Text_EonTicketWomanOldSeaMapPort:
	.string "その　ちずを　みなとの　ひとに\nみせたら　つれて　いって\lくれるかも　しれないわ！$"

OlivineCity_Text_EonTicketWoman3:
	.string "チャンピオンに　あえるなんて\nしんじられない！！！$"

OlivineCity_Text_Sailor1:
	.string "よるの　くらい　みちは\nあぶない\pだが　まっくらな　よるの\nうみは　もっと　きけんだ！\pとうだいの　あかりが　なければ\nふねは　だせないのさ$"

OlivineCity_Text_YoungsterPokegear:
	.string "きみが　もってる　それ\nポケギア　だよね？\lすごい　かっこいい$"

OlivineCity_Text_YoungsterPokedex:
	.string "わあ　ポケモンずかん\nもってるんだ！\pほんとに　すごいなあ$"

OlivineCity_Text_Sailor2:
	.string "リーグの　ひょうかでは　ミカンは\n6ばんめに　つよい\lジムリーダー　なんだと！\pはっ！　ばかばかしい\pヤナギさんじゃ　ミカンの\nはがねポケモンに　まったく\lかなわないって　いうのに！\pおやくしょ　しごとだよ\pミカンは　ほんとうに\nおそろしい　あいてだぜ！$"

OlivineCity_Text_Sign:
	.string "アサギシティ\pいこくに　いちばん\nちかい　みなと$"

OlivineCity_Text_PortSign:
	.string "アサギこう\nこうそくせん　のりば$"

OlivineCity_Text_GymSign:
	.string "アサギシティ　ポケモンジム\nジムリーダー　ミカン\pこうてつの　まもりの　おんなのこ$"

OlivineCity_Text_LighthouseSign:
	.string "アサギの　とうだい\nべつめい　かがやきの　とうだい$"

OlivineCity_Text_BattleTowerSign:
	.string "この　さき\nトレーナーヒルと　バトルテント\pただいま　オープン！$"

OlivineCity_Text_Machoke:
	.string "ゴーリキー『ゴーリッ！$"
