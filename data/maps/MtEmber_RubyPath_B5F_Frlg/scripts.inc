MtEmber_RubyPath_B5F_Frlg_MapScripts::
	.byte 0

MtEmber_RubyPath_B5F_EventScript_BrailleMessage::
	lockall
	setvar VAR_0x8005, 130
	braillemessage_wait KJ_MtEmber_RubyPath_B5F_Braille1
	braillemessage_wait KJ_MtEmber_RubyPath_B5F_Braille2
	braillemessage_wait KJ_MtEmber_RubyPath_B5F_Braille3
	braillemessage_wait KJ_MtEmber_RubyPath_B5F_Braille4
	braillemessage_wait KJ_MtEmber_RubyPath_B5F_Braille5
	braillemessage_wait KJ_MtEmber_RubyPath_B5F_Braille6
	braillemessage_wait KJ_MtEmber_RubyPath_B5F_Braille7
	braillemsgbox KJ_MtEmber_RubyPath_B5F_Braille8
	releaseall
	end

@ ソウルフレイム: てんじは　日本の　ファイアレッドと　おなじ（日本の　てんじ）
KJ_MtEmber_RubyPath_B5F_Braille1::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x3E, 0x16, 0x08, 0x26, 0x1E, 0x15, 0x10, 0xFF

KJ_MtEmber_RubyPath_B5F_Braille2::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x05, 0x3D, 0x08, 0x21, 0x00, 0x01, 0x0B, 0xFF

KJ_MtEmber_RubyPath_B5F_Braille3::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x2E, 0x38, 0x08, 0x29, 0x05, 0x15, 0x10, 0xFF

KJ_MtEmber_RubyPath_B5F_Braille4::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x05, 0x3D, 0x08, 0x21, 0x00, 0x01, 0x0B, 0xFF

KJ_MtEmber_RubyPath_B5F_Braille5::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x05, 0x25, 0x0B, 0x00, 0x26, 0x1E, 0x15, 0x10, 0xFF

KJ_MtEmber_RubyPath_B5F_Braille6::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x05, 0x3D, 0x08, 0x21, 0x00, 0x01, 0x0B, 0xFF

KJ_MtEmber_RubyPath_B5F_Braille7::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x32, 0x3F, 0x18, 0x00, 0x3E, 0x1F, 0xFF

KJ_MtEmber_RubyPath_B5F_Braille8::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x1D, 0x21, 0x09, 0x18, 0x00, 0x1B, 0x21, 0x07, 0xFF

