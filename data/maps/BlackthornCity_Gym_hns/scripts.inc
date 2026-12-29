BlackthornCity_Gym_hns_MapScripts::
	map_script MAP_SCRIPT_ON_LOAD, BlackthornGym_OnLoad
	.byte 0

BlackthornGym_OnLoad::
	call_if_eq VAR_BLACKTHORN_GYM_STATE, 1, BlackthornGym_MapScript_Var1
	call_if_eq VAR_BLACKTHORN_GYM_STATE, 2, BlackthornGym_MapScript_Var2
	call_if_eq VAR_BLACKTHORN_GYM_STATE, 3, BlackthornGym_MapScript_Var3
	call_if_eq VAR_BLACKTHORN_GYM_STATE, 4, BlackthornGym_MapScript_Var4
	end

BlackthornGym_MapScript_Var1::
	call BlackthornGym_MapScript_BuildBridge1
	end

BlackthornGym_MapScript_Var2::
	call BlackthornGym_MapScript_BuildBridge1
	call BlackthornGym_MapScript_BuildBridge2
	end

BlackthornGym_MapScript_Var3::
	call BlackthornGym_MapScript_BuildBridge1
	call BlackthornGym_MapScript_BuildBridge2
	call BlackthornGym_MapScript_BuildBridge3
	end

BlackthornGym_MapScript_Var4::
	call BlackthornGym_MapScript_BuildBridge1
	call BlackthornGym_MapScript_BuildBridge2
	call BlackthornGym_MapScript_BuildBridge3
	call BlackthornGym_MapScript_BuildBridge4
	end

BlackthornGym_TriggerBridge1::
	call BlackthornGym_MapScript_BuildBridge1
	playse SE_BANG
	special DrawWholeMapView
	setvar VAR_BLACKTHORN_GYM_STATE, 1
	end

BlackthornGym_MapScript_BuildBridge1::
	setmetatile 19, 47, 0x35A, FALSE
	setmetatile 19, 48, 0x35A, FALSE
	setmetatile 19, 49, 0x35A, FALSE
	setmetatile 19, 50, 0x35A, FALSE
	setmetatile 19, 51, 0x35A, FALSE
	setmetatile 19, 52, 0x35A, FALSE
	setmetatile 19, 53, 0x35A, FALSE
	setmetatile 19, 54, 0x35A, FALSE
	setmetatile 20, 47, 0x35A, FALSE
	setmetatile 20, 48, 0x35A, FALSE
	setmetatile 20, 49, 0x35A, FALSE
	setmetatile 20, 50, 0x35A, FALSE
	setmetatile 20, 51, 0x35A, FALSE
	setmetatile 20, 52, 0x35A, FALSE
	setmetatile 20, 53, 0x35A, FALSE
	setmetatile 20, 54, 0x35A, FALSE
	setmetatile 21, 47, 0x35A, FALSE
	setmetatile 21, 48, 0x35A, FALSE
	setmetatile 21, 49, 0x35A, FALSE
	setmetatile 21, 50, 0x35A, FALSE
	setmetatile 21, 51, 0x35A, FALSE
	setmetatile 21, 52, 0x35A, FALSE
	setmetatile 21, 53, 0x35A, FALSE
	setmetatile 21, 54, 0x35A, FALSE
	return

BlackthornGym_TriggerBridge2::
	call BlackthornGym_MapScript_BuildBridge2
	playse SE_BANG
	special DrawWholeMapView
	setvar VAR_BLACKTHORN_GYM_STATE, 2
	end

BlackthornGym_MapScript_BuildBridge2::
	setmetatile 17, 35, 0x35A, FALSE
	setmetatile 17, 36, 0x35A, FALSE
	setmetatile 17, 37, 0x35A, FALSE
	setmetatile 17, 38, 0x35A, FALSE
	setmetatile 17, 39, 0x35A, FALSE
	setmetatile 17, 40, 0x35A, FALSE
	setmetatile 18, 35, 0x35A, FALSE
	setmetatile 18, 36, 0x35A, FALSE
	setmetatile 18, 37, 0x35A, FALSE
	setmetatile 18, 38, 0x35A, FALSE
	setmetatile 18, 39, 0x35A, FALSE
	setmetatile 18, 40, 0x35A, FALSE
	setmetatile 19, 35, 0x35A, FALSE
	setmetatile 19, 36, 0x35A, FALSE
	setmetatile 19, 37, 0x35A, FALSE
	setmetatile 19, 38, 0x35A, FALSE
	setmetatile 19, 39, 0x35A, FALSE
	setmetatile 19, 40, 0x35A, FALSE
	setmetatile 20, 32, 0x359, FALSE
	setmetatile 21, 32, 0x359, FALSE
	setmetatile 22, 32, 0x359, FALSE
	setmetatile 20, 35, 0x361, TRUE
	setmetatile 21, 35, 0x361, TRUE
	setmetatile 22, 35, 0x361, TRUE
	setmetatile 20, 33, 0x35A, FALSE
	setmetatile 20, 34, 0x35A, FALSE
	setmetatile 21, 33, 0x35A, FALSE
	setmetatile 21, 34, 0x35A, FALSE
	setmetatile 22, 33, 0x35A, FALSE
	setmetatile 22, 34, 0x35A, FALSE
	return

BlackthornGym_TriggerBridge3::
	call BlackthornGym_MapScript_BuildBridge3
	playse SE_BANG
	special DrawWholeMapView
	setvar VAR_BLACKTHORN_GYM_STATE, 3
	end

BlackthornGym_MapScript_BuildBridge3::
	setmetatile 17, 26, 0x359, FALSE
	setmetatile 18, 26, 0x359, FALSE
	setmetatile 19, 26, 0x359, FALSE
	setmetatile 20, 26, 0x359, FALSE
	setmetatile 21, 26, 0x359, FALSE
	setmetatile 22, 26, 0x359, FALSE
	setmetatile 23, 26, 0x359, FALSE

	setmetatile 17, 29, 0x361, TRUE
	setmetatile 18, 29, 0x361, TRUE
	setmetatile 19, 29, 0x361, TRUE
	setmetatile 20, 29, 0x361, TRUE
	setmetatile 21, 29, 0x361, TRUE
	setmetatile 22, 29, 0x361, TRUE
	setmetatile 23, 29, 0x361, TRUE

	setmetatile 17, 27, 0x35A, FALSE
	setmetatile 17, 28, 0x35A, FALSE
	setmetatile 18, 27, 0x35A, FALSE
	setmetatile 18, 28, 0x35A, FALSE
	setmetatile 19, 27, 0x35A, FALSE
	setmetatile 19, 28, 0x35A, FALSE
	setmetatile 20, 27, 0x35A, FALSE
	setmetatile 20, 28, 0x35A, FALSE
	setmetatile 21, 27, 0x35A, FALSE
	setmetatile 21, 28, 0x35A, FALSE
	setmetatile 22, 27, 0x35A, FALSE
	setmetatile 22, 28, 0x35A, FALSE
	setmetatile 23, 27, 0x35A, FALSE
	setmetatile 23, 28, 0x35A, FALSE
	return	

BlackthornGym_TriggerBridge4::
	call BlackthornGym_MapScript_BuildBridge4
	playse SE_BANG
	special DrawWholeMapView
	setvar VAR_BLACKTHORN_GYM_STATE, 4
	end

BlackthornGym_MapScript_BuildBridge4::
	setmetatile 19, 11, 0x35A, FALSE
	setmetatile 19, 12, 0x35A, FALSE
	setmetatile 19, 13, 0x35A, FALSE
	setmetatile 19, 14, 0x35A, FALSE
	setmetatile 19, 15, 0x35A, FALSE
	setmetatile 20, 11, 0x35A, FALSE
	setmetatile 20, 12, 0x35A, FALSE
	setmetatile 20, 13, 0x35A, FALSE
	setmetatile 20, 14, 0x35A, FALSE
	setmetatile 20, 15, 0x35A, FALSE
	setmetatile 21, 11, 0x35A, FALSE
	setmetatile 21, 12, 0x35A, FALSE
	setmetatile 21, 13, 0x35A, FALSE
	setmetatile 21, 14, 0x35A, FALSE
	setmetatile 21, 15, 0x35A, FALSE
	return


BlackthornGym_EventScript_Cody::
	trainerbattle_single TRAINER_CODY_HNS, BlackthornGym_Text_CooltrainermCodySeenText, BlackthornGym_Text_CooltrainermCodyBeatenText
	msgbox BlackthornGym_Text_CooltrainermCodyAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornGym_EventScript_Fran::
	trainerbattle_single TRAINER_FRAN_HNS, BlackthornGym_Text_CooltrainerfFranSeenText, BlackthornGym_Text_CooltrainerfFranBeatenText
	msgbox BlackthornGym_Text_CooltrainerfFranAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornGym_EventScript_Paul::
	trainerbattle_single TRAINER_PAUL_HNS, BlackthornGym_Text_CooltrainermPaulSeenText, BlackthornGym_Text_CooltrainermPaulBeatenText
	msgbox BlackthornGym_Text_CooltrainermPaulAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornGym_EventScript_Mike::
	trainerbattle_single TRAINER_MIKE_HNS, BlackthornGym_Text_CooltrainermMikeSeenText, BlackthornGym_Text_CooltrainermMikeBeatenText
	msgbox BlackthornGym_Text_CooltrainermMikeAfterBattleText, MSGBOX_AUTOCLOSE
	end

BlackthornGym_EventScript_Lola::
	trainerbattle_single TRAINER_LOLA_HNS, BlackthornGym_Text_CooltrainerfLolaSeenText, BlackthornGym_Text_CooltrainerfLolaBeatenText
	msgbox BlackthornGym_Text_CooltrainerfLolaAfterBattleText, MSGBOX_AUTOCLOSE
	end


BlackthornGym_EventScript_Clair::
	lock
	faceplayer
	goto_if_set FLAG_IS_CHAMPION, BlackthornGym_EventScript_ClairAfterLeague
	@ りゅうのあなで　バッジを　もらって　いれば　（あなをほる　などで　でても）　もう　たたかわない
	goto_if_set FLAG_BADGE08_GET, BlackthornGym_EventScript_Clair_Defeated
	goto_if_set FLAG_DEFEATED_BLACKTHORN_GYM, BlackthornGym_EventScript_ClairDuringChallenge
	msgbox BlackthornGym_Text_ClairIntroText, MSGBOX_DEFAULT
	trainerbattle_no_intro TRAINER_CLAIR_1_HNS, BlackthornGym_Text_ClairWinText
	msgbox BlackthornGym_Text_ClairText_GoToDragonsDen, MSGBOX_DEFAULT
	setflag FLAG_DEFEATED_BLACKTHORN_GYM
	setvar VAR_0x8008, 8
	call Common_EventScript_SetGymTrainers_hns
	setvar VAR_BLACKTHORN_CITY_STATE, 2
	closemessage
	release
	end

BlackthornGym_EventScript_ClairDuringChallenge::
	msgbox BlackthornGym_Text_ClairText_TooMuchToExpect, MSGBOX_DEFAULT
	closemessage
	release
	end

BlackthornGym_EventScript_Clair_Defeated::
	msgbox BlackthornGym_Text_ClairText_League, MSGBOX_DEFAULT
	closemessage
	release
	end

BlackthornGym_EventScript_ClairAfterLeague::
	msgbox BlackthornGym_Text_ClairAfterLeague, MSGBOX_DEFAULT
	closemessage
	release
	end

BlackthornGym_Text_ClairIntroText:
	.string "わたしは　イブキ\pせかい　いちの\nドラゴンつかいよ\pポケモンリーグの　してんのうとも\nわたりあえる　じつりょくが\lあるわ\pそれでも　わたしに\nいどむ　つもり？\p‥いいわ　やりましょう！\pジムリーダー　として\nどんな　あいてにも　ぜんりょくで\lいくわよ！$"

BlackthornGym_Text_ClairWinText:
	.string "まけた？\pしんじられない‥　なにかの\nまちがいよ‥$"

BlackthornGym_Text_ClairText_GoToDragonsDen:
	.string "みとめないわ\p"
	.string "まけたけど‥　たとえ\nカントーの　チャンピオン\lでも　わたしは　まだ\lあなたを　みとめない\p"
	.string "そうだ　ドラゴンつかいの\nしれんを　うけなさい\p"
	.string "この　ジムの　うらに\nりゅうのあなと　いう\lばしょが　あるわ\p"
	.string "その　まんなかに　ちいさな\nほこらが　あるから\lそこへ　いきなさい\p"
	.string "あまい　かんがえを　すてたと\nしめせたら　バッジに　ふさわしい\lトレーナーと　みとめて\lあげるわ！$"

BlackthornGym_Text_ClairText_TooMuchToExpect:
	.string "どうしたの？\pあなたには\nむりな　ちゅうもん　かしら？$"

BlackthornGym_Text_ClairText_YouKeptMeWaiting:
	.string "またせたわね！\pほら！　これを\nうけとりなさい！$"

BlackthornGym_Text_ClairText_DescribeTM:
	.string "それは　ドラゴンクロー\pどんな　わざかは\nわかるでしょ$"

BlackthornGym_Text_ClairText_League:
	.string "どうしたの？\pポケモンリーグへ\nいくんでしょ？\pばしょを　しらないの？\pここから　ワカバタウンへ\nいって\pそこから　ひがしへ　なみのり\nするの　みちは　とても\lけわしいわ\pポケモンリーグで　まけたら\nしょうちしないわよ！\pわたしが　あなたに　まけた\nことが　もっと　くやしく\lなるじゃない！\pぜんりょくで　いきなさい$"

BlackthornGym_Text_ClairAfterLeague:
	.string "やったのね？\pもう　ジョウトの\nチャンピオンね$"

BlackthornGym_Text_ClairRematchText:
	.string "やったのね？\pもう　ジョウトの\nチャンピオンね\pつよさは　しょうめい　したけど\nもう　いちど　わたしに\lかてるかしら？\pドラゴンつかい　として\nてかげんは　しないわ\pこんどこそ\pもう　いちど\nしょうぶ　する？$"

BlackthornGym_Text_ClairRematchDefeatText:
	.string "まけた？\pまた？\pしんじられない‥　なにかの\nまちがいよ‥$"

BlackthornGym_Text_CooltrainermCodySeenText:
	.string "やっと　ドラゴンタイプを\nつかう　ことを　ゆるされた！$"

BlackthornGym_Text_CooltrainermCodyBeatenText:
	.string "くそっ！　カイリューさえ\nいれば！$"

BlackthornGym_Text_CooltrainermCodyAfterBattleText:
	.string "ドラゴンつかいの　いちぞくは\nちょうろうの　ゆるしが　あって\lはじめて　ドラゴンポケモンを\lつかえるんだ$"

BlackthornGym_Text_CooltrainerfFranSeenText:
	.string "なまえも　しらない　トレーナーを\nとおす　わけには　いかない！\pイブキさまが　かんかんに\nなっちゃう！$"

BlackthornGym_Text_CooltrainerfFranBeatenText:
	.string "ああ‥　まけちゃった‥$"

BlackthornGym_Text_CooltrainerfFranAfterBattleText:
	.string "どうしよう‥　イブキさまに\nおこられる‥$"

BlackthornGym_Text_CooltrainermPaulSeenText:
	.string "ドラゴンと　たたかうのは\nはじめてか？\pどれほど　つよいか\nみせて　やる！$"

BlackthornGym_Text_CooltrainermPaulBeatenText:
	.string "おれの　ドラゴンが\nまけた？$"

BlackthornGym_Text_CooltrainermPaulAfterBattleText:
	.string "きみが　カントーの\nチャンピオン！？\p"
	.string "どうりで　つよい\nわけだ！$"

BlackthornGym_Text_CooltrainermMikeSeenText:
	.string "おれが　まける　かくりつ？\n1パーセントも　ないね！$"

BlackthornGym_Text_CooltrainermMikeBeatenText:
	.string "おかしいな$"

BlackthornGym_Text_CooltrainermMikeAfterBattleText:
	.string "じぶんの　よわさが\nわかったよ\pおしえて　くれて\nありがとう！$"

BlackthornGym_Text_CooltrainerfLolaSeenText:
	.string "ドラゴンは　せいなる\nポケモン\pいのちの　ちからに\nみちあふれて　いる\pほんきで　なければ\nかてないわよ$"

BlackthornGym_Text_CooltrainerfLolaBeatenText:
	.string "おみごと！$"

BlackthornGym_Text_CooltrainerfLolaAfterBattleText:
	.string "ドラゴンは　ドラゴンタイプの\nわざに　よわいのよ$"

BlackthornGym_EventScript_GymGuy::
	lock
	faceplayer
	goto_if_set FLAG_DEFEATED_BLACKTHORN_GYM, BlackthornGym_EventScript_GymGuy2
	msgbox BlackthornGym_Text_GuideText, MSGBOX_DEFAULT
	closemessage
	release
	end
	
BlackthornGym_EventScript_GymGuy2::
	goto_if_set FLAG_BADGE08_GET, BlackthornGym_EventScript_GymGuy3
	msgbox BlackthornGym_Text_GuideGotoDragonsDen, MSGBOX_DEFAULT
	release
	end

BlackthornGym_EventScript_GymGuy3::
	msgbox BlackthornGym_Text_GuideWinText, MSGBOX_DEFAULT
	release
	end	

BlackthornGym_Text_GuideText:
	.string "よう！　みらいの　チャンピオン！\pながい　たび　だったが\nもうすこしだ！　まかせとけ！\pイブキは　ドラゴンマスターの\nワタルを　したって　いるが\lうみの　ドラゴンで　チームを\lくんで　じぶんらしさを\lだして　いる\pドラゴンは　こおりタイプの\nわざに　よわいが　かつには\lドラゴンか　フェアリーの\lわざも　ほしいところだ\pがんばれよ！$"

BlackthornGym_Text_GuideGotoDragonsDen:
	.string "イブキに　かつとは\nすごいぞ！\pでも　ちょっと\nまけずぎらい　だからな\pバッジが　ほしけりゃ\nりゅうのあなへ　いく\lしか　ないみたいだな！$"

BlackthornGym_Text_GuideWinText:
	.string "イブキに　かつとは\nすごいぞ！\pのこるは　ポケモンリーグへの\nちょうせん　だけだ\pチャンピオンへの　みちを\nすすんでるぞ！$"


BlackthornGym_EventScript_Statue::
	lock
	goto_if_set FLAG_BADGE08_GET, BlackthornGym_EventScript_Statue2
	msgbox BlackthornGym_Text_GymStatue, MSGBOX_DEFAULT
	closemessage
	release
	end

BlackthornGym_EventScript_Statue2::
	msgbox BlackthornGym_Text_GymStatueCertified, MSGBOX_DEFAULT
	closemessage
	release
	end

BlackthornGym_Text_GymStatue:
	.string "フスベシティ　ポケモンジム$"

BlackthornGym_Text_GymStatueCertified:
	.string "フスベシティ　ポケモンジム\pイブキ　にんてい　トレーナー\n{PLAYER}$"
