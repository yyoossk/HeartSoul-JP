MauvilleCity_PokemonCenter_1F_EventScript_MauvilleOldMan::
	special Script_GetCurrentMauvilleMan
	switch VAR_RESULT
	case MAUVILLE_MAN_BARD, MauvilleCity_PokemonCenter_1F_EventScript_Bard
	case MAUVILLE_MAN_HIPSTER, MauvilleCity_PokemonCenter_1F_EventScript_Hipster
	case MAUVILLE_MAN_TRADER, MauvilleCity_PokemonCenter_1F_EventScript_Trader
	case MAUVILLE_MAN_STORYTELLER, MauvilleCity_PokemonCenter_1F_EventScript_Storyteller
	case MAUVILLE_MAN_GIDDY, MauvilleCity_PokemonCenter_1F_EventScript_Giddy
	end

@ Bard
MauvilleCity_PokemonCenter_1F_EventScript_Bard::
	lock
	faceplayer
	msgbox MauvilleCity_PokemonCenter_1F_Text_WouldYouLikeToHearMySong, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, MauvilleCity_PokemonCenter_1F_EventScript_PlaySong
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_DeclineSong
	end

MauvilleCity_PokemonCenter_1F_EventScript_PlaySong::
	setvar VAR_0x8004, FALSE  @ Play his current song
	special PlayBardSong
	delay 60
	special HasBardSongBeenChanged
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_PokemonCenter_1F_EventScript_AskToWriteLyrics
	msgbox MauvilleCity_PokemonCenter_1F_Text_WishICouldPlaySongForOthers, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_DeclineSong::
	msgbox MauvilleCity_PokemonCenter_1F_Text_BardFeelingTheBlues1, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_AskToWriteLyrics::
	msgbox MauvilleCity_PokemonCenter_1F_Text_WouldYouLikeToWriteSomeLyrics, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, MauvilleCity_PokemonCenter_1F_EventScript_WriteLyrics
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_DeclineWritingLyrics
	end

MauvilleCity_PokemonCenter_1F_EventScript_WriteLyrics::
	setvar VAR_0x8004, EASY_CHAT_TYPE_BARD_SONG
	call Common_ShowEasyChatScreen
	lock
	faceplayer
	goto_if_eq VAR_RESULT, 0, MauvilleCity_PokemonCenter_1F_EventScript_DeclineWritingLyrics
	msgbox MauvilleCity_PokemonCenter_1F_Text_LetMeSingItForYou, MSGBOX_DEFAULT
	setvar VAR_0x8004, TRUE  @ Play the new song
	special PlayBardSong
	delay 60
	msgbox MauvilleCity_PokemonCenter_1F_Text_ThatHowYouWantedSongToGo, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_WriteLyrics
	special SaveBardSongLyrics
	msgbox MauvilleCity_PokemonCenter_1F_Text_IllSingThisSongForAWhile, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_DeclineWritingLyrics::
	msgbox MauvilleCity_PokemonCenter_1F_Text_BardFeelingTheBlues2, MSGBOX_DEFAULT
	release
	end

@ Hipster
MauvilleCity_PokemonCenter_1F_EventScript_Hipster::
	lock
	faceplayer
	setflag FLAG_UNLOCKED_TRENDY_SAYINGS
	msgbox MauvilleCity_PokemonCenter_1F_Text_TeachWhatsHipAndHappening, MSGBOX_DEFAULT
	special HasHipsterTaughtWord
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_PokemonCenter_1F_EventScript_TryTeachWord
	msgbox MauvilleCity_PokemonCenter_1F_Text_IAlreadyTaughtYou, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_TryTeachWord::
	special HipsterTryTeachWord
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_PokemonCenter_1F_EventScript_TeachWord
	msgbox MauvilleCity_PokemonCenter_1F_Text_IveGotNothingNewToTeach, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_TeachWord::
	msgbox MauvilleCity_PokemonCenter_1F_Text_HaveYouHeardOfWord, MSGBOX_DEFAULT
	special SetHipsterTaughtWord
	release
	end

@ Trader
MauvilleCity_PokemonCenter_1F_Text_WantToTradeDecor:
	.string "わし　グッズこうかんオヤジ\nわしと　グッズの　こうかん　する？$"

MauvilleCity_PokemonCenter_1F_Text_TraderFeelingTheBlues:
	.string "そう‥‥\nわし　ざんねん‥‥$"

MauvilleCity_PokemonCenter_1F_Text_WeveAlreadyTraded:
	.string "でも　きみとは　このまえ\nグッズの　こうかん　したよね$"

MauvilleCity_PokemonCenter_1F_Text_PickADecorItem:
	.string "これ　わしが　もってる　グッズ\nなにか　ほしいの　あったら　いってね$"

MauvilleCity_PokemonCenter_1F_Text_YouDontWantAnything:
	.string "ほしい　グッズ　ないの？\nわし　ざんねん‥‥$"

MauvilleCity_PokemonCenter_1F_Text_OnceBelongedToPlayerDoYouWantIt:
	.string "それは　{STR_VAR_1}さんが\nつかってた　グッズ　だよ\pこれに　するかい？$"

MauvilleCity_PokemonCenter_1F_Text_YouDontHaveAnyDecor:
	.string "‥‥って　きみ　グッズ\nひとつも　もってない　じゃん！$"

MauvilleCity_PokemonCenter_1F_Text_PickTheDecorToTrade:
	.string "じゃあ　こうかんに　だしてくれる\nグッズを　えらんで！$"

MauvilleCity_PokemonCenter_1F_Text_YouDontWantToTrade:
	.string "こうかん　して　くれないの？\nわし　ざんねん‥‥$"

MauvilleCity_PokemonCenter_1F_Text_YouveNoRoomForThis:
	.string "きみ　{STR_VAR_2}が　いっぱいで\nもう　もてないよ$"

MauvilleCity_PokemonCenter_1F_Text_SoWellTradeTheseDecor:
	.string "じゃあ　わしの　{STR_VAR_3}と\nきみの　{STR_VAR_2}を　こうかんするよ？$"

MauvilleCity_PokemonCenter_1F_Text_ThatDecorIsInUse:
	.string "きみ　いま　そのグッズ　かざってるね\nかざってる　グッズは　こうかん　できないよ$"

MauvilleCity_PokemonCenter_1F_Text_SendDecorToYourPC:
	.string "じゃあ　こうかん！\lきみの　パソコンに\nグッズを　おくっておくよ$"

MauvilleCity_PokemonCenter_1F_Text_CantTradeThatOne:
	.string "ああ！　ごめん！\nそれ　とっても　レアな　グッズ　だから\lこうかん　できないんだ！\pほかに　ほしい　グッズ　ある？$"

MauvilleCity_PokemonCenter_1F_EventScript_Trader::
	lock
	faceplayer
	msgbox MauvilleCity_PokemonCenter_1F_Text_WantToTradeDecor, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_DeclineTrade
	special GetTraderTradedFlag
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_PokemonCenter_1F_EventScript_AlreadyTraded
	message MauvilleCity_PokemonCenter_1F_Text_PickADecorItem
	waitmessage
	goto MauvilleCity_PokemonCenter_1F_EventScript_PickDecorToReceive
	end

MauvilleCity_PokemonCenter_1F_EventScript_DeclineTrade::
	msgbox MauvilleCity_PokemonCenter_1F_Text_TraderFeelingTheBlues, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_AlreadyTraded::
	msgbox MauvilleCity_PokemonCenter_1F_Text_WeveAlreadyTraded, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_PickDecorToReceive::
	special TraderMenuGetDecoration
	waitstate
	goto_if_eq VAR_0x8004, 0, MauvilleCity_PokemonCenter_1F_EventScript_CancelPickDecor
	goto_if_eq VAR_0x8004, 0xFFFF, MauvilleCity_PokemonCenter_1F_EventScript_InvalidDecor
	msgbox MauvilleCity_PokemonCenter_1F_Text_OnceBelongedToPlayerDoYouWantIt, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_PickDifferentDecor
	special DoesPlayerHaveNoDecorations
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_PokemonCenter_1F_EventScript_DontHaveAnyDecor
	goto MauvilleCity_PokemonCenter_1F_EventScript_PickDecorToGive
	end

MauvilleCity_PokemonCenter_1F_EventScript_CancelPickDecor::
	msgbox MauvilleCity_PokemonCenter_1F_Text_YouDontWantAnything, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_InvalidDecor::
	message MauvilleCity_PokemonCenter_1F_Text_CantTradeThatOne
	waitmessage
	goto MauvilleCity_PokemonCenter_1F_EventScript_PickDecorToReceive
	end

MauvilleCity_PokemonCenter_1F_EventScript_PickDifferentDecor::
	message MauvilleCity_PokemonCenter_1F_Text_PickADecorItem
	waitmessage
	goto MauvilleCity_PokemonCenter_1F_EventScript_PickDecorToReceive
	end

MauvilleCity_PokemonCenter_1F_EventScript_DontHaveAnyDecor::
	msgbox MauvilleCity_PokemonCenter_1F_Text_YouDontHaveAnyDecor, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_PickDecorToGive::
	msgbox MauvilleCity_PokemonCenter_1F_Text_PickTheDecorToTrade, MSGBOX_DEFAULT
	special TraderShowDecorationMenu
	waitstate
	goto_if_eq VAR_0x8006, 0, MauvilleCity_PokemonCenter_1F_EventScript_CancelGiveDecor
	goto_if_eq VAR_0x8006, 0xFFFF, MauvilleCity_PokemonCenter_1F_EventScript_DecorInUse
	special IsDecorationCategoryFull
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_PokemonCenter_1F_EventScript_NoRoomForDecor
	msgbox MauvilleCity_PokemonCenter_1F_Text_SoWellTradeTheseDecor, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_PickDecorToGive
	special TraderDoDecorationTrade
	msgbox MauvilleCity_PokemonCenter_1F_Text_SendDecorToYourPC, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_CancelGiveDecor::
	msgbox MauvilleCity_PokemonCenter_1F_Text_YouDontWantToTrade, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_DecorInUse::
	msgbox MauvilleCity_PokemonCenter_1F_Text_ThatDecorIsInUse, MSGBOX_DEFAULT
	goto MauvilleCity_PokemonCenter_1F_EventScript_PickDecorToGive
	end

MauvilleCity_PokemonCenter_1F_EventScript_NoRoomForDecor::
	msgbox MauvilleCity_PokemonCenter_1F_Text_YouveNoRoomForThis, MSGBOX_DEFAULT
	release
	end

@ Storyteller
MauvilleCity_PokemonCenter_1F_Text_WillYouHearMyTale:
	.string "わし　でんせつおやじ\nでんせつの　トレーナーの　はなし　するよ\pわしの　ハナシ　ききたい？$"

MauvilleCity_PokemonCenter_1F_Text_StorytellerFeelingTheBlues:
	.string "そう‥‥\nわし　ざんねん‥‥$"

MauvilleCity_PokemonCenter_1F_Text_WhichTaleToTell:
	.string "わしが　しってる　でんせつは　これだけ\nどの　でんせつが　ききたい？$"

MauvilleCity_PokemonCenter_1F_Text_IKnowNoTales:
	.string "でも　わし‥‥\nでんせつの　トレーナーの　はなし\lなにも　しらない\pどこかに　でんせつに　のこる\nトレーナーは　いないかなあ$"

MauvilleCity_PokemonCenter_1F_Text_YouDidStatXTimes:
	.string "‥‥え！！！\pきみ　{STR_VAR_1}かい　も\n{STR_VAR_2}　の！？\p‥‥ううむ　それは　すごい！\nあたらしい　でんせつの　はじまりだ！$"

MauvilleCity_PokemonCenter_1F_Text_CouldThereBeOtherLegends:
	.string "これより　もっとすごい\nでんせつを　もってる　トレーナー\lどこかに　いない　かなあ‥$"

MauvilleCity_PokemonCenter_1F_Text_HaveYouAnyLegendaryTales:
	.string "‥‥きみ　トレーナー？\pだったら　なにか　でんせつっぽい　はなし\nきかせてよ$"

@ Unused
MauvilleCity_PokemonCenter_1F_Text_HearAnotherLegendaryTale:
	.string "ところで‥\nまだ　でんせつ　ききたい？$"

MauvilleCity_PokemonCenter_1F_Text_NotWorthyOfLegend:
	.string "‥‥うーん　ものたりない　なあ\pもっと　すごい　はなしを\nきかせて　ほしいなあ$"

MauvilleCity_PokemonCenter_1F_Text_IWishMorePeopleWereInterested:
	.string "もっと　たくさんの　ひとに\nでんせつの　トレーナーの　はなし\lきいて　ほしいなあ$"

MauvilleCity_PokemonCenter_1F_Text_SavedGameTitle::
	.string "レポートを　かきまくった　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_SavedGameAction::
	.string "レポートを　かいた$"

MauvilleCity_PokemonCenter_1F_Text_SavedGameStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\p{STR_VAR_1}かいも\nレポートを　かいた　らしい！\p{STR_VAR_3}ほど　ようじん　ぶかい\nトレーナーは　いない　だろう！$"

MauvilleCity_PokemonCenter_1F_Text_TrendsStartedTitle::
	.string "りゅうこう　はっしん　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_TrendsStartedAction::
	.string "りゅうこうを　つくった$"

MauvilleCity_PokemonCenter_1F_Text_TrendsStartedStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\p{STR_VAR_1}かいも\nりゅうこうを　うみだした　らしい！\p{STR_VAR_3}こそが　つぎつぎと\nホウエンの　りゅうこうを　うみだしている！$"

MauvilleCity_PokemonCenter_1F_Text_BerriesPlantedTitle::
	.string "きのみを　うえまくった　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_BerriesPlantedAction::
	.string "きのみを　うえた$"

MauvilleCity_PokemonCenter_1F_Text_BerriesPlantedStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\p{STR_VAR_1}かいも\nきのみを　うめた　そうだ！\p{STR_VAR_3}は　でんせつの\nきのみ　ずき　だな！$"

MauvilleCity_PokemonCenter_1F_Text_BikeTradesTitle::
	.string "じてんしゃ　だいすき　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_BikeTradesAction::
	.string "じてんしゃを　こうかんした$"

MauvilleCity_PokemonCenter_1F_Text_BikeTradesStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nじてんしゃを　こうかんした　そうだ！\p{STR_VAR_3}は　よほどの\nじてんしゃ　だいすき　トレーナー　だな！$"

MauvilleCity_PokemonCenter_1F_Text_InterviewsTitle::
	.string "インタビューに　こたえまくった　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_InterviewsAction::
	.string "インタビューに　こたえた$"

MauvilleCity_PokemonCenter_1F_Text_InterviewsStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nインタビューを　うけた　そうだ！\p{STR_VAR_3}は　とても\nちゅうもく　される　トレーナー　だろう！$"

MauvilleCity_PokemonCenter_1F_Text_TrainerBattlesTitle::
	.string "しょうぶ　だいすき　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_TrainerBattlesAction::
	.string "しょうぶ　した$"

MauvilleCity_PokemonCenter_1F_Text_TrainerBattlesStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nポケモン　しょうぶを　した　そうだ！\p{STR_VAR_3}は　トレーナーを　みると\nしょうぶ　せずに　おれない　トレーナーだ！$"

MauvilleCity_PokemonCenter_1F_Text_PokemonCaughtTitle::
	.string "つかまえまくった　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_PokemonCaughtAction::
	.string "ポケモンを　つかまえた$"

MauvilleCity_PokemonCenter_1F_Text_PokemonCaughtStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}ひき　もの\nポケモンを　つかまえた　そうだ！\p{STR_VAR_3}こそ　でんせつの\nポケモン　つかまえ　じょうず　だ！$"

MauvilleCity_PokemonCenter_1F_Text_FishingPokemonCaughtTitle::
	.string "つりまくった　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_FishingPokemonCaughtAction::
	.string "ポケモンを　つった$"

MauvilleCity_PokemonCenter_1F_Text_FishingPokemonCaughtStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}ひき　もの\nポケモンを　つった　そうだ！\p{STR_VAR_3}こそ　でんせつの\nつり　めいじん　だ！$"

MauvilleCity_PokemonCenter_1F_Text_EggsHatchedTitle::
	.string "タマゴを　あたため　つづけた　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_EggsHatchedAction::
	.string "タマゴを　かえした$"

MauvilleCity_PokemonCenter_1F_Text_EggsHatchedStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\p{STR_VAR_1}こ　もの　タマゴを\nかえした　そうだ！\p{STR_VAR_3}こそ　でんせつの\nタマゴ　あたため　トレーナーだ！$"

MauvilleCity_PokemonCenter_1F_Text_PokemonEvolvedTitle::
	.string "しんか　させまくった　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_PokemonEvolvedAction::
	.string "ポケモンを　しんか　させた$"

MauvilleCity_PokemonCenter_1F_Text_PokemonEvolvedStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}ひきもの\nポケモンを　しんか　させたそうだ！\p{STR_VAR_3}こそ　さいこうの\nポケモン　しんか　マスターだ！$"

MauvilleCity_PokemonCenter_1F_Text_UsedPokemonCenterTitle::
	.string "ポケモンセンター　だいすき　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_UsedPokemonCenterAction::
	.string "ポケモンセンターで　かいふくした$"

MauvilleCity_PokemonCenter_1F_Text_UsedPokemonCenterStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nポケモンセンターで　かいふく　したのだ！\p{STR_VAR_3}ほど　ポケモンセンターが\nすきな　トレーナーも　いない　だろう！$"

MauvilleCity_PokemonCenter_1F_Text_RestedAtHomeTitle::
	.string "さとがえり　だいすき　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_RestedAtHomeAction::
	.string "じぶんの　いえで　かいふくした$"

MauvilleCity_PokemonCenter_1F_Text_RestedAtHomeStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nじぶんの　いえで　かいふく　したのだ！\p{STR_VAR_3}ほど　さとがえりが\nすきな　トレーナーも　いないだろう！$"

MauvilleCity_PokemonCenter_1F_Text_SafariGamesTitle::
	.string "サファリゾーンに　いりびたった　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_SafariGamesAction::
	.string "サファリゾーンに　はいった$"

MauvilleCity_PokemonCenter_1F_Text_SafariGamesStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nサファリゾーンに　はいった　そうだ！\p{STR_VAR_3}は　サファリゾーンでは\nやせいの　ちが　さわぐ　トレーナーだ！$"

MauvilleCity_PokemonCenter_1F_Text_UsedCutTitle::
	.string "いあいぎりを　しまくった　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_UsedCutAction::
	.string "いあいぎり　した$"

MauvilleCity_PokemonCenter_1F_Text_UsedCutStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nいあいぎりを　つかった　そうだ！\p{STR_VAR_3}は　いあいぎりが\nすきで　しょうがない　トレーナー　なのだ！$"

MauvilleCity_PokemonCenter_1F_Text_UsedRockSmashTitle::
	.string "いわを　くだかずに　おれない　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_UsedRockSmashAction::
	.string "いわくだき　した$"

MauvilleCity_PokemonCenter_1F_Text_UsedRockSmashStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nいわくだきを　つかった　そうだ！\p{STR_VAR_3}は　いわを　みたら\nくだかずに　おれない　トレーナー　なのだ！$"

MauvilleCity_PokemonCenter_1F_Text_MovedBasesTitle::
	.string "ひっこし　だいすき　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_MovedBasesAction::
	.string "ひっこし　した$"

MauvilleCity_PokemonCenter_1F_Text_MovedBasesStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nひみつきちを　ひっこし　したそうだ！\p{STR_VAR_3}は　ひっこしが\nとっても　すきな　トレーナー　なのだ！$"

MauvilleCity_PokemonCenter_1F_Text_UsedSplashTitle::
	.string "はねまくり　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_UsedSplashAction::
	.string "はねるを　つかった$"

MauvilleCity_PokemonCenter_1F_Text_UsedSplashStory::
	.string "{STR_VAR_3}という\nトレーナーの　はなし　だが‥‥\pなんと　{STR_VAR_1}かいも\nはねるを　つかった　らしい！\p{STR_VAR_3}は　はねる　のが\nとっても　すきな　トレーナー　なのだ！$"

MauvilleCity_PokemonCenter_1F_Text_UsedStruggleTitle::
	.string "あきらめない　トレーナー$"

MauvilleCity_PokemonCenter_1F_Text_UsedStruggleAction::
	.string "Resorted to using STRUGGLE$"

MauvilleCity_PokemonCenter_1F_Text_UsedStruggleStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER had to rely on STRUGGLE\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} is a tenacious TRAINER\n"
	.string "who never gives in to adversity!$"

MauvilleCity_PokemonCenter_1F_Text_SlotJackpotsTitle::
	.string "The SLOT Champ$"

MauvilleCity_PokemonCenter_1F_Text_SlotJackpotsAction::
	.string "Won the jackpot on the SLOTS$"

MauvilleCity_PokemonCenter_1F_Text_SlotJackpotsStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER won the jackpot on\n"
	.string "the SLOTS {STR_VAR_1} times.\p"
	.string "{STR_VAR_3} is a TRAINER who was lucky\n"
	.string "on the SLOTS!$"

MauvilleCity_PokemonCenter_1F_Text_RouletteWinsTitle::
	.string "The ROULETTE Champ$"

MauvilleCity_PokemonCenter_1F_Text_RouletteWinsAction::
	.string "Had consecutive ROULETTE wins of$"

MauvilleCity_PokemonCenter_1F_Text_RouletteWinsStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER won in ROULETTE\n"
	.string "{STR_VAR_1} times in a row.\p"
	.string "{STR_VAR_3} was lucky when the ball\n"
	.string "bounced in ROULETTE!$"

MauvilleCity_PokemonCenter_1F_Text_BattleTowerChallengesTitle::
	.string "The BATTLE TOWER Challenger$"

MauvilleCity_PokemonCenter_1F_Text_BattleTowerChallengesAction::
	.string "Took the BATTLE TOWER challenge$"

MauvilleCity_PokemonCenter_1F_Text_BattleTowerChallengesStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER took the BATTLE TOWER\n"
	.string "challenge {STR_VAR_1} times!\p"
	.string "{STR_VAR_3} is a TRAINER who aspires\n"
	.string "for excellence in the BATTLE TOWER!$"

MauvilleCity_PokemonCenter_1F_Text_MadePokeblocksTitle::
	.string "The Blend-Loving TRAINER$"

MauvilleCity_PokemonCenter_1F_Text_MadePokeblocksAction::
	.string "Made ポロックS$"

MauvilleCity_PokemonCenter_1F_Text_MadePokeblocksStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER made ポロックS\n"
	.string "{STR_VAR_1} times!\p"
	.string "There is none better at using a BERRY\n"
	.string "BLENDER than {STR_VAR_3}!$"

MauvilleCity_PokemonCenter_1F_Text_EnteredContestsTitle::
	.string "The CONTEST-Loving TRAINER$"

MauvilleCity_PokemonCenter_1F_Text_EnteredContestsAction::
	.string "Entered CONTESTS$"

MauvilleCity_PokemonCenter_1F_Text_EnteredContestsStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER entered CONTESTS\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must love showing off\n"
	.string "POKéMON to others!$"

MauvilleCity_PokemonCenter_1F_Text_WonContestsTitle::
	.string "The CONTEST Master$"

MauvilleCity_PokemonCenter_1F_Text_WonContestsAction::
	.string "Won CONTESTS$"

MauvilleCity_PokemonCenter_1F_Text_WonContestsStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER won CONTESTS\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must be an incredible\n"
	.string "CONTEST master!$"

MauvilleCity_PokemonCenter_1F_Text_TimesShoppedTitle::
	.string "The Happy Shopper$"

MauvilleCity_PokemonCenter_1F_Text_TimesShoppedAction::
	.string "Shopped$"

MauvilleCity_PokemonCenter_1F_Text_TimesShoppedStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER bought items in shops\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must be one of those\n"
	.string "people who are born to shop.$"

MauvilleCity_PokemonCenter_1F_Text_UsedItemFinderTitle::
	.string "The Item-Finding TRAINER$"

MauvilleCity_PokemonCenter_1F_Text_UsedItemFinderAction::
	.string "Used an ITEMFINDER$"

MauvilleCity_PokemonCenter_1F_Text_UsedItemFinderStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER used an ITEMFINDER\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must enjoy scouring the\n"
	.string "ground for hidden items!$"

MauvilleCity_PokemonCenter_1F_Text_TimesRainedTitle::
	.string "The Rain-Soaked TRAINER$"

MauvilleCity_PokemonCenter_1F_Text_TimesRainedAction::
	.string "Got rained on$"

MauvilleCity_PokemonCenter_1F_Text_TimesRainedStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER got soaked by rain\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3}'s charisma must even\n"
	.string "attract rain!$"

MauvilleCity_PokemonCenter_1F_Text_CheckedPokedexTitle::
	.string "The Avid POKéDEX Reader$"

MauvilleCity_PokemonCenter_1F_Text_CheckedPokedexAction::
	.string "Checked a POKéDEX$"

MauvilleCity_PokemonCenter_1F_Text_CheckedPokedexStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER checked a POKéDEX\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must love inspecting\n"
	.string "POKéMON in a POKéDEX!$"

MauvilleCity_PokemonCenter_1F_Text_ReceivedRibbonsTitle::
	.string "The RIBBON Collector$"

MauvilleCity_PokemonCenter_1F_Text_ReceivedRibbonsAction::
	.string "Received RIBBONS$"

MauvilleCity_PokemonCenter_1F_Text_ReceivedRibbonsStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER received RIBBONS\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must be a TRAINER who\n"
	.string "loves to collect RIBBONS!$"

MauvilleCity_PokemonCenter_1F_Text_LedgesJumpedTitle::
	.string "The Ledge-Jumping TRAINER$"

MauvilleCity_PokemonCenter_1F_Text_LedgesJumpedAction::
	.string "Jumped down ledges$"

MauvilleCity_PokemonCenter_1F_Text_LedgesJumpedStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER jumped down ledges\n"
	.string "{STR_VAR_1} times!\p"
	.string "If there's a ledge to be jumped,\n"
	.string "{STR_VAR_3} can't ignore it!$"

MauvilleCity_PokemonCenter_1F_Text_TVWatchedTitle::
	.string "The Legendary TV Viewer$"

MauvilleCity_PokemonCenter_1F_Text_TVWatchedAction::
	.string "Watched TV$"

MauvilleCity_PokemonCenter_1F_Text_TVWatchedStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER watched TV\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must love watching TV!$"

MauvilleCity_PokemonCenter_1F_Text_CheckedClockTitle::
	.string "The Time-Conscious TRAINER$"

MauvilleCity_PokemonCenter_1F_Text_CheckedClockAction::
	.string "Checked the time$"

MauvilleCity_PokemonCenter_1F_Text_CheckedClockStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER checked the time\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must be a punctual TRAINER\n"
	.string "who's conscious of the time.$"

MauvilleCity_PokemonCenter_1F_Text_WonLotteryTitle::
	.string "The POKéMON LOTTERY Wizard$"

MauvilleCity_PokemonCenter_1F_Text_WonLotteryAction::
	.string "Won POKéMON LOTTERIES$"

MauvilleCity_PokemonCenter_1F_Text_WonLotteryStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER won POKéMON LOTTERIES\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must have many friends\n"
	.string "to trade POKéMON with!$"

MauvilleCity_PokemonCenter_1F_Text_UsedDaycareTitle::
	.string "The DAY CARE-Using Trainer$"

MauvilleCity_PokemonCenter_1F_Text_UsedDaycareAction::
	.string "Left POKéMON at the DAY CARE$"

MauvilleCity_PokemonCenter_1F_Text_UsedDaycareStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER left POKéMON with the\n"
	.string "DAY CARE {STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must be a real go-getter\n"
	.string "who raises POKéMON aggressively!$"

MauvilleCity_PokemonCenter_1F_Text_RodeCableCarTitle::
	.string "The CABLE CAR-Loving TRAINER$"

MauvilleCity_PokemonCenter_1F_Text_RodeCableCarAction::
	.string "Rode the CABLE CAR$"

MauvilleCity_PokemonCenter_1F_Text_RodeCableCarStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER rode the CABLE CAR\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must be a busy TRAINER\n"
	.string "who's up and down all the time!$"

MauvilleCity_PokemonCenter_1F_Text_HotSpringsTitle::
	.string "The Hot Spring-Loving TRAINER$"

MauvilleCity_PokemonCenter_1F_Text_HotSpringsAction::
	.string "Bathed in hot springs$"

MauvilleCity_PokemonCenter_1F_Text_HotSpringsStory::
	.string "This is a tale of a TRAINER\n"
	.string "named {STR_VAR_3}.\p"
	.string "This TRAINER bathed in hot springs\n"
	.string "{STR_VAR_1} times!\p"
	.string "{STR_VAR_3} must be a TRAINER with\n"
	.string "baby-smooth skin!$"


MauvilleCity_PokemonCenter_1F_EventScript_Storyteller::
	lock
	faceplayer
	setvar VAR_0x8008, 0
	setvar VAR_0x8009, 0
	setvar VAR_0x800A, 0
	setvar VAR_0x800B, 0
	msgbox MauvilleCity_PokemonCenter_1F_Text_WillYouHearMyTale, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_DeclineStoryteller
	specialvar VAR_RESULT, StorytellerGetFreeStorySlot
	goto_if_eq VAR_RESULT, 0, MauvilleCity_PokemonCenter_1F_EventScript_KnowNoTales
	message MauvilleCity_PokemonCenter_1F_Text_WhichTaleToTell
	waitmessage
	special StorytellerStoryListMenu
	waitstate
	goto_if_eq VAR_RESULT, 0, MauvilleCity_PokemonCenter_1F_EventScript_CancelStorySelection
	setvar VAR_0x8008, 1
	special Script_StorytellerDisplayStory
	waitmessage
	waitbuttonpress
	specialvar VAR_RESULT, StorytellerUpdateStat
	goto_if_eq VAR_RESULT, 0, MauvilleCity_PokemonCenter_1F_EventScript_AreThereOtherTales
	goto MauvilleCity_PokemonCenter_1F_EventScript_TellPlayersTale

MauvilleCity_PokemonCenter_1F_EventScript_CancelStorySelection::
	goto MauvilleCity_PokemonCenter_1F_EventScript_DeclineStoryteller
	end

MauvilleCity_PokemonCenter_1F_EventScript_AreThereOtherTales::
	msgbox MauvilleCity_PokemonCenter_1F_Text_CouldThereBeOtherLegends, MSGBOX_DEFAULT
	specialvar VAR_RESULT, HasStorytellerAlreadyRecorded
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_PokemonCenter_1F_EventScript_StorytellerEnd
	goto MauvilleCity_PokemonCenter_1F_EventScript_DoYouHaveAnyTales

MauvilleCity_PokemonCenter_1F_EventScript_KnowNoTales::
	msgbox MauvilleCity_PokemonCenter_1F_Text_IKnowNoTales, MSGBOX_DEFAULT
MauvilleCity_PokemonCenter_1F_EventScript_DoYouHaveAnyTales::
	msgbox MauvilleCity_PokemonCenter_1F_Text_HaveYouAnyLegendaryTales, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_DeclineStoryteller
	specialvar VAR_RESULT, Script_StorytellerInitializeRandomStat
	goto_if_eq VAR_RESULT, 1, MauvilleCity_PokemonCenter_1F_EventScript_TellPlayersTale
	msgbox MauvilleCity_PokemonCenter_1F_Text_NotWorthyOfLegend, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_TellPlayersTale::
	msgbox MauvilleCity_PokemonCenter_1F_Text_YouDidStatXTimes, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_DeclineStoryteller::
	msgbox MauvilleCity_PokemonCenter_1F_Text_StorytellerFeelingTheBlues, MSGBOX_DEFAULT
	release
	end

@ Unused
MauvilleCity_PokemonCenter_1F_EventScript_WaitingForRecordMix::
	msgbox MauvilleCity_PokemonCenter_1F_Text_IWishMorePeopleWereInterested, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_StorytellerEnd::
	release
	end

@ Giddy
MauvilleCity_PokemonCenter_1F_Text_HearMyStory:
	.string "わし　メルヘンおやじ\nとても　いい　はなし　するよ\pわしの　ハナシ　ききたい？$"

MauvilleCity_PokemonCenter_1F_Text_GiddyFeelingTheBlues:
	.string "そう‥\nわし　ざんねん‥$"

MauvilleCity_PokemonCenter_1F_Text_AlsoIWasThinking:
	.string "あと　おもったんだけどさ‥$"

MauvilleCity_PokemonCenter_1F_Text_WeShouldChatAgain:
	.string "そのぐらい　かな・・・\pまた　はなし　しようね！\nばいばい！$"

MauvilleCity_PokemonCenter_1F_EventScript_Giddy::
	lock
	faceplayer
	msgbox MauvilleCity_PokemonCenter_1F_Text_HearMyStory, MSGBOX_YESNO
	goto_if_eq VAR_RESULT, YES, MauvilleCity_PokemonCenter_1F_EventScript_TryTellTale
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_DeclineGiddy
	end

MauvilleCity_PokemonCenter_1F_EventScript_TryTellTale::
	special GiddyShouldTellAnotherTale
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_PokemonCenter_1F_EventScript_GiddyTellTale
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_PokemonCenter_1F_EventScript_ToldEnoughTales
	end

MauvilleCity_PokemonCenter_1F_EventScript_TryTellNewTale::
	special GiddyShouldTellAnotherTale
	goto_if_eq VAR_RESULT, TRUE, MauvilleCity_PokemonCenter_1F_EventScript_GiddyStartNewTale
	goto_if_eq VAR_RESULT, FALSE, MauvilleCity_PokemonCenter_1F_EventScript_ToldEnoughTales
	end

MauvilleCity_PokemonCenter_1F_EventScript_GiddyStartNewTale::
	msgbox MauvilleCity_PokemonCenter_1F_Text_AlsoIWasThinking, MSGBOX_DEFAULT
	goto MauvilleCity_PokemonCenter_1F_EventScript_GiddyTellTale
	end

@ Giddy will continue to tell stories regardless of whether yes or no is selected below.
@ Each story there is a 10% chance it will be his last. Otherwise he will stop at 10 stories.
MauvilleCity_PokemonCenter_1F_EventScript_GiddyTellTale::
	special GenerateGiddyLine
	special ShowFieldMessageStringVar4
	waitmessage
	yesnobox 20, 8
	goto_if_eq VAR_RESULT, YES, MauvilleCity_PokemonCenter_1F_EventScript_TryTellNewTale
	goto_if_eq VAR_RESULT, NO, MauvilleCity_PokemonCenter_1F_EventScript_TryTellNewTale
	end

MauvilleCity_PokemonCenter_1F_EventScript_DeclineGiddy::
	msgbox MauvilleCity_PokemonCenter_1F_Text_GiddyFeelingTheBlues, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_EventScript_ToldEnoughTales::
	msgbox MauvilleCity_PokemonCenter_1F_Text_WeShouldChatAgain, MSGBOX_DEFAULT
	release
	end

MauvilleCity_PokemonCenter_1F_Text_WouldYouLikeToHearMySong:
	.string "わし　シンガーソングおやじ\nわしの　うた　きいてくれる？$"

MauvilleCity_PokemonCenter_1F_Text_BardFeelingTheBlues1:
	.string "そう‥‥\nわし　ざんねん‥‥$"

MauvilleCity_PokemonCenter_1F_Text_WishICouldPlaySongForOthers:
	.string "あぁ　いい　うた　だなぁ\nほかの　ひとにも　きかせて　みたいなあ$"

MauvilleCity_PokemonCenter_1F_Text_WouldYouLikeToWriteSomeLyrics:
	.string "どう？　わしの　うた？\pでも　ちょっと　かしが　きにいらない\pだから　きみ　ちょっと　かえてくれる？$"

MauvilleCity_PokemonCenter_1F_Text_BardFeelingTheBlues2:
	.string "そう‥‥\nわし　ざんねん‥‥$"

MauvilleCity_PokemonCenter_1F_Text_LetMeSingItForYou:
	.string "ありがとう！\nじゃあ　うたって　みるぞ！$"

MauvilleCity_PokemonCenter_1F_Text_ThatHowYouWantedSongToGo:
	.string "こんな　かんじで　いいの？$"

MauvilleCity_PokemonCenter_1F_Text_IllSingThisSongForAWhile:
	.string "よし　わかった！\nしばらく　このうたを　うたって　みるよ！$"

MauvilleCity_PokemonCenter_1F_Text_TeachWhatsHipAndHappening:
	.string "わし　ナウイおやじ\nいまどきの　ナウイことば　おしえるよ$"

MauvilleCity_PokemonCenter_1F_Text_IAlreadyTaughtYou:
	.string "でも　きみには　このまえ　おしえたよね\pこんどは　ほかの　ひとに　おしえたいなぁ$"

MauvilleCity_PokemonCenter_1F_Text_IveGotNothingNewToTeach:
	.string "でも　きみ　ことば　たくさん　しってるね\nおしえること　ぜんぜん　ないよ$"

MauvilleCity_PokemonCenter_1F_Text_HaveYouHeardOfWord:
	.string "きみ　{STR_VAR_1}って\nことば　しってる？\pいみ？　それはね‥‥\nおとうさんか　おかあさんに　きいてみて$"
