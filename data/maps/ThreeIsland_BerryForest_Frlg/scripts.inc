ThreeIsland_BerryForest_Frlg_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, ThreeIsland_BerryForest_OnTransition
	.byte 0

ThreeIsland_BerryForest_OnTransition::
	setworldmapflag FLAG_WORLD_MAP_THREE_ISLAND_BERRY_FOREST
	setescapewarp MAP_THREE_ISLAND_BOND_BRIDGE, 12, 6
	end

ThreeIsland_BerryForest_EventScript_Lostelle::
	lock
	faceplayer
	msgbox ThreeIsland_BerryForest_Text_HelpScaryPokemon
	playse SE_PIN
	applymovement LOCALID_BERRY_FOREST_LOSTELLE, Common_Movement_ExclamationMark
	waitmovement 0
	applymovement LOCALID_BERRY_FOREST_LOSTELLE, ThreeIsland_BerryForest_Movement_LostelleLookAround
	waitmovement 0
	msgbox ThreeIsland_BerryForest_Text_HereItComesAgain
	waitse
	playmoncry SPECIES_HYPNO, CRY_MODE_ENCOUNTER
	waitmoncry
	setwildbattle SPECIES_HYPNO, 30
	dowildbattle
	applymovement LOCALID_BERRY_FOREST_LOSTELLE, Common_Movement_FacePlayer
	waitmovement 0
	msgbox ThreeIsland_BerryForest_Text_ThankYouHaveThis
	giveitem ITEM_IAPAPA_BERRY
	call_if_eq VAR_RESULT, FALSE, ThreeIsland_BerryForest_EventScript_NoRoomForBerry
	special GetPlayerBigGuyGirlString
	msgbox ThreeIsland_BerryForest_Text_LetsGoHome
	closemessage
	setflag FLAG_KJ_RESCUED_LOSTELLE
	setflag FLAG_KJ_HIDE_LOSTELLE_IN_BERRY_FOREST
	setvar VAR_MAP_SCENE_TWO_ISLAND_JOYFUL_GAME_CORNER, 2
	clearflag FLAG_KJ_HIDE_TWO_ISLAND_GAME_CORNER_LOSTELLE
	warp MAP_TWO_ISLAND_JOYFUL_GAME_CORNER, 6, 6
	waitstate
	release
	end

ThreeIsland_BerryForest_EventScript_NoRoomForBerry::
	msgbox ThreeIsland_BerryForest_Text_BerryPouchIsFull
	return

ThreeIsland_BerryForest_Movement_LostelleLookAround::
	walk_in_place_faster_left
	delay_16
	walk_in_place_faster_right
	delay_8
	walk_in_place_faster_left
	step_end

ThreeIsland_BerryForest_EventScript_WelcomeSign::
	msgbox ThreeIsland_BerryForest_Text_WelcomeToBerryForest, MSGBOX_SIGN
	end

ThreeIsland_BerryForest_EventScript_BewareSign::
	msgbox ThreeIsland_BerryForest_Text_BewareWildBerryLovingMons, MSGBOX_SIGN
	end

ThreeIsland_BerryForest_Text_HelpScaryPokemon::
	.string "マヨ“ぐすん…　ぐすん…\n"
	.string "あっ！　たすけて！\p"
	.string "さっき　そこに\n"
	.string "こわい　ポケモンが　でたの\p"
	.string "ずっと　おどかして　くるの\n"
	.string "マヨ　こわかったの\p"
	.string "こわくて　うごけないの！\n"
	.string "でも　おうちに　かえりたい…$"

ThreeIsland_BerryForest_Text_HereItComesAgain::
	.string "あっ！　また　きた！\n"
	.string "いや！　あっち　いって！\l"
	.string "こわいよ！\p"
	.string "うわーーん！\n"
	.string "とうちゃーん！$"

ThreeIsland_BerryForest_Text_ThankYouHaveThis::
	.string "ああ…　こわかった！\n"
	.string "ありがとう！\p"
	.string "マヨ　きのみを\n"
	.string "とりに　きたの\p"
	.string "これ　あげる！$"

ThreeIsland_BerryForest_Text_LetsGoHome::
	.string "おなまえ　なんて　いうの？\p"
	.string "マヨ　こわいから\n"
	.string "とうちゃんの　おうちまで\l"
	.string "いっしょに　いって　いい？\p"
	.string "やったあ！\n"
	.string "おうちに　かえろう！$"

ThreeIsland_BerryForest_Text_BerryPouchIsFull::
	.string "きのみぶくろが　いっぱいだね\n"
	.string "これ　いらないのかな$"

ThreeIsland_BerryForest_Text_WelcomeToBerryForest::
	.string "ここは　きのみのもり\p"
	.string "きのみは　ひとと　ポケモンで\n"
	.string "なかよく　わけよう！$"

ThreeIsland_BerryForest_Text_BewareWildBerryLovingMons::
	.string "きのみが　だいすきな\n"
	.string "やせい　ポケモンに　ちゅうい！$"

