SixIsland_DottedHole_SapphireRoom_Frlg_MapScripts::
	.byte 0

SixIsland_DottedHole_SapphireRoom_EventScript_Sapphire::
	lock
	faceplayer
	textcolor NPC_TEXT_COLOR_NEUTRAL
	playfanfare MUS_RG_OBTAIN_KEY_ITEM
	message SixIsland_DottedHole_SapphireRoom_Text_FoundSapphire
	waitmessage
	waitfanfare
	closemessage
	setobjectxyperm LOCALID_DOTTED_HOLE_THIEF, 5, 0
	addobject LOCALID_DOTTED_HOLE_THIEF
	playse SE_FALL
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefFallIn
	waitmovement 0
	playse SE_M_STRENGTH
	call_if_eq VAR_FACING, DIR_NORTH, SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefLeft
	call_if_eq VAR_FACING, DIR_SOUTH, SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefLeft
	call_if_eq VAR_FACING, DIR_EAST, SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefDown
	call_if_eq VAR_FACING, DIR_WEST, SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefDown
	setvar VAR_0x8004, 3
	setvar VAR_0x8005, 0
	setvar VAR_0x8006, 12
	setvar VAR_0x8007, 3
	special ShakeScreen
	delay 60
	call_if_eq VAR_FACING, DIR_NORTH, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefLookAtSapphireNorth
	call_if_eq VAR_FACING, DIR_SOUTH, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefLookAtSapphireSouth
	call_if_eq VAR_FACING, DIR_EAST, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefLookAtSapphireEast
	call_if_eq VAR_FACING, DIR_WEST, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefLookAtSapphireWest
	textcolor NPC_TEXT_COLOR_MALE
	msgbox SixIsland_DottedHole_SapphireRoom_Text_IWasRightInTailingYou
	closemessage
	call_if_eq VAR_FACING, DIR_NORTH, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefGetSapphireNorth
	call_if_eq VAR_FACING, DIR_SOUTH, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefGetSapphireSouth
	call_if_eq VAR_FACING, DIR_EAST, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefGetSapphireEast
	call_if_eq VAR_FACING, DIR_WEST, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefGetSapphireWest
	removeobject LOCALID_SAPPHIRE
	call_if_eq VAR_FACING, DIR_NORTH, SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefLeft2
	call_if_eq VAR_FACING, DIR_SOUTH, SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefLeft2
	call_if_eq VAR_FACING, DIR_EAST, SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefDown2
	call_if_eq VAR_FACING, DIR_WEST, SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefDown2
	msgbox SixIsland_DottedHole_SapphireRoom_Text_SellToTeamRocketTellPassword
	closemessage
	call_if_eq VAR_FACING, DIR_NORTH, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefExitNorth
	call_if_eq VAR_FACING, DIR_SOUTH, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefExitSouth
	call_if_eq VAR_FACING, DIR_EAST, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefExitEast
	call_if_eq VAR_FACING, DIR_WEST, SixIsland_DottedHole_SapphireRoom_EventScript_ThiefExitWest
	playse SE_EXIT
	delay 35
	removeobject LOCALID_DOTTED_HOLE_THIEF
	setflag FLAG_KJ_LEARNED_YES_NAH_CHANSEY
	release
	end

@ Lots of redundant scripts below
SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefLeft2::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefDown2::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefLeft::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_PlayerFaceThiefDown::
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefLookAtSapphireNorth::
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefLookAtSapphireFromLeft
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefLookAtSapphireSouth::
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefLookAtSapphireFromLeft
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefLookAtSapphireEast::
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefLookAtSapphireFromBelow
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefLookAtSapphireWest::
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefLookAtSapphireFromBelow
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefGetSapphireNorth::
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefGetSapphireFromLeft
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterUp
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefGetSapphireSouth::
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefGetSapphireFromLeft
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefGetSapphireEast::
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefGetSapphireFromBelow
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterRight
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefGetSapphireWest::
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefGetSapphireFromBelow
	waitmovement 0
	applymovement LOCALID_PLAYER, Common_Movement_WalkInPlaceFasterLeft
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefExitNorth::
	applymovement LOCALID_PLAYER, SixIsland_DottedHole_SapphireRoom_Movement_PlayerWatchThiefExit
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefExitNorth
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefExitSouth::
	applymovement LOCALID_PLAYER, SixIsland_DottedHole_SapphireRoom_Movement_PlayerWatchThiefExit
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefExitSouth
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefExitEast::
	applymovement LOCALID_PLAYER, SixIsland_DottedHole_SapphireRoom_Movement_PlayerWatchThiefExit
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefExitEastWest
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_EventScript_ThiefExitWest::
	applymovement LOCALID_PLAYER, SixIsland_DottedHole_SapphireRoom_Movement_PlayerWatchThiefExit
	applymovement LOCALID_DOTTED_HOLE_THIEF, SixIsland_DottedHole_SapphireRoom_Movement_ThiefExitEastWest
	waitmovement 0
	return

SixIsland_DottedHole_SapphireRoom_Movement_ThiefLookAtSapphireFromLeft::
	walk_up
	walk_up
	walk_in_place_faster_right
	step_end

SixIsland_DottedHole_SapphireRoom_Movement_ThiefLookAtSapphireFromBelow::
	walk_right
	walk_right
	walk_in_place_faster_up
	step_end

SixIsland_DottedHole_SapphireRoom_Movement_ThiefGetSapphireFromLeft::
	walk_right
	step_end

SixIsland_DottedHole_SapphireRoom_Movement_ThiefGetSapphireFromBelow::
	walk_up
	step_end

SixIsland_DottedHole_SapphireRoom_Movement_ThiefExitNorth::
	walk_fast_up
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_down
	walk_fast_right
	walk_fast_right
	step_end

SixIsland_DottedHole_SapphireRoom_Movement_ThiefExitSouth::
	walk_fast_down
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	walk_fast_right
	walk_fast_right
	step_end

SixIsland_DottedHole_SapphireRoom_Movement_ThiefExitEastWest::
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_right
	walk_fast_up
	step_end

SixIsland_DottedHole_SapphireRoom_Movement_ThiefFallIn::
	face_down
	disable_anim
	slide_down
	slide_down
	slide_down
	slide_down
	slide_down
	slide_down
	slide_down
	slide_down
	slide_down
	restore_anim
	step_end

SixIsland_DottedHole_SapphireRoom_Movement_PlayerWatchThiefExit::
	delay_16
	walk_in_place_faster_right
	step_end

SixIsland_DottedHole_SapphireRoom_EventScript_BrailleMessage::
	lockall
	setvar VAR_0x8005, 130
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille1
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille2
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille3
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille4
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille5
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille6
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille7
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille8
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille9
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille10
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille11
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille12
	braillemessage_wait KJ_SixIsland_DottedHole_SapphireRoom_Braille13
	braillemsgbox KJ_SixIsland_DottedHole_SapphireRoom_Braille14
	releaseall
	end

SixIsland_DottedHole_SapphireRoom_Text_FoundSapphire::
	.string "{PLAYER}は\n"
	.string "サファイアを　みつけた！$"

SixIsland_DottedHole_SapphireRoom_Text_IWasRightInTailingYou::
	.string "ふふ　ふふふふ\n"
	.string "ぼくの　おもった　とおり…\l"
	.string "おまえの　あとを　つけてきて\l"
	.string "せいかい　だった！$"

SixIsland_DottedHole_SapphireRoom_Text_SellToTeamRocketTellPassword::
	.string "サファイアが　あるのを\n"
	.string "しってた　のは　ぼくだから\l"
	.string "これは　ぼくのだ！\p"
	.string "ロケットだんに　たかく\n"
	.string "うりつけて　やるぜ\p"
	.string "……そ　そんなに　にらむなよ！\n"
	.string "とりかえし　たかったら\l"
	.string "ぼくが　うりつけた　あと\l"
	.string "じぶんで　とりかえせば　いーだろ\p"
	.string "ひとつだけ　なら\n"
	.string "ロケットだんの　そうこの\l"
	.string "パスワードを　おしえて　やるからさ\p"
	.string "とびらの　パスワードは\n"
	.string "“カブトは　とぶか”だ\p"
	.string "じゃ…　わるく　おもうなよ！$"

@ ソウルフレイム: てんじは　日本の　ファイアレッドと　おなじ（日本の　てんじ）
KJ_SixIsland_DottedHole_SapphireRoom_Braille1::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x35, 0x21, 0x0D, 0x00, 0x21, 0x08, 0x21, 0x12, 0x23, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille2::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x33, 0x19, 0x1B, 0x16, 0x00, 0x05, 0x2D, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille3::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x35, 0x1E, 0x1B, 0x10, 0x00, 0x01, 0x21, 0x23, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille4::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x35, 0x1E, 0x1B, 0x10, 0x00, 0x01, 0x06, 0x23, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille5::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x33, 0x19, 0x1B, 0x16, 0x00, 0x1D, 0x21, 0x09, 0x08, 0x1F, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille6::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x21, 0x26, 0x08, 0x21, 0x00, 0x1B, 0x11, 0x08, 0x21, 0x0D, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille7::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x33, 0x19, 0x0D, 0x16, 0x00, 0x1D, 0x21, 0x09, 0x08, 0x1F, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille8::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x35, 0x21, 0x0D, 0x00, 0x21, 0x08, 0x21, 0x12, 0x23, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille9::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x2E, 0x2D, 0x1F, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille10::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x01, 0x19, 0x09, 0x2D, 0x05, 0x00, 0x2F, 0x21, 0x05, 0x08, 0x21, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille11::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x3D, 0x07, 0x1F, 0x00, 0x23, 0x0B, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille12::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x1B, 0x08, 0x25, 0x16, 0x00, 0x2F, 0x21, 0x05, 0x18, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille13::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x1B, 0x23, 0x0B, 0x16, 0x10, 0x00, 0x01, 0x11, 0x19, 0x08, 0x19, 0xFF

KJ_SixIsland_DottedHole_SapphireRoom_Braille14::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x3E, 0x0C, 0x00, 0x31, 0x08, 0x2D, 0x39, 0x04, 0x1F, 0x00, 0x05, 0x0B, 0xFF

