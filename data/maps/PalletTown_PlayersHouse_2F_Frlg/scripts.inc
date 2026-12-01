PalletTown_PlayersHouse_2F_Frlg_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, PalletTown_PlayersHouse_2F_OnTransition
	map_script MAP_SCRIPT_ON_WARP_INTO_MAP_TABLE, PalletTown_PlayersHouse_2F_OnWarp
	.byte 0

PalletTown_PlayersHouse_2F_OnTransition::
	call_if_eq VAR_MAP_SCENE_PALLET_TOWN_PLAYERS_HOUSE_2F, 0, PalletTown_PlayersHouse_2F_EventScript_SetRespawn
	end

PalletTown_PlayersHouse_2F_EventScript_SetRespawn::
	setrespawn HEAL_LOCATION_PALLET_TOWN
	return

PalletTown_PlayersHouse_2F_OnWarp::
	map_script_2 VAR_MAP_SCENE_PALLET_TOWN_PLAYERS_HOUSE_2F, 0, PalletTown_PlayersHouse_2F_FirstWarpIn
	.2byte 0

PalletTown_PlayersHouse_2F_FirstWarpIn::
	turnobject LOCALID_PLAYER, DIR_NORTH
	setvar VAR_MAP_SCENE_PALLET_TOWN_PLAYERS_HOUSE_2F, 1
	end

PalletTown_PlayersHouse_2F_EventScript_NES::
	msgbox PalletTown_PlayersHouse_2F_Text_PlayedWithNES, MSGBOX_SIGN
	end

PalletTown_PlayersHouse_2F_EventScript_Sign::
	msgbox PalletTown_PlayersHouse_2F_Text_PressLRForHelp, MSGBOX_SIGN
	end

PalletTown_PlayersHouse_2F_Text_PlayedWithNES::
	.string "{PLAYER}は\n"
	.string "ファミコンを　してる！\l"
	.string "…　…　よし！\l"
	.string "そろそろ　でかけよう！$"

PalletTown_PlayersHouse_2F_Text_PressLRForHelp::
	.string "かみが　はってある……\p"
	.string "わからないことが　あったら　ヘルプ！\n"
	.string "Lボタンか　Rボタンで　みられます$"


@ カントー＆ジョウト: かべの　とけい（ハート＆ソウルと　おなじ　ながれで　さいしょに　じかんを　あわせる）
PalletTown_PlayersHouse_2F_EventScript_WallClockKj::
	lockall
	goto_if_unset FLAG_SET_WALL_CLOCK, PalletTown_PlayersHouse_2F_EventScript_SetClockKj
	msgbox PlayersHouse_2F_Text_ClockChange, MSGBOX_DEFAULT
	goto PlayersHouse_2F_EventScript_CheckWallClock
	end

PalletTown_PlayersHouse_2F_EventScript_SetClockKj::
	msgbox PlayersHouse_2F_Text_ClockIsStopped, MSGBOX_DEFAULT
	call PlayersHouse_2F_EventScript_SetWallClock
	delay 30
	setflag FLAG_SET_WALL_CLOCK
	setvar VAR_MAP_SCENE_PALLET_TOWN_PLAYERS_HOUSE_2F, 2
	releaseall
	end

PalletTown_PlayersHouse_2F_EventScript_ClockTriggerLeft::
	lockall
	goto_if_set FLAG_SET_WALL_CLOCK, PalletTown_PlayersHouse_2F_EventScript_ClockAlreadySet
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	delay 30
	applymovement LOCALID_PLAYER, PalletTown_PlayersHouse_2F_Movement_ToClockLeft
	waitmovement 0
	goto PalletTown_PlayersHouse_2F_EventScript_SetClockKj
	end

PalletTown_PlayersHouse_2F_EventScript_ClockTriggerRight::
	lockall
	goto_if_set FLAG_SET_WALL_CLOCK, PalletTown_PlayersHouse_2F_EventScript_ClockAlreadySet
	playse SE_PIN
	applymovement LOCALID_PLAYER, Common_Movement_ExclamationMark
	waitmovement 0
	delay 30
	applymovement LOCALID_PLAYER, PalletTown_PlayersHouse_2F_Movement_ToClockRight
	waitmovement 0
	goto PalletTown_PlayersHouse_2F_EventScript_SetClockKj
	end

PalletTown_PlayersHouse_2F_EventScript_ClockAlreadySet::
	setvar VAR_MAP_SCENE_PALLET_TOWN_PLAYERS_HOUSE_2F, 2
	releaseall
	end

PalletTown_PlayersHouse_2F_Movement_ToClockLeft:
	walk_right
	walk_up
	delay_8
	step_end

PalletTown_PlayersHouse_2F_Movement_ToClockRight:
	walk_up
	delay_8
	step_end
