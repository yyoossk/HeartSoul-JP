@ 3ちほうばん: れんらくせん（ジョウト・カントー・ホウエンの みなとを むすぶ）
@ VAR_0x8008 = いまの みなと, VAR_0x8009 = いきさき
@ 0=ワカバ 1=アサギ 2=クチバ 3=カイナ 4=ミナモ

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
	goto Ferry_EventScript_Main

Ferry_EventScript_Lilycove::
	lock
	faceplayer
	setvar VAR_0x8008, 4
	goto Ferry_EventScript_Main

Ferry_EventScript_Main::
	msgbox Ferry_Text_Welcome, MSGBOX_DEFAULT
	message Ferry_Text_WhichRegion
	waitmessage
	multichoice 21, 0, MULTI_FERRY_REGION, FALSE
	switch VAR_RESULT
	case 0, Ferry_EventScript_Johto
	case 1, Ferry_EventScript_Kanto
	case 2, Ferry_EventScript_Hoenn
	goto Ferry_EventScript_Cancel

Ferry_EventScript_Johto::
	message Ferry_Text_WhichPort
	waitmessage
	multichoice 21, 0, MULTI_FERRY_JOHTO, FALSE
	switch VAR_RESULT
	case 0, Ferry_EventScript_ToWakaba
	case 1, Ferry_EventScript_ToOlivine
	goto Ferry_EventScript_Cancel

Ferry_EventScript_Kanto::
	goto Ferry_EventScript_ToVermilion

Ferry_EventScript_Hoenn::
	message Ferry_Text_WhichPort
	waitmessage
	multichoice 21, 0, MULTI_FERRY_HOENN, FALSE
	switch VAR_RESULT
	case 0, Ferry_EventScript_ToSlateport
	case 1, Ferry_EventScript_ToLilycove
	goto Ferry_EventScript_Cancel

Ferry_EventScript_ToWakaba::
	setvar VAR_0x8009, 0
	goto Ferry_EventScript_Go

Ferry_EventScript_ToOlivine::
	setvar VAR_0x8009, 1
	goto Ferry_EventScript_Go

Ferry_EventScript_ToVermilion::
	setvar VAR_0x8009, 2
	goto Ferry_EventScript_Go

Ferry_EventScript_ToSlateport::
	setvar VAR_0x8009, 3
	goto Ferry_EventScript_Go

Ferry_EventScript_ToLilycove::
	setvar VAR_0x8009, 4
	goto Ferry_EventScript_Go

Ferry_EventScript_Go::
	goto_if_eq VAR_0x8009, VAR_0x8008, Ferry_EventScript_SamePort
	msgbox Ferry_Text_Depart, MSGBOX_DEFAULT
	closemessage
	playse SE_SHIP
	waitse
	switch VAR_0x8009
	case 0, Ferry_EventScript_WarpWakaba
	case 1, Ferry_EventScript_WarpOlivine
	case 2, Ferry_EventScript_WarpVermilion
	case 3, Ferry_EventScript_WarpSlateport
	case 4, Ferry_EventScript_WarpLilycove
	release
	end

Ferry_EventScript_WarpWakaba::
	warp MAP_NEW_BARK_TOWN_HNS, 10, 24
	waitstate
	release
	end

Ferry_EventScript_WarpOlivine::
	warp MAP_OLIVINE_CITY_PORT_INSIDE_HNS, 8, 13
	waitstate
	release
	end

Ferry_EventScript_WarpVermilion::
	warp MAP_VERMILION_CITY_PORT_INSIDE_HNS, 8, 7
	waitstate
	release
	end

Ferry_EventScript_WarpSlateport::
	warp MAP_SLATEPORT_CITY_HARBOR, 8, 11
	waitstate
	release
	end

Ferry_EventScript_WarpLilycove::
	warp MAP_LILYCOVE_CITY_HARBOR, 8, 11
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

Ferry_Text_Welcome:
	.string "れんらくせんの　うけつけです！\pジョウト　カントー　ホウエンの\nみなとへ　ふねを　だしています$"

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
