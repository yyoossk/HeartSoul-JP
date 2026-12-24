CeruleanCity_Gym_hns_MapScripts::
	map_script MAP_SCRIPT_ON_FRAME_TABLE, CeruleanCity_Gym_OnFrame
	map_script MAP_SCRIPT_ON_TRANSITION, CeruleanCity_Gym_OnTransition
	.byte 0

@ ソウルフレイム: はつでんしょの　イベントの　じゅんばんが　くるっても　すすめるように、
@ ジムの　ロケットだんいんは　VAR_KANTO_ROCKET_STORY_STATE が　2の　とき、ぶひんは　5の　ときだけ　だす
CeruleanCity_Gym_OnTransition::
	setflag FLAG_HIDE_CERULEAN_GYM_ROCKET
	call_if_eq VAR_KANTO_ROCKET_STORY_STATE, 2, CeruleanCity_Gym_EventScript_ShowRocket
	setflag FLAG_HIDDEN_ITEM_MACHINE_PART
	call_if_eq VAR_KANTO_ROCKET_STORY_STATE, 5, CeruleanCity_Gym_EventScript_ShowMachinePart
	end

CeruleanCity_Gym_EventScript_ShowRocket::
	clearflag FLAG_HIDE_CERULEAN_GYM_ROCKET
	return

CeruleanCity_Gym_EventScript_ShowMachinePart::
	clearflag FLAG_HIDDEN_ITEM_MACHINE_PART
	return

CeruleanCity_Gym_OnFrame::
	map_script_2 VAR_KANTO_ROCKET_STORY_STATE, 2,  CeruleanCity_Gym_EventScript_RocketGrunt
	map_script_2 VAR_TEMP_0, 0,  CeruleanCity_Gym_EventScript_TryMachinePart
	.2byte 0

CeruleanCity_Gym_EventScript_RocketGrunt::
	lock
	applymovement LOCALID_CERULEAN_GYM_ROCKET, CeruleanCity_Gym_Movement_GruntBumpPlayer
	delay 20
	playse SE_BANG
	waitmovement 0
	
	msgbox CeruleanGym_Text_GruntIntro, MSGBOX_DEFAULT
	closemessage
	playse SE_PIN
	applymovement LOCALID_CERULEAN_GYM_ROCKET, Common_Movement_ExclamationMark
	delay 55
	waitmovement LOCALID_CERULEAN_GYM_ROCKET
	applymovement LOCALID_CERULEAN_GYM_ROCKET, CeruleanCity_Gym_Movement_GruntWalkBack
	waitmovement 0
	msgbox CeruleanGym_Text_GruntBigMistake, MSGBOX_DEFAULT
	applymovement LOCALID_CERULEAN_GYM_ROCKET, CeruleanCity_Gym_Movement_GruntWalkToPlayerAgain
	waitmovement 0
	msgbox CeruleanGym_Text_GruntBye, MSGBOX_DEFAULT
	closemessage
	applymovement OBJ_EVENT_ID_PLAYER, CeruleanCity_Gym_Movement_PlayerSlide
	delay 10
	applymovement LOCALID_CERULEAN_GYM_ROCKET, CeruleanCity_Gym_Movement_GruntLeave
	waitmovement 0
	fadescreenswapbuffers FADE_TO_BLACK
	playse SE_EXIT
	setflag FLAG_HIDE_CERULEAN_GYM_ROCKET
	removeobject LOCALID_CERULEAN_GYM_ROCKET
	fadescreenswapbuffers FADE_FROM_BLACK
	clearflag FLAG_HIDE_CERULEAN_CAPE_ROCKET
	setvar VAR_KANTO_ROCKET_STORY_STATE, 3
	release
	end

CeruleanCity_Gym_EventScript_TryMachinePart::
	goto_if_eq VAR_KANTO_ROCKET_STORY_STATE, 5, CeruleanCity_Gym_EventScript_MachinePart
	setvar VAR_TEMP_0, 1
	end

CeruleanCity_Gym_EventScript_MachinePart::
	special SpawnCameraObject
	applymovement OBJ_EVENT_ID_CAMERA, CeruleanCity_Movement_CameraPanUp
	waitmovement 0
	delay 30
	setvar VAR_0x8004, 5  @ x
	setvar VAR_0x8005, 13  @ y
	playse SE_PIN
	call Route110_TrickHouseEntrance_EventScript_DoHidingSpotSparkle
	delay 55
	applymovement OBJ_EVENT_ID_CAMERA, CeruleanCity_Movement_CameraPanDown
	waitmovement 0
	special RemoveCameraObject
	setvar VAR_TEMP_0, 1
	end

CeruleanCity_Gym_EventScript_MachinePartItem::
	goto_if_lt VAR_KANTO_ROCKET_STORY_STATE, 5, CeruleanCity_Gym_EventScript_DoNothing
	goto_if_ge VAR_KANTO_ROCKET_STORY_STATE, 6, CeruleanCity_Gym_EventScript_DoNothing
	finditem ITEM_MACHINE_PART
	setvar VAR_KANTO_ROCKET_STORY_STATE, 6
	setflag FLAG_HIDDEN_ITEM_MACHINE_PART
	end

CeruleanCity_Gym_EventScript_DoNothing::
	end

CeruleanCity_Movement_CameraPanUp:
	walk_up
	walk_up
	walk_up
	step_end

CeruleanCity_Movement_CameraPanDown:
	walk_down
	walk_down
	walk_down
	step_end

CeruleanCity_Gym_Movement_GruntBumpPlayer:
	walk_fast_down
	walk_fast_down
	walk_in_place_fast_down
	lock_facing_direction
	jump_up
	unlock_facing_direction
	delay_16
	walk_down
	step_end

CeruleanCity_Gym_Movement_GruntWalkBack:
	lock_facing_direction
	walk_slow_up
	walk_slow_up
	unlock_facing_direction
	step_end

CeruleanCity_Gym_Movement_GruntWalkToPlayerAgain:
	walk_down
	walk_down
	step_end

CeruleanCity_Gym_Movement_PlayerSlide:
	lock_facing_direction
	walk_fast_right
	unlock_facing_direction
	step_end

CeruleanCity_Gym_Movement_GruntLeave:
	walk_fast_down
	walk_in_place_fast_down
	step_end

CeruleanCity_Gym_EventScript_Statue::
	lockall
	goto_if_set FLAG_BADGE10_GET, CeruleanCity_Gym_EventScript_GymStatuePostVictory
	msgbox CeruleanCity_Gym_Text_GymStatue
	releaseall
	end

CeruleanCity_Gym_EventScript_StatueDuringRocket::
	msgbox CeruleanGym_Text_Note, MSGBOX_SIGN
	end 

CeruleanCity_Gym_EventScript_GymStatuePostVictory::
	msgbox CeruleanCity_Gym_Text_GymStatuePlayerWon
	releaseall
	end

CeruleanGym_EventScript_Diana::
	trainerbattle_single TRAINER_DIANA_HNS, CeruleanGym_Text_SwimmerfDianaSeen, CeruleanGym_Text_SwimmerfDianaBeaten
	msgbox CeruleanGym_Text_SwimmerfDianaAfter, MSGBOX_AUTOCLOSE
	end

CeruleanGym_EventScript_Briana::
	trainerbattle_single TRAINER_BRIANA_HNS, CeruleanGym_Text_SwimmerfBrianaSeen, CeruleanGym_Text_SwimmerfBrianaBeaten
	msgbox CeruleanGym_Text_SwimmerfBrianaAfter, MSGBOX_AUTOCLOSE
	end

CeruleanGym_EventScript_Parker::
	trainerbattle_single TRAINER_PARKER_HNS, CeruleanGym_Text_SwimmermParkerSeen, CeruleanGym_Text_SwimmermParkerBeaten
	msgbox CeruleanGym_Text_SwimmermParkerAfter, MSGBOX_AUTOCLOSE
	end

CeruleanCity_Gym_EventScript_GymGuy::
	goto_if_set FLAG_DEFEATED_CERULEAN_GYM, CeruleanCity_Gym_EventScript_GymGuyAfter
	msgbox CeruleanGym_Text_GuideIntro, MSGBOX_NPC
	end

CeruleanCity_Gym_EventScript_GymGuyAfter::
	msgbox CeruleanGym_Text_GuideWin, MSGBOX_NPC
	end

CeruleanCity_Gym_Text_GymStatue::
	.string "ハナダ　ポケモンジム\nリーダー　カスミ\pかった　トレーナー\n{KANTO_RIVAL}　{PLAYER}$"

CeruleanCity_Gym_Text_GymStatuePlayerWon::
	.string "ハナダ　ポケモンジム\nリーダー　カスミ\pかった　トレーナー\n{KANTO_RIVAL}　{PLAYER}$"

CeruleanGym_Text_Note:
	.string "しばらく　るすに　します\nジムリーダー　カスミ\pカスミさんが　いないので\nわたしたちも　でかけます\lジムトレーナー$"


CeruleanCity_Gym_EventScript_Misty::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_CERULEAN_GYM, CeruleanCity_Gym_EventScript_Misty_Defeated
	msgbox CeruleanGym_Text_MistyIntro, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_MISTY_HNS, CeruleanGym_Text_MistyWinLoss
	message CeruleanGym_Text_ReceivedBadge
	waitmessage
	call Common_EventScript_PlayGymBadgeFanfare
	setflag FLAG_BADGE10_GET
	setflag FLAG_DEFEATED_CERULEAN_GYM
	addvar VAR_NUM_BADGES, 1
	setvar VAR_0x8008, 10
	call Common_EventScript_SetGymTrainers_hns
	msgbox CeruleanGym_Text_Misty_GiveTM, MSGBOX_DEFAULT
	giveitem ITEM_TM_WATER_PULSE
	msgbox CeruleanGym_Text_Misty_ExplainTM, MSGBOX_DEFAULT
	clearflag FLAG_HIDE_CAPE_MISTY
	call_if_eq VAR_SUICUNE_ENCOUNTERS, 5, CeruleanCity_Gym_SetSuicuneScene
	closemessage
	release
	end

CeruleanCity_Gym_SetSuicuneScene::
	setvar VAR_SUICUNE_ENCOUNTERS, 6
	clearflag FLAG_HIDE_ROUTE25_SUICUNE
	return

CeruleanCity_Gym_EventScript_Misty_Defeated::
	msgbox CeruleanGym_Text_MistyFightDone, MSGBOX_DEFAULT
	closemessage
	release
	end

CeruleanGym_Text_GruntIntro:
	.string "おっと！　ごめんよ！\nけが　ない　だろ？\pおれ　いそがしい\nはなしてる　ひま　ない\lだれかに　みられると\lまずい$"

CeruleanGym_Text_GruntBigMistake:
	.string "しまった！　もう　みられた！\nおれ　おおしっぱい！$"

CeruleanGym_Text_GruntBye:
	.string "おい　おまえ！　おれを\nみたこと　わすれろ\lいいな？\pなにも　みてない　きいてない\nしらない\pいいな？　じゃあな！\nなにもなし！\pバイバイ！$"

CeruleanGym_Text_Note1:
	.string "しばらく　るすに　します\nジムリーダー　カスミ\pカスミさんが　いないので\nわたしたちも　でかけます\lジムトレーナー$"

CeruleanGym_Text_MistyIntro:
	.string "カスミ『あら　{PLAYER}じゃない！\nまってたわよ！\p"
	.string "ジョウトの　バッジも\nたくさん　もってる　みたいね\p"
	.string "でも　3ねんまえと　おなじだと\nおもったら　おおまちがいよ！\p"
	.string "わたしの　みずポケモンは\nつよく　なったんだから！$"

CeruleanGym_Text_MistyWinLoss:
	.string "カスミ『ほんとうに\nつよいのね‥\pみとめて　あげるわ‥\pはい　ブルーバッジよ$"

CeruleanGym_Text_ReceivedBadge:
	.string "{PLAYER}は\nブルーバッジを　もらった$"

CeruleanGym_Text_MistyFightDone:
	.string "カスミ『ジョウトには　つよい\nトレーナーが　たくさん\lいるの？　あなた　みたいな\pわたしも　いつか　たびに　でて\nつよい　トレーナーと\lたたかう　つもりよ$"

CeruleanGym_Text_MistyRematch:
	.string "カスミ『さすが　カントーの\nチャンピオンね！\p"
	.string "ジョウトでも　チャンピオンに\nなるなんて　たいした\lものだわ　{PLAYER}\p"
	.string "でも　ひかないわよ\p"
	.string "もう　いちど\nしょうぶ　する？$"

CeruleanGym_Text_MistyRematchDefeat:
	.string "カスミ『ほんとうに\nつよいのね‥$"

CeruleanGym_Text_SwimmerfDianaSeen:
	.string "るすに　してて　ごめんね\p"
	.string "チャンピオンが　くるなんて\nきいて　ないわよ！\p"
	.string "さあ　はじめましょう！$"

CeruleanGym_Text_SwimmerfDianaBeaten:
	.string "まいった！\nあなたの　かちよ！$"

CeruleanGym_Text_SwimmerfDianaAfter:
	.string "しずかに　およいで\nいるわね$"

CeruleanGym_Text_SwimmerfBrianaSeen:
	.string "あなたが　うわさの\nチャンピオンね\p"
	.string "わたしの　ゆうがな　およぎに\nみとれないでね$"

CeruleanGym_Text_SwimmerfBrianaBeaten:
	.string "あら　あっさり\nかたづけられちゃった‥$"

CeruleanGym_Text_SwimmerfBrianaAfter:
	.string "わたしに　かったからって\nいい　きに　ならないで\pゆだん　したら　カスミさんに\nやられちゃうわよ$"

CeruleanGym_Text_SwimmermParkerSeen:
	.string "ぶくぶく‥\p"
	.string "チャンピオン！　おれが\nさいしょの　あいてだ！\lかかって　こい！$"

CeruleanGym_Text_SwimmermParkerBeaten:
	.string "そんな‥$"

CeruleanGym_Text_SwimmermParkerAfter:
	.string "カスミさんは　ここ　なんねんかで\nずっと　つよく　なった\pゆだん　すると\nやられるぞ！$"

CeruleanGym_Text_GuideIntro:
	.string "よう！　チャンピオン！\p"
	.string "カスミが　いないから　おれも\nあそびに　いってたんだ\pへへへ$"

CeruleanGym_Text_GuideWin:
	.string "ほう　つよさを\nみせつけたな\pあいかわらず　すごい\nしょうぶ　だったぜ！$"

CeruleanGym_Text_Misty_GiveTM:
	.string "はい　これも\nあげるわ$"

CeruleanGym_Text_Misty_ExplainTM:
	.string "みずのはどうの\nわざマシンよ\pダメージを　あたえて\nこんらん　させる　ことも\lあるのよ！$"
