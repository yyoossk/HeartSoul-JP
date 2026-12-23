@ 3ちほうばん: ミシロの みなと（ジョウト・カントー・ナナシマへの ふね）
LittlerootTown_Port_MapScripts::
	.byte 0

LittlerootTown_Port_EventScript_Ferry::
.if IS_HNS
	goto Ferry_EventScript_Littleroot
.endif
	end

LittlerootTown_Port_EventScript_Sign::
	msgbox LittlerootTown_Port_Text_Sign, MSGBOX_SIGN
	end

LittlerootTown_Port_Text_Sign:
	.string "ミシロの　みなと\nジョウト・カントー・ナナシマ　いき$"
