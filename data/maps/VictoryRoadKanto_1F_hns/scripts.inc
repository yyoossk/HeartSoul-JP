VictoryRoadKanto_1F_hns_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, VictoryRoadKanto_1F_OnTransition
	.byte 0

@ HnS JP: ライバルは トリガーで だす。のこって いても はなしかければ たたかえる
VictoryRoadKanto_1F_OnTransition:
	goto_if_eq VAR_ROUTE27_STATE, 2, VictoryRoadKanto_1F_OnTransition_End
	setflag FLAG_HIDE_VICTORY_ROAD_SILVER
VictoryRoadKanto_1F_OnTransition_End:
	end

VictoryRoadKanto_1F_EventScript_Silver::
	lock
	faceplayer
	goto_if_ne VAR_ROUTE27_STATE, 2, VictoryRoadKanto_1F_EventScript_SilverGone
	msgbox VictoryRoad_Text_RivalBefore, MSGBOX_DEFAULT
	goto VictoryRoadKanto_1F_EventScript_SilverBattle

VictoryRoadKanto_1F_EventScript_SilverGone::
	release
	end

VictoryRoadKanto_1F_EventScript_Item_RareCandy::
	finditem ITEM_RARE_CANDY
	end
VictoryRoadKanto_1F_EventScript_Item_MaxEther::
	finditem ITEM_MAX_ETHER
	end
VictoryRoadKanto_EventScript_Item_Dark_Pulse::
    finditem ITEM_TM_DARK_PULSE
    end

VictoryRoadKanto_1F_Trigger::
	lock
	playbgm MUS_HG_ENCOUNTER_RIVAL, FALSE
	delay 5
	playse SE_PIN
	applymovement2 OBJ_EVENT_ID_PLAYER, Common_Movement_ExclamationMark
	waitmovement OBJ_EVENT_ID_PLAYER
	addobject LOCALID_VICTORYROAD_SILVER
	getplayerxy VAR_TEMP_0, VAR_TEMP_1
	call_if_eq VAR_TEMP_0, 27, VictoryRoadKanto_1F_EventScript_SilverEnterLeft
	call_if_eq VAR_TEMP_0, 28, VictoryRoadKanto_1F_EventScript_SilverEnterMid
	call_if_eq VAR_TEMP_0, 29, VictoryRoadKanto_1F_EventScript_SilverEnterRight
	msgbox VictoryRoad_Text_RivalBefore, MSGBOX_DEFAULT
VictoryRoadKanto_1F_EventScript_SilverBattle::
	call_if_eq VAR_STARTER_MON, 0, VictoryRoadKanto_1F_Silver_Battle_Cyndaquil
	call_if_eq VAR_STARTER_MON, 1, VictoryRoadKanto_1F_Silver_Battle_Totodile
	call_if_eq VAR_STARTER_MON, 2, VictoryRoadKanto_1F_Silver_Battle_Chikorita
	playbgm MUS_HG_RIVAL_EXIT, FALSE
	msgbox VictoryRoad_Text_RivalAfter, MSGBOX_DEFAULT
	closemessage
	applymovement2 LOCALID_VICTORYROAD_SILVER, VictoryRoadKanto_1F_Movement_SilverLeave
	waitmovement 0
	removeobject LOCALID_VICTORYROAD_SILVER
	setflag FLAG_HIDE_VICTORY_ROAD_SILVER
	setvar VAR_ROUTE27_STATE, 3
	fadedefaultbgm
	release
	end

VictoryRoadKanto_1F_EventScript_SilverEnterLeft::
	applymovement2 LOCALID_VICTORYROAD_SILVER, VictoryRoadKanto_1F_Movement_SilverEnterLeft
	applymovement2 OBJ_EVENT_ID_PLAYER, Common_Movement_WalkDown1
	applymovement2 OBJ_EVENT_ID_FOLLOWER, Common_Movement_WalkUp1
	waitmovement LOCALID_VICTORYROAD_SILVER
	return

VictoryRoadKanto_1F_EventScript_SilverEnterMid::
	applymovement2 LOCALID_VICTORYROAD_SILVER, VictoryRoadKanto_1F_Movement_SilverEnterMid
	applymovement2 OBJ_EVENT_ID_PLAYER, Common_Movement_WalkDown1
	applymovement2 OBJ_EVENT_ID_FOLLOWER, Common_Movement_WalkUp1
	waitmovement LOCALID_VICTORYROAD_SILVER
	return

VictoryRoadKanto_1F_EventScript_SilverEnterRight::
	applymovement2 LOCALID_VICTORYROAD_SILVER, VictoryRoadKanto_1F_Movement_SilverEnterRight
	applymovement2 OBJ_EVENT_ID_PLAYER, Common_Movement_WalkDown1
	applymovement2 OBJ_EVENT_ID_FOLLOWER, Common_Movement_WalkUp1
	waitmovement LOCALID_VICTORYROAD_SILVER
	return


VictoryRoadKanto_1F_Silver_Battle_Cyndaquil::
	trainerbattle_no_intro TRAINER_RIVAL_CYNDAQUIL_5_HNS, VictoryRoad_Text_RivalDefeat
	return

VictoryRoadKanto_1F_Silver_Battle_Totodile::
	trainerbattle_no_intro TRAINER_RIVAL_TOTODILE_5_HNS, VictoryRoad_Text_RivalDefeat
	return

VictoryRoadKanto_1F_Silver_Battle_Chikorita::
	trainerbattle_no_intro TRAINER_RIVAL_CHIKORITA_5_HNS, VictoryRoad_Text_RivalDefeat
	return

VictoryRoadKanto_1F_Movement_SilverEnterLeft:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	step_end
VictoryRoadKanto_1F_Movement_SilverEnterMid:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	step_end
VictoryRoadKanto_1F_Movement_SilverEnterRight:
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_right
	walk_up
	walk_up
	step_end
VictoryRoadKanto_1F_Movement_SilverLeave:
	walk_down
	walk_down
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	walk_left
	step_end

VictoryRoad_Text_RivalBefore:
	.string "まて\p‥ポケモンリーグに\nちょうせん　するのか？\p‥わらわせるな\pおまえは　おれより\nずっと　よわい\pおれは　まえとは　ちがう\pさいこうで　さいきょうの\nポケモンが　いっしょだ\pおれは　むてきだ！\p{PLAYER}！\nしょうぶだ！$"

VictoryRoad_Text_RivalDefeat:
	.string "‥かてなかった‥\pもてる　ちからを\nぜんぶ　だしたのに‥\pおまえに　あって\nおれに　ない　もの‥\pあの　ドラゴンつかいの　いった\nことが　わかって　きた‥$"

VictoryRoad_Text_RivalAfter:
	.string "‥さいきょうの　トレーナーに\nなる　ことは　あきらめて\lいない‥\pなぜ　かてないのか\nみつけて　つよく　なる‥\pそしたら　おまえに\nちょうせん　する\pぜんりょくで　たたきのめして\nやる\p‥ふん！　それまで\nせいぜい　がんばるんだな$"
