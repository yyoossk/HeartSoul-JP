@ 3ちほうばん: ワカバの みなと（ワカバタウンの みなみの もりの こみちの さき）。ジョウト・カントー・ホウエン・ナナシマへの れんらくせん
NewBarkTown_Port_hns_MapScripts::
	.byte 0

NewBarkTown_Port_EventScript_Ferry::
	goto Ferry_EventScript_Wakaba

NewBarkTown_Port_EventScript_Sign::
	msgbox NewBarkTown_Port_Text_Sign, MSGBOX_SIGN
	end

NewBarkTown_Port_Text_Sign:
	.string "ワカバの　みなと\nジョウト・カントー・ホウエン・ナナシマ　いき$"
