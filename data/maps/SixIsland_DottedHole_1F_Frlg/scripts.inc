SixIsland_DottedHole_1F_Frlg_MapScripts::
	map_script MAP_SCRIPT_ON_TRANSITION, SixIsland_DottedHole_1F_OnTransition
	.byte 0

SixIsland_DottedHole_1F_OnTransition::
	setworldmapflag FLAG_WORLD_MAP_SIX_ISLAND_DOTTED_HOLE_1F
	end

SixIsland_DottedHole_B1F_EventScript_BrailleUp::
	lockall
	braillemsgbox KJ_SixIsland_DottedHole_BrailleUp
	releaseall
	end

SixIsland_DottedHole_B4F_EventScript_BrailleDown::
	lockall
	braillemsgbox KJ_SixIsland_DottedHole_BrailleDown
	releaseall
	end

SixIsland_DottedHole_B3F_EventScript_BrailleRight::
	lockall
	braillemsgbox KJ_SixIsland_DottedHole_BrailleRight
	releaseall
	end

SixIsland_DottedHole_B2F_EventScript_BrailleLeft::
	lockall
	braillemsgbox KJ_SixIsland_DottedHole_BrailleLeft
	releaseall
	end

@ ソウルフレイム: てんじは　日本の　ファイアレッドと　おなじ（日本の　てんじ）
KJ_SixIsland_DottedHole_BrailleUp::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x03, 0x07, 0xFF

KJ_SixIsland_DottedHole_BrailleDown::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x2D, 0x19, 0xFF

KJ_SixIsland_DottedHole_BrailleRight::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x3D, 0x08, 0x25, 0xFF

KJ_SixIsland_DottedHole_BrailleLeft::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x35, 0x08, 0x19, 0x0D, 0xFF

