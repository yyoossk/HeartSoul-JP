@ 3ちほうばん: れんらくせん（ジョウト・カントー・ホウエン・ナナシマの みなとを むすぶ）
@ VAR_0x8008 = いまの みなと, VAR_0x8009 = いきさき
@ 12=Littleroot 0=Wakaba 1=Olivine 2=Vermilion 3=Slateport 4=Lilycove 5=OneIsland 6=TwoIsland 7=ThreeIsland 8=FourIsland 9=FiveIsland 10=SixIsland 11=SevenIsland

Ferry_EventScript_Wakaba::
	lock
	faceplayer
	setvar VAR_0x8008, 0
	goto Ferry_EventScript_Main

Ferry_EventScript_Olivine::
	lock
	faceplayer
	setvar VAR_0x8008, 1
	goto Ferry_EventScript_Main

Ferry_EventScript_Vermilion::
	lock
	faceplayer
	setvar VAR_0x8008, 2
	goto Ferry_EventScript_Main

Ferry_EventScript_Slateport::
	lock
	faceplayer
	setvar VAR_0x8008, 3
	@ ホウエンで でんどういり した あとは タイドリップごう（バトルフロンティアなど）にも のれる
	goto_if_unset FLAG_HOENN_GAME_CLEAR, Ferry_EventScript_Main
	msgbox Ferry_Text_WhichShip, MSGBOX_DEFAULT
	multichoice 17, 6, MULTI_FERRY_SHIP_HNS, FALSE
	goto_if_eq VAR_RESULT, 0, Ferry_EventScript_Main
	goto_if_ne VAR_RESULT, 1, Ferry_EventScript_Cancel
	release
	goto SlateportCity_Harbor_EventScript_FerryAttendant

Ferry_EventScript_Lilycove::
	lock
	faceplayer
	setvar VAR_0x8008, 4
	@ ホウエンで でんどういり した あとは タイドリップごう（バトルフロンティアなど）にも のれる
	goto_if_unset FLAG_HOENN_GAME_CLEAR, Ferry_EventScript_Main
	msgbox Ferry_Text_WhichShip, MSGBOX_DEFAULT
	multichoice 17, 6, MULTI_FERRY_SHIP_HNS, FALSE
	goto_if_eq VAR_RESULT, 0, Ferry_EventScript_Main
	goto_if_ne VAR_RESULT, 1, Ferry_EventScript_Cancel
	release
	goto LilycoveCity_Harbor_EventScript_FerryAttendant

Ferry_EventScript_OneIsland::
	lock
	faceplayer
	setvar VAR_0x8008, 5
	goto Ferry_EventScript_Main

Ferry_EventScript_TwoIsland::
	lock
	faceplayer
	setvar VAR_0x8008, 6
	goto Ferry_EventScript_Main

Ferry_EventScript_ThreeIsland::
	lock
	faceplayer
	setvar VAR_0x8008, 7
	goto Ferry_EventScript_Main

Ferry_EventScript_FourIsland::
	lock
	faceplayer
	setvar VAR_0x8008, 8
	goto Ferry_EventScript_Main

Ferry_EventScript_FiveIsland::
	lock
	faceplayer
	setvar VAR_0x8008, 9
	goto Ferry_EventScript_Main

Ferry_EventScript_SixIsland::
	lock
	faceplayer
	setvar VAR_0x8008, 10
	goto Ferry_EventScript_Main

Ferry_EventScript_SevenIsland::
	lock
	faceplayer
	setvar VAR_0x8008, 11
	goto Ferry_EventScript_Main

Ferry_EventScript_Littleroot::
	lock
	faceplayer
	setvar VAR_0x8008, 12
	goto Ferry_EventScript_Main

Ferry_EventScript_Main::
	msgbox Ferry_Text_Welcome, MSGBOX_DEFAULT
	message Ferry_Text_WhichRegion
	waitmessage
	multichoice 20, 0, MULTI_FERRY_REGION, FALSE
	switch VAR_RESULT
	case 0, Ferry_EventScript_Johto
	case 1, Ferry_EventScript_Kanto
	case 2, Ferry_EventScript_Hoenn
	case 3, Ferry_EventScript_Sevii
	goto Ferry_EventScript_Cancel

Ferry_EventScript_Johto::
	message Ferry_Text_WhichPort
	waitmessage
	multichoice 21, 0, MULTI_FERRY_JOHTO, FALSE
	switch VAR_RESULT
	case 0, Ferry_EventScript_To0
	case 1, Ferry_EventScript_To1
	goto Ferry_EventScript_Cancel

Ferry_EventScript_Kanto::
	goto Ferry_EventScript_To2

Ferry_EventScript_Hoenn::
	@ ミシロで ずかんを もらうまでは ミシロ いき だけ
	goto_if_lt VAR_BIRCH_LAB_STATE, 5, Ferry_EventScript_HoennLittlerootOnly
	message Ferry_Text_WhichPort
	waitmessage
	multichoice 21, 0, MULTI_FERRY_HOENN, FALSE
	switch VAR_RESULT
	case 0, Ferry_EventScript_To12
	case 1, Ferry_EventScript_To3
	case 2, Ferry_EventScript_To4
	goto Ferry_EventScript_Cancel

Ferry_EventScript_Sevii::
	message Ferry_Text_WhichPort
	waitmessage
	multichoice 21, 0, MULTI_FERRY_SEVII, FALSE
	switch VAR_RESULT
	case 0, Ferry_EventScript_To5
	case 1, Ferry_EventScript_To6
	case 2, Ferry_EventScript_To7
	case 3, Ferry_EventScript_To8
	case 4, Ferry_EventScript_To9
	case 5, Ferry_EventScript_To10
	case 6, Ferry_EventScript_To11
	goto Ferry_EventScript_Cancel

Ferry_EventScript_To0::
	setvar VAR_0x8009, 0
	goto Ferry_EventScript_Go

Ferry_EventScript_To1::
	setvar VAR_0x8009, 1
	goto Ferry_EventScript_Go

Ferry_EventScript_To2::
	setvar VAR_0x8009, 2
	goto Ferry_EventScript_Go

Ferry_EventScript_To3::
	setvar VAR_0x8009, 3
	goto Ferry_EventScript_Go

Ferry_EventScript_To4::
	setvar VAR_0x8009, 4
	goto Ferry_EventScript_Go

Ferry_EventScript_To5::
	setvar VAR_0x8009, 5
	goto Ferry_EventScript_Go

Ferry_EventScript_To6::
	setvar VAR_0x8009, 6
	goto Ferry_EventScript_Go

Ferry_EventScript_To7::
	setvar VAR_0x8009, 7
	goto Ferry_EventScript_Go

Ferry_EventScript_To8::
	setvar VAR_0x8009, 8
	goto Ferry_EventScript_Go

Ferry_EventScript_To9::
	setvar VAR_0x8009, 9
	goto Ferry_EventScript_Go

Ferry_EventScript_To10::
	setvar VAR_0x8009, 10
	goto Ferry_EventScript_Go

Ferry_EventScript_To11::
	setvar VAR_0x8009, 11
	goto Ferry_EventScript_Go

Ferry_EventScript_HoennLittlerootOnly::
	msgbox Ferry_Text_HoennLittlerootOnly, MSGBOX_DEFAULT
	goto Ferry_EventScript_To12

Ferry_EventScript_To12::
	setvar VAR_0x8009, 12
	goto Ferry_EventScript_Go

Ferry_EventScript_Go::
	goto_if_eq VAR_0x8009, VAR_0x8008, Ferry_EventScript_SamePort
	msgbox Ferry_Text_Depart, MSGBOX_DEFAULT
	closemessage
	playse SE_SHIP
	waitse
	switch VAR_0x8009
	case 0, Ferry_EventScript_Warp0
	case 1, Ferry_EventScript_Warp1
	case 2, Ferry_EventScript_Warp2
	case 3, Ferry_EventScript_Warp3
	case 4, Ferry_EventScript_Warp4
	case 5, Ferry_EventScript_Warp5
	case 6, Ferry_EventScript_Warp6
	case 7, Ferry_EventScript_Warp7
	case 8, Ferry_EventScript_Warp8
	case 9, Ferry_EventScript_Warp9
	case 10, Ferry_EventScript_Warp10
	case 11, Ferry_EventScript_Warp11
	case 12, Ferry_EventScript_Warp12
	release
	end

Ferry_EventScript_Warp0::
	warp MAP_NEW_BARK_TOWN_PORT_HNS, 14, 7
	waitstate
	release
	end

Ferry_EventScript_Warp1::
	warp MAP_OLIVINE_CITY_PORT_INSIDE_HNS, 8, 13
	waitstate
	release
	end

Ferry_EventScript_Warp2::
	warp MAP_VERMILION_CITY_PORT_INSIDE_HNS, 8, 7
	waitstate
	release
	end

Ferry_EventScript_Warp3::
	warp MAP_SLATEPORT_CITY_HARBOR, 8, 11
	waitstate
	release
	end

Ferry_EventScript_Warp4::
	warp MAP_LILYCOVE_CITY_HARBOR, 8, 11
	waitstate
	release
	end

Ferry_EventScript_Warp5::
	warp MAP_ONE_ISLAND_HARBOR, 8, 5
	waitstate
	release
	end

Ferry_EventScript_Warp6::
	warp MAP_TWO_ISLAND_HARBOR, 8, 5
	waitstate
	release
	end

Ferry_EventScript_Warp7::
	warp MAP_THREE_ISLAND_HARBOR, 8, 5
	waitstate
	release
	end

Ferry_EventScript_Warp8::
	warp MAP_FOUR_ISLAND_HARBOR, 8, 5
	waitstate
	release
	end

Ferry_EventScript_Warp9::
	warp MAP_FIVE_ISLAND_HARBOR, 8, 5
	waitstate
	release
	end

Ferry_EventScript_Warp10::
	warp MAP_SIX_ISLAND_HARBOR, 8, 5
	waitstate
	release
	end

Ferry_EventScript_Warp11::
	warp MAP_SEVEN_ISLAND_HARBOR, 8, 5
	waitstate
	release
	end

Ferry_EventScript_SamePort::
	msgbox Ferry_Text_SamePort, MSGBOX_DEFAULT
	closemessage
	release
	end

Ferry_EventScript_Cancel::
	msgbox Ferry_Text_ComeAgain, MSGBOX_DEFAULT
	closemessage
	release
	end

Ferry_Text_HoennLittlerootOnly:
	.string "ホウエンへの　ふねは　いまは\nミシロ　いきだけ　です$"

Ferry_Text_WhichShip:
	.string "れんらくせんの　うけつけです！\nどちらの　ふねに　のりますか？$"

Ferry_Text_Welcome:
	.string "れんらくせんの　うけつけです！\pジョウト　カントー　ホウエン　ナナシマの\nみなとへ　ふねを　だしています$"

Ferry_Text_WhichRegion:
	.string "どの　ちほうへ　いきますか？$"

Ferry_Text_WhichPort:
	.string "どの　みなとへ　いきますか？$"

Ferry_Text_Depart:
	.string "それでは　しゅっぱつ　します！$"

Ferry_Text_SamePort:
	.string "ここが　その　みなと　ですよ！$"

Ferry_Text_ComeAgain:
	.string "また　どうぞ！$"

Ferry_EventScript_Warp12::
	warp MAP_LITTLEROOT_TOWN_PORT, 11, 5
	waitstate
	release
	end
