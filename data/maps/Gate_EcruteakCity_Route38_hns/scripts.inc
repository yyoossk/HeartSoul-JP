Gate_EcruteakCity_Route38_hns_MapScripts::
	.byte 0

Route38_EventScript_Officer::
	lock
	faceplayer
	msgbox Route38_Text_EcruteakGateOfficer, MSGBOX_DEFAULT
	closemessage
	release
	end

Route38_Text_EcruteakGateOfficer:
	.string "どこから　きたって？\p"
	.string "カントーの　マサラタウン？\p"
	.string "オーキドはかせが\nすんでる　ところだね？\p"
	.string "とおくから　よく\nきたね$"
