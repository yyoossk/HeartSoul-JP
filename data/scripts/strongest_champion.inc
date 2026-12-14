@ 3ちほうばん: ジョウト・カントー・ホウエンの ３つの リーグを せいはしたら「さいきょうの　チャンピオン」
StrongestChampion_EventScript_Check::
	goto_if_set FLAG_STRONGEST_CHAMPION, StrongestChampion_EventScript_End
	goto_if_unset FLAG_IS_CHAMPION, StrongestChampion_EventScript_End
	goto_if_unset FLAG_IS_KANTO_CHAMPION, StrongestChampion_EventScript_End
	goto_if_unset FLAG_HOENN_IS_CHAMPION, StrongestChampion_EventScript_End
	setflag FLAG_STRONGEST_CHAMPION
	playfanfare MUS_OBTAIN_BADGE
	message StrongestChampion_Text_Became
	waitmessage
	waitfanfare
	waitbuttonpress
	closemessage
StrongestChampion_EventScript_End::
	return

StrongestChampion_Text_Became:
	.string "{PLAYER}は　ジョウト　カントー　ホウエン\nみっつの　リーグを　せいは　した！\pすべての　ちほうを　こえた\nさいきょうの　チャンピオンの　たんじょうだ！$"
