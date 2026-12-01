EventScript_MomGiftCall_Item::
	lockall
	pokenavcall Mom_Text_GiftCall_Item
	waitmessage
	delay 30
	clearflag FLAG_MOM_HAS_GIFT
	releaseall
	end

EventScript_MomGiftCall_Berry::
	lockall
	pokenavcall Mom_Text_GiftCall_Berry
	waitmessage
	delay 30
	clearflag FLAG_MOM_HAS_GIFT
	releaseall
	end

EventScript_MomGiftCall_Decoration::
	lockall
	pokenavcall Mom_Text_GiftCall_Decoration
	waitmessage
	delay 30
	clearflag FLAG_MOM_HAS_GIFT
	releaseall
	end

Mom_Text_GiftCall_Item:
	.string "ヒビキのママ『もしもし\n{PLAYER}くん　げんき？\p"
	.string "{PLAYER}くんの　ちょきんで\nいいもの　かっちゃった！\p"
	.string "パソコンに　おくっておいたわ\nがんばってね！$"

Mom_Text_GiftCall_Berry:
	.string "ヒビキのママ『もしもし\n{PLAYER}くん　げんき？\p"
	.string "おみせで　いい　きのみを\nみつけたの！\p"
	.string "パソコンに　おくっておいたわ\nがんばってね！$"

Mom_Text_GiftCall_Decoration:
	.string "ヒビキのママ『もしもし\n{PLAYER}くん　げんき？\p"
	.string "{PLAYER}くんが　つかってる\nへやに　かわいい\lにんぎょうを　かったわよ！\p"
	.string "かえったら　もようがえを\nみてね　がんばってね！$"
