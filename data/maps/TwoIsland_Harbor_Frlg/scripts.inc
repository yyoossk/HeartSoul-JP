TwoIsland_Harbor_Frlg_MapScripts::
	.byte 0

TwoIsland_Harbor_EventScript_Sailor::
	lock
	faceplayer
	message Text_WhereDoYouWantToSail
	waitmessage
	setvar VAR_0x8004, SEAGALLOP_TWO_ISLAND
	goto EventScript_ChooseDestFromTwoIsland
	end

@ 3ちほうばん: 2のしまの おきに とまっている サントアンヌごうへ
TwoIsland_Harbor_EventScript_SSAnneSailor::
	lock
	faceplayer
	msgbox TwoIsland_Harbor_Text_SSAnneIsAnchored, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, TwoIsland_Harbor_EventScript_SSAnneSailorNo
	msgbox TwoIsland_Harbor_Text_SSAnneAllAboard
	closemessage
	playse SE_EXIT
	warp MAP_SSANNE_EXTERIOR, 0
	waitstate
	release
	end

TwoIsland_Harbor_EventScript_SSAnneSailorNo::
	msgbox TwoIsland_Harbor_Text_SSAnneComeAgain
	release
	end

TwoIsland_Harbor_Text_SSAnneIsAnchored:
	.string "２のしまの　ひがしの　おきに\nごうか　きゃくせん　サントアンヌごうが\lとまって　いるんだ\pこぶねで　おくって　あげようか？$"

TwoIsland_Harbor_Text_SSAnneAllAboard:
	.string "よし！　しゅっぱつ　だ！$"

TwoIsland_Harbor_Text_SSAnneComeAgain:
	.string "いつでも　こえを　かけてくれよ！$"
