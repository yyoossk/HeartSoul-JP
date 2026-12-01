LavenderTown_SoulHouse_hns_MapScripts::
	.byte 0

LavenderTownSoulHouse_EventScript_MrFuji::
	msgbox MrFuji_Text_Main, MSGBOX_NPC
	end
LavenderTownSoulHouse_EventScript_Lass::
	msgbox SoulHouse_Text_Lass, MSGBOX_NPC
	end
LavenderTownSoulHouse_EventScript_Teacher::
	msgbox SoulHouse_Text_Teacher, MSGBOX_NPC
	end
LavenderTownSoulHouse_EventScript_Granny::
	msgbox SoulHouse_Text_Granny, MSGBOX_NPC
	end

MrFuji_Text_Main:
	.string "フジ『おお　{PLAYER}くん\nひさしぶりじゃな\p"
	.string "3ねんまえ　ポケモンタワーで\nわしを　たすけて　くれた\lことは　わすれんよ\p"
	.string "ふむ‥　いまも　ポケモンを\nやさしく　あいじょうを\lこめて　そだてて　いる\lようじゃな\p"
	.string "ここには　ポケモンを\nあいする　ひとが　なくなった\lポケモンを　とむらいに\lくるのじゃ\p"
	.string "なくなった　ポケモンの\nたましいを　なぐさめて\lあげて　おくれ\p"
	.string "きっと　よろこぶ\nじゃろう$"

SoulHouse_Text_Teacher:
	.string "ここには　ほかにも\nポケモンの　おはかが\lあると　おもうわ\pフジさん　しか　はいれない\nへやが　たくさん　あるのよ$"

SoulHouse_Text_Lass:
	.string "ママと　ポケモンの\nおはかまいりに　きたの‥$"

SoulHouse_Text_Granny:
	.string "いっしょに　くらした\nポケモンたち‥\pまごの　ように\nかわいがって　いたよ‥$"
