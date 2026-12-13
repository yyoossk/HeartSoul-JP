SafariZone_EventScript_OutOfBallsMidBattle::
#if IS_FRLG
	setvar VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 3
#elif IS_HNS
	setvar VAR_SAFARI_ZONE_STATE, 1
#else
	setvar VAR_SAFARI_ZONE_STATE, 1
#endif
	special ExitSafariMode
#if IS_FRLG
	setwarp MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 4, 1
#elif IS_HNS
	goto_if_set FLAG_IN_KANTO_SAFARI_ZONE, SafariZone_EventScript_ExitKantoMidBattle
	setwarp MAP_SAFARI_ZONE_GATE_SAFARI_ZONE_ENTRANCE_HNS, 9, 3
#else
	setwarp MAP_ROUTE121_SAFARI_ZONE_ENTRANCE, 2, 5
#endif
	end

SafariZone_EventScript_ExitKantoMidBattle::
	clearflag FLAG_IN_KANTO_SAFARI_ZONE
	setwarp MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE_HNS, 5, 6
	end

SafariZone_EventScript_Exit::
#if IS_FRLG
	setvar VAR_MAP_SCENE_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 1
#elif IS_HNS
	setvar VAR_SAFARI_ZONE_STATE, 1
#else
	setvar VAR_SAFARI_ZONE_STATE, 1
#endif
	special ExitSafariMode
#if IS_FRLG
	warp MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE, 4, 1
#elif IS_HNS
	goto_if_set FLAG_IN_KANTO_SAFARI_ZONE, SafariZone_EventScript_ExitKanto
	warp MAP_SAFARI_ZONE_GATE_SAFARI_ZONE_ENTRANCE_HNS, 9, 3
#else
	warp MAP_ROUTE121_SAFARI_ZONE_ENTRANCE, 2, 5
#endif
	waitstate
	end

SafariZone_EventScript_ExitKanto::
	clearflag FLAG_IN_KANTO_SAFARI_ZONE
	warp MAP_FUCHSIA_CITY_SAFARI_ZONE_ENTRANCE_HNS, 5, 6
	waitstate
	end

SafariZone_EventScript_RetirePrompt::
	lockall
	msgbox SafariZone_Text_WouldYouLikeToExit, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, SafariZone_EventScript_Retire
	releaseall
	end

SafariZone_EventScript_Retire::
	goto SafariZone_EventScript_Exit

SafariZone_EventScript_TimesUp::
	lockall
	playse SE_DING_DONG
	message SafariZone_Text_TimesUp
	waitmessage
	waitbuttonpress
	releaseall
	goto SafariZone_EventScript_Exit

SafariZone_EventScript_OutOfBalls::
	lockall
	playse SE_DING_DONG
	message SafariZone_Text_OutOfBalls
	waitmessage
	waitbuttonpress
	releaseall
	goto SafariZone_EventScript_Exit

EventScript_PokeBlockFeeder::
	lockall
	special GetPokeblockFeederInFront
	goto_if_ne VAR_RESULT, 0xFFFF, SafariZone_EventScript_PokeblockPresent
	msgbox SafariZone_Text_PlacePokeblockOnFeeder, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, SafariZone_EventScript_ChoosePokeblock
	releaseall
	end

SafariZone_EventScript_ChoosePokeblock::
	fadescreen FADE_TO_BLACK
	special OpenPokeblockCaseOnFeeder
	waitstate
	goto_if_ne VAR_RESULT, 0xFFFF, SafariZone_EventScript_PokeblockPlaced
#ifdef BUGFIX
	releaseall  @ Only gets called from EventScript_PokeBlockFeeder which uses lockall.
#endif
	end

SafariZone_EventScript_PokeblockPlaced::
	message SafariZone_Text_PokeblockWasPlaced
	waitmessage
	waitbuttonpress
	releaseall
	end

SafariZone_EventScript_PokeblockPresent::
	message SafariZone_Text_PokeblockStillHere
	waitmessage
	waitbuttonpress
	releaseall
	end

SafariZone_EventScript_PokeblockGone::
	lockall
	message SafariZone_Text_PokeblockGone
	waitmessage
	waitbuttonpress
	releaseall
	end

SafariZone_Text_PokeblockGone:
	.string "{STR_VAR_1}は　ぜんぶ\nたべられて　しまった！$"

SafariZone_Text_WouldYouLikeToExit:
	.string "いますぐ　サファリゾーンから\nでますか？$"

SafariZone_Text_TimesUp:
	.string "ピンポーン！　じかんぎれです！\nサファリゲームは　しゅうりょうです$"

SafariZone_Text_OutOfBalls:
	.string "サファリボールが　なくなりました\nサファリゲームは　しゅうりょうです$"

SafariZone_Text_PlacePokeblockOnFeeder:
	.string "ポロックおきばに\nポロックを　おきますか？$"

SafariZone_Text_PokeblockStillHere:
	.string "まえに　おいた　{STR_VAR_1}が\nまだ　のこっている$"

SafariZone_Text_PokeblockWasPlaced:
	.string "{STR_VAR_1}を　ポロックおきばに\nおいた$"

Route121_SafariZoneEntrance_Text_WelcomeToSafariZone:
	.string "サファリゾーンへ　ようこそ！\pここでは　この　ちほうでは\nめずらしい　ポケモンを\lたくさん　みる　ことが　できます\pしかも　しぜんの　なかで\nいきいきと　くらす\lすがたが　みられます\pさらに　ポケモントレーナーにも\nかいほう　して　います\pポケモンを　つかまえて\nもちかえって　ください！\pサファリゾーンを\nおたのしみ　ください！$"

Route121_SafariZoneEntrance_Text_WelcomeFirstTime:
	.string "サファリゾーンへ　ようこそ！\nはじめて　ですか？$"

Route121_SafariZoneEntrance_Text_ComeInAndEnjoy:
	.string "サファリゾーンを\nおたのしみ　ください！$"

Route121_SafariZoneEntrance_Text_FirstTimeInfo:
	.string "サファリゾーンに　はいると\nポケモンを　つかまえる\lサファリボールが　30こ\lもらえます\pボールが　なくなるか\n500ぽ　あるくと\lサファリゲームは　おわりです\pサファリゾーンを\nおたのしみ　ください！$"

Route121_SafariZoneEntrance_Text_WouldYouLikeToPlay:
	.string "サファリゾーンへ　ようこそ！\p500えんで　つかまえ　ほうだい！\nサファリゲームを\lあそびますか？$"

Route121_SafariZoneEntrance_Text_PlayAnotherTime:
	.string "わかりました\nまた　あそびに　きてね！$"

Route121_SafariZoneEntrance_Text_NotEnoughMoney:
	.string "おかねが　たりません\nごめんなさい$"

Route121_SafariZoneEntrance_Text_ThatWillBe500Please:
	.string "500えん　いただきます$"

Route121_SafariZoneEntrance_Text_HereAreYourSafariBalls:
	.string "サファリボールを　どうぞ$"

Route121_SafariZoneEntrance_Text_Received30SafariBalls:
	.string "{PLAYER}は　サファリボールを\n30こ　うけとった！$"

Route121_SafariZoneEntrance_Text_PleaseEnjoyYourself:
	.string "ゲームが　おわったら\nおしらせ　します\pそれまで　たのしんで\nきて　ください！\lいってらっしゃい！$"

Route121_SafariZoneEntrance_Text_PCIsFull:
	.string "すみません！\nパソコンの　ボックスが\lいっぱい　です$"

Route121_SafariZoneEntrance_Text_YouNeedPokeblockCase:
	.string "すみません！\n"
	.string "ポロックケースを　おもちで\l"
	.string "ない　ようですね\p"
	.string "ポロックを　つかうと\n"
	.string "サファリゲームが　ずっと\l"
	.string "たのしく　なりますよ\p"
	.string "ポロックケースを　もって\n"
	.string "また　きて　ください\p"
	.string "ポロックケースは　あそこの\n"
	.string "おとこのこから　もらえますよ$"

SafariZone_South_Text_StillHaveTimeExit:
	.string "まだ　じかんが　のこっています\nもう　サファリゾーンから　でますか？$"

SafariZone_South_Text_EnjoyTheRestOfYourAdventure:
	.string "のこりの　ぼうけんを\nたのしんで　くださいね！$"

SafariZone_South_Text_ExitEarlyThankYouForPlaying:
	.string "わかりました\pのこった　サファリボールは\nおかえし　いただきます\pごりよう　ありがとう　ございました\nまた　おまちしています$"

SafariZone_South_Text_GoodLuck:
	.string "がんばって　くださいね！\pなにか　あったら　えんりょなく\nおこえかけ　ください！$"

SafariZone_South_Text_Boy:
	.string "しってた？\pあの　しかくい　はこに　ポロックを　おくと\nポケモンが　あつまって　くるんだよ！$"

SafariZone_South_Text_Man:
	.string "この　さきに　いきたい　けど\nじてんしゃ　もって　くるの　わすれた‥‥\pおくに　めずらしい　ポケモンが\nいそうな　きが　するのに！$"

SafariZone_Southwest_Text_Woman:
	.string "ポケモンに　ポロックを　なげても\nしらんぷり　される　ときが　あるのよ\pポケモンにも　すききらいが　あるのかしら？$"

SafariZone_Northwest_Text_Man:
	.string "ぜぇ‥‥　ぜぇ‥‥\nやっと　ここまで　きたけど‥‥\pつかれちゃって　ポケモン　つかまえる\nげんきも　のこって　ないよ‥‥$"

SafariZone_North_Text_Fisherman:
	.string "ホウエンに　いない　みずポケモンを\nさがしに　きたんだけど‥‥\pみずうみは　どこにあるのか\nきみ　しってるかい？$"

SafariZone_North_Text_Man:
	.string "ここで　めずらしい　ポケモンを\nたくさん　つかまえて\lともだちと　こうかん　するんだ！$"

SafariZone_South_Text_Youngster:
	.string "ポロックおきばに　おいた　ポロックが\nいつのまにか　なくなっていた‥‥\pしらない　うちに\nポケモンが　たべちゃったのかな？$"

Route121_SafariZoneEntrance_Text_TrainerTip:
	.string "じかんに　なりましたら\nこちらから　おしらせ　しますので\pぞんぶんに　おたのしみ　ください！\nでは　いってらっしゃい！$"

SafariZone_Southwest_Text_RestHouseSign:
	.string "あるき　つかれたら　ちょっと　ひといき！\n「みんなの　きゅうけいじょ」$"

SafariZone_RestHouse_Text_Youngster:
	.string "おれ　ポロック　もってないけど\nポケモン　たくさん　つかまえたよ\pちかづいて　ボールを　なげる　だけで\nけっこう　つかまえられる　もんだよ！$"

SafariZone_RestHouse_Text_PsychicM:
	.string "ポロックを　つかうと　いつもより\nちょっぴり　にげにくく　なるみたい\pだから　にげにくい　ポケモンに　つかっても\nあんまり　いみが　ないかもね$"

SafariZone_RestHouse_Text_FatMan:
	.string "ポロックおきばに　ポロック　おいて\nポケモンを　つかまえると\pおなじ　ような　せいかくの　ポケモンが\nあつまる　きが　するなあ$"

SafariZone_South_Text_AreaOffLimits1:
	.string "まだ　じかんが　のこっていますが\nサファリゾーンを　やめますか？$"

SafariZone_Southeast_Text_ExpansionIsFinished:
	.string "サファリゾーンの　かくちょう　こうじが\nしゅうりょう　しました\pあたらしい　エリアも\nたのしんで　くださいね！$"

SafariZone_South_Text_AreaOffLimits2:
	.string "このさきは　ただいま　こうじちゅう　のため\nたちいり　きんしに　なっています$"

SafariZone_Southeast_Text_LittleGirl:
	.string "わーい　わーい！\nはじめて　みる　ポケモンが　いっぱい！$"

SafariZone_Southeast_Text_FatMan:
	.string "このへんに　いる　ポケモンは\nはじめて　みるやつ　ばっかりだ！\pそんな　めずらしい　ポケモンが\nつかまえ　ほうだい　だなんて　すげー！$"

SafariZone_Southeast_Text_RichBoy:
	.string "このへんに　いる　ポケモンは\nホウエンちほう　いがいの　とちに\lすんでる　ポケモン　らしいぜ$"

SafariZone_Northeast_Text_Boy:
	.string "サファリボールが　あと　すこししか\nのこって　ないんだよ\lなにを　つかまえるか　まよっちゃうなあ$"

SafariZone_Northeast_Text_Woman:
	.string "ピカチュウが　ここで　みられるって\nきいたんだけど　どこに　いるのかしら$"

SafariZone_Northeast_Text_Girl:
	.string "あーん　ポケモンが\nなかなか　つかまらないわっ！\pこのままじゃ　にゅうじょうりょうの\nモトが　とれないわっ！$"
