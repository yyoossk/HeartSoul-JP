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

Ferry_EventScript_Pallet::
	lock
	faceplayer
	setvar VAR_0x8008, 13
	goto Ferry_EventScript_Main

Ferry_EventScript_Littleroot::
	lock
	faceplayer
	setvar VAR_0x8008, 12
	goto Ferry_EventScript_Main

@ 3ちほうばん: いま いる みなとは えらべない。アサギは ふねの チケットを もらってから。カントーは はつでんしょが なおるまでは マサラ いき だけ、なおったら クチバも えらべる。
@ VAR_0x8008 = いまの みなと（0 ワカバ 1 アサギ 2 クチバ 3 カイナ 4 ミナモ 5〜11 1〜7のしま 12 ミシロ 13 マサラ）
Ferry_EventScript_Main::
	@ トライ: ウツギはかせの おつかいの あとの イベント（VAR_NEWBARKTOWN_LABSTATE 5）までは てんけんちゅうで のれない
	goto_if_lt VAR_NEWBARKTOWN_LABSTATE, 5, Ferry_EventScript_Inspection
	msgbox Ferry_Text_Welcome, MSGBOX_DEFAULT
	message Ferry_Text_WhichRegion
	waitmessage
	call Ferry_EventScript_PushJohto
	call Ferry_EventScript_PushKanto
	call Ferry_EventScript_PushHoenn
	dynmultipush gText_FerrySevii, 3
	dynmultipush gText_Exit, 127
	dynmultistack 20, 0, FALSE, 5, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	switch VAR_RESULT
	case 0, Ferry_EventScript_Johto
	case 1, Ferry_EventScript_Kanto
	case 2, Ferry_EventScript_Hoenn
	case 3, Ferry_EventScript_Sevii
	goto Ferry_EventScript_Cancel

@ ジョウト：ワカバに いて、ふねの チケットが まだなら いける みなとが ない
Ferry_EventScript_PushJohto::
	goto_if_ne VAR_0x8008, 0, Ferry_EventScript_PushJohto2
	checkitem ITEM_SS_TICKET
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_NopReturn
Ferry_EventScript_PushJohto2:
	dynmultipush gText_FerryJohto, 0
	return

@ カントー：マサラに いて、はつでんしょが まだなら いける みなとが ない
Ferry_EventScript_PushKanto::
	goto_if_ne VAR_0x8008, 13, Ferry_EventScript_PushKanto2
	goto_if_unset FLAG_RETURNED_MACHINE_PART, Common_EventScript_NopReturn
Ferry_EventScript_PushKanto2:
	dynmultipush gText_FerryKanto, 1
	return

@ ホウエン：ずかんを もらうまでは ミシロ いき だけ なので、ミシロに いる ときは だせない
Ferry_EventScript_PushHoenn::
	goto_if_ge VAR_BIRCH_LAB_STATE, 5, Ferry_EventScript_PushHoenn2
	goto_if_eq VAR_0x8008, 12, Common_EventScript_NopReturn
Ferry_EventScript_PushHoenn2:
	dynmultipush gText_FerryHoenn, 2
	return

Ferry_EventScript_Johto::
	call_if_ne VAR_0x8008, 0, Ferry_EventScript_Push0
	call_if_ne VAR_0x8008, 1, Ferry_EventScript_Push1
	goto Ferry_EventScript_PortMenu

Ferry_EventScript_Kanto::
	@ はつでんしょを なおすまでは マサラ いき だけ
	goto_if_unset FLAG_RETURNED_MACHINE_PART, Ferry_EventScript_KantoPalletOnly
	call_if_ne VAR_0x8008, 13, Ferry_EventScript_Push13
	call_if_ne VAR_0x8008, 2, Ferry_EventScript_Push2
	goto Ferry_EventScript_PortMenu

Ferry_EventScript_Hoenn::
	@ ミシロで ずかんを もらうまでは ミシロ いき だけ
	goto_if_lt VAR_BIRCH_LAB_STATE, 5, Ferry_EventScript_HoennLittlerootOnly
	call_if_ne VAR_0x8008, 12, Ferry_EventScript_Push12
	call_if_ne VAR_0x8008, 3, Ferry_EventScript_Push3
	call_if_ne VAR_0x8008, 4, Ferry_EventScript_Push4
	goto Ferry_EventScript_PortMenu

Ferry_EventScript_Sevii::
	call_if_ne VAR_0x8008, 5, Ferry_EventScript_Push5
	call_if_ne VAR_0x8008, 6, Ferry_EventScript_Push6
	call_if_ne VAR_0x8008, 7, Ferry_EventScript_Push7
	call_if_ne VAR_0x8008, 8, Ferry_EventScript_Push8
	call_if_ne VAR_0x8008, 9, Ferry_EventScript_Push9
	call_if_ne VAR_0x8008, 10, Ferry_EventScript_Push10
	call_if_ne VAR_0x8008, 11, Ferry_EventScript_Push11
	goto Ferry_EventScript_PortMenu

Ferry_EventScript_PortMenu::
	message Ferry_Text_WhichPort
	waitmessage
	dynmultipush gText_Exit, 127
	dynmultistack 21, 0, FALSE, 6, FALSE, 0, DYN_MULTICHOICE_CB_NONE
	goto_if_eq VAR_RESULT, 127, Ferry_EventScript_Cancel
	goto_if_eq VAR_RESULT, MULTI_B_PRESSED, Ferry_EventScript_Cancel
	copyvar VAR_0x8009, VAR_RESULT
	goto Ferry_EventScript_Go

Ferry_EventScript_Push0::
	dynmultipush gText_FerryWakaba, 0
	return
Ferry_EventScript_Push1::
	@ アサギへは ふねの チケットを もらってから
	checkitem ITEM_SS_TICKET
	goto_if_eq VAR_RESULT, FALSE, Common_EventScript_NopReturn
	dynmultipush gText_FerryOlivine, 1
	return
Ferry_EventScript_Push2::
	@ クチバへは はつでんしょが なおってから
	goto_if_unset FLAG_RETURNED_MACHINE_PART, Common_EventScript_NopReturn
	dynmultipush gText_Vermilion, 2
	return
Ferry_EventScript_Push3::
	dynmultipush gText_FerrySlateport, 3
	return
Ferry_EventScript_Push4::
	dynmultipush gText_FerryLilycove, 4
	return
Ferry_EventScript_Push5::
	dynmultipush gText_FerryIsland1, 5
	return
Ferry_EventScript_Push6::
	dynmultipush gText_FerryIsland2, 6
	return
Ferry_EventScript_Push7::
	dynmultipush gText_FerryIsland3, 7
	return
Ferry_EventScript_Push8::
	dynmultipush gText_FerryIsland4, 8
	return
Ferry_EventScript_Push9::
	dynmultipush gText_FerryIsland5, 9
	return
Ferry_EventScript_Push10::
	dynmultipush gText_FerryIsland6, 10
	return
Ferry_EventScript_Push11::
	dynmultipush gText_FerryIsland7, 11
	return
Ferry_EventScript_Push12::
	dynmultipush gText_FerryLittleroot, 12
	return
Ferry_EventScript_Push13::
	dynmultipush gText_FerryPallet, 13
	return

Ferry_EventScript_KantoPalletOnly::
	msgbox Ferry_Text_KantoPalletOnly, MSGBOX_DEFAULT
	setvar VAR_0x8009, 13
	goto Ferry_EventScript_Go

Ferry_EventScript_HoennLittlerootOnly::
	msgbox Ferry_Text_HoennLittlerootOnly, MSGBOX_DEFAULT
	goto Ferry_EventScript_To12

Ferry_EventScript_To12::
	setvar VAR_0x8009, 12
	goto Ferry_EventScript_Go

Ferry_EventScript_Go::
	call_if_eq VAR_0x8008, 13, Ferry_EventScript_PalletShipArrives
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
	case 13, Ferry_EventScript_Warp13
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

@ マサラには みなとが ないので、おきに れんらくせんが きて のる
Ferry_EventScript_PalletShipArrives::
	msgbox Ferry_Text_PalletShipArrives, MSGBOX_DEFAULT
	return

Ferry_EventScript_Warp13::
	warp MAP_PALLET_TOWN_HNS, 12, 18
	waitstate
	release
	end

Ferry_EventScript_Cancel::
	msgbox Ferry_Text_ComeAgain, MSGBOX_DEFAULT
	closemessage
	release
	end

Ferry_Text_KantoPalletOnly:
	.string "カントーへの　ふねは　はつでんしょが\nなおるまで　マサラ　いきだけ　です$"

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

Ferry_Text_PalletShipArrives:
	.string "おきに　れんらくせんが\nとうちゃく　しました！$"

Ferry_Text_ComeAgain:
	.string "また　どうぞ！$"

Ferry_EventScript_Warp12::
	warp MAP_LITTLEROOT_TOWN_PORT, 11, 5
	waitstate
	release
	end

Ferry_EventScript_Inspection::
	msgbox Ferry_Text_Inspection, MSGBOX_DEFAULT
	closemessage
	release
	end

Ferry_Text_Inspection:
	.string "もうしわけ　ございません\pただいま　れんらくせんは\nていきてんけんちゅう　です\pてんけんが　おわるまで\nしばらく　おまちください$"
