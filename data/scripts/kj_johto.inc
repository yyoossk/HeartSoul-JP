@ カントー＆ジョウト: カントーの殿堂入りのあと → オーキドから チケット → クチバの港 → 3年後 ワカバタウン

KJ_EventScript_OakJohtoTicket::
	goto_if_set FLAG_KJ_GOT_JOHTO_TICKET, KJ_EventScript_OakGoToVermilion
	msgbox KJ_Text_OakChampion
	giveitem ITEM_SS_TICKET
	setflag FLAG_KJ_GOT_JOHTO_TICKET
	msgbox KJ_Text_OakExplainTicket
	goto PalletTown_ProfessorOaksLab_EventScript_ProfOakAfterTicket
	end

KJ_EventScript_OakGoToVermilion::
	msgbox KJ_Text_OakExplainTicket
	goto PalletTown_ProfessorOaksLab_EventScript_ProfOakAfterTicket
	end

KJ_EventScript_ShipToJohtoTrigger::
	goto_if_unset FLAG_KJ_GOT_JOHTO_TICKET, KJ_EventScript_NoJohtoTicketTrigger
	call KJ_EventScript_AskBoard
	goto_if_eq VAR_RESULT, NO, KJ_EventScript_NotBoardingTrigger
	goto KJ_EventScript_SailToJohto
	end

KJ_EventScript_NoJohtoTicketTrigger::
	msgbox VermilionCity_Text_TheShipSetSail
	closemessage
	goto VermilionCity_EventScript_WalkUpPier
	end

KJ_EventScript_NotBoardingTrigger::
	closemessage
	goto VermilionCity_EventScript_WalkUpPier
	end

KJ_EventScript_ShipToJohto::
	goto_if_unset FLAG_KJ_GOT_JOHTO_TICKET, KJ_EventScript_NoJohtoTicket
	call KJ_EventScript_AskBoard
	goto_if_eq VAR_RESULT, NO, KJ_EventScript_NotBoarding
	goto KJ_EventScript_SailToJohto
	end

KJ_EventScript_NoJohtoTicket::
	msgbox VermilionCity_Text_TheShipSetSail
	release
	end

KJ_EventScript_NotBoarding::
	release
	end

KJ_EventScript_AskBoard::
	msgbox KJ_Text_SailorJohtoShip, MSGBOX_YESNO
	return

KJ_EventScript_SailToJohto::
	msgbox KJ_Text_SailorDeparting
	closemessage
	fadescreen FADE_TO_BLACK
	playse SE_SHIP
	waitse
	delay 30
	setflag FLAG_KJ_JOHTO_STARTED
	clearflag FLAG_SYS_PC_STORAGE_DISABLED @ ソウルフレイム: 3のしまへ　いかずに　ジョウトへ　いっても　パソコンを　つかえる　ように
	removeitem ITEM_SS_TICKET
	special KJ_StartJohto
	call_if_set FLAG_SET_WALL_CLOCK, KJ_EventScript_JohtoClockAlreadySet
	setrespawn HEAL_LOCATION_NEW_BARK_TOWN_HNS
	warp MAP_NEW_BARK_TOWN_PLAYERS_HOUSE_2F_HNS, 1
	waitstate
	releaseall
	end

KJ_EventScript_ThreeYearsGoHome::
	setvar VAR_TEMP_9, 1
	goto_if_unset FLAG_KJ_KANTO_CHAMPION, KJ_EventScript_ThreeYearsEnd
	goto_if_set FLAG_KJ_THREE_YEARS_PASSED, KJ_EventScript_ThreeYearsEnd
	goto_if_set FLAG_KJ_JOHTO_STARTED, KJ_EventScript_ThreeYearsEnd
	lockall
	fadescreen FADE_TO_BLACK
	warpsilent MAP_PALLET_TOWN_PLAYERS_HOUSE_1F, 0
	waitstate
	releaseall
	end

KJ_EventScript_ThreeYearsLater::
	setvar VAR_TEMP_9, 1
	goto_if_unset FLAG_KJ_KANTO_CHAMPION, KJ_EventScript_ThreeYearsEnd
	goto_if_set FLAG_KJ_THREE_YEARS_PASSED, KJ_EventScript_ThreeYearsEnd
	goto_if_set FLAG_KJ_JOHTO_STARTED, KJ_EventScript_ThreeYearsEnd
	lockall
	fadescreen FADE_TO_BLACK
	message KJ_Text_ThreeYearsLater
	waitmessage
	waitbuttonpress
	closemessage
	setflag FLAG_KJ_THREE_YEARS_PASSED
	setvar VAR_MAP_SCENE_PALLET_TOWN_OAK, 3  @ ファイアレッドの　ずかんの　ひょうかの　ばめんは　ださない（オーキドに　よばれて　いるので）
	fadescreen FADE_FROM_BLACK
	delay 20
	playse SE_PIN
	applymovement LOCALID_PLAYERS_HOUSE_1F_MOM, Common_Movement_ExclamationMark
	waitmovement 0
	msgbox KJ_Text_MomOakCalled
	closemessage
	releaseall
KJ_EventScript_ThreeYearsEnd::
	end

KJ_Text_MomOakCalled::
	.string "おかあさん“{PLAYER}！\n"
	.string "いま　オーキドはかせから\l"
	.string "でんわが　あったわよ\p"
	.string "だいじな　はなしが　あるから\n"
	.string "けんきゅうじょに　きてほしいって！$"

KJ_Text_OakChampion::
	.string "オーキド“おお　{PLAYER}！\n"
	.string "よく　きてくれた！\p"
	.string "きみが　チャンピオンに　なって\n"
	.string "もう　3ねんか‥\l"
	.string "はやい　ものじゃのう\p"
	.string "じつはな　わしの　しりあいが\n"
	.string "ジョウトちほうで　ポケモンの\l"
	.string "けんきゅうを　しておる\p"
	.string "ジョウトにも　カントーには　いない\n"
	.string "ポケモンが　たくさん　おるのじゃ\p"
	.string "{PLAYER}！　こんどは\n"
	.string "ジョウトを　たびして　みては\l"
	.string "どうじゃ？\p"
	.string "これを　もって　いきなさい！$"

KJ_Text_OakExplainTicket::
	.string "オーキド“それは　ジョウト　いきの\n"
	.string "ふねの　チケットじゃ\p"
	.string "クチバの　みなとから\n"
	.string "ワカバタウン　いきの　ふねが　でておる\p"
	.string "あたらしい　ぼうけんが\n"
	.string "まって　おるぞ！$"

KJ_Text_SailorJohtoShip::
	.string "その　チケットは！\n"
	.string "オーキドはかせから　きいてますよ\p"
	.string "ジョウトの　ワカバタウン　いきの\n"
	.string "ふねに　のりますか？$"

KJ_Text_SailorDeparting::
	.string "では　しゅっこう　します！$"

KJ_Text_ThreeYearsLater::
	.string "……　それから\n"
	.string "３ねんの　つきひが　ながれた……$"

@ ポケギアの　ヒビキの　ママ
MatchCall_Text_KjMom1::
	.string "ヒビキのママ『もしもし\n"
	.string "{PLAYER}くん？\p"
	.string "ジョウトの　たびは　どう？\p"
	.string "つかれたら　いつでも\n"
	.string "うちで　やすんで　いってね！$"

MatchCall_Text_KjMom2::
	.string "ヒビキのママ『{PLAYER}くん\n"
	.string "げんき？\p"
	.string "さっき　マサラタウンの\n"
	.string "おかあさんから　でんわが\l"
	.string "あったのよ\p"
	.string "あなたの　ことを　とても\n"
	.string "しんぱい　してたわ\p"
	.string "たまには　でんわして\n"
	.string "あげてね！$"

MatchCall_Text_KjMom3::
	.string "ヒビキのママ『{PLAYER}くん！\n"
	.string "ジョウトの　チャンピオン\l"
	.string "おめでとう！\p"
	.string "ヒビキが　きいたら\n"
	.string "きっと　くやしがるわね\p"
	.string "あのこ　いまごろ\n"
	.string "どこに　いるのかしら‥$"

@ カントーで　とけいを　あわせて　いるので　ワカバの　へやでは　あわせない
KJ_EventScript_JohtoClockAlreadySet::
	setvar VAR_NEWBARK_TOWN_STATE, 1
	return

@ カントー＆ジョウト: マサラタウンの　いえで　めが　さめたときの　おかあさん（ファイアレッドと　おなじ）
EventScript_AfterWhiteOutMomHealKj::
	lockall
	textcolor NPC_TEXT_COLOR_FEMALE
	applymovement LOCALID_PLAYERS_HOUSE_1F_MOM, Common_Movement_WalkInPlaceFasterDown
	waitmovement 0
	msgbox KJ_Text_MomWhiteOut1
	call Common_EventScript_OutOfCenterPartyHeal
	msgbox KJ_Text_MomWhiteOut2
	fadedefaultbgm
	releaseall
	end

KJ_Text_MomWhiteOut1:
	.string "おかあさん“{PLAYER}！\n"
	.string "おかえりなさい\p"
	.string "たいへん　だったわね\p"
	.string "すこし　やすんで　いったら\n"
	.string "どうかしら…？\l"
	.string "…　…　…$"

KJ_Text_MomWhiteOut2:
	.string "おかあさん“あらあら！\n"
	.string "あなたも　ポケモンも\l"
	.string "げんき　いっぱいね！\p"
	.string "さっき　オーキドはかせから\n"
	.string "きいたんだけど…\p"
	.string "ポケモンの　たいりょく　HPが\n"
	.string "なくなってきたら\p"
	.string "こまめに　ポケモンセンターで\n"
	.string "かいふく　させるか\p"
	.string "とおくに　ぼうけんするときは\n"
	.string "フレンドリィショップで\l"
	.string "キズぐすりを　かっておくのが\l"
	.string "きほん　らしいわよ\p"
	.string "それじゃ　おうえん　しているわ！\p"
	.string "きを　つけて！\n"
	.string "いってらっしゃい！$"
