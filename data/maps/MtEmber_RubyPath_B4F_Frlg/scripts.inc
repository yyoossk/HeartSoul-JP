MtEmber_RubyPath_B4F_Frlg_MapScripts::
	.byte 0

MtEmber_RubyPath_B4F_EventScript_BrailleABC::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BrailleABC
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleGHI::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BrailleGHI
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleMNO::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BrailleMNO
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleTUV::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BrailleTUV
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleDEF::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BrailleDEF
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleJKL::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BrailleJKL
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BraillePQRS::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BraillePQRS
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleWXYZ::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BrailleWXYZ
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BraillePeriod::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BraillePeriod
	releaseall
	end

MtEmber_RubyPath_B4F_EventScript_BrailleComma::
	lockall
	braillemsgbox KJ_MtEmber_RubyPath_B4F_BrailleComma
	releaseall
	end

@ ソウルフレイム: てんじは　日本の　ファイアレッドと　おなじ（日本の　てんじ）
KJ_MtEmber_RubyPath_B4F_BrailleABC::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x01, 0x05, 0x03, 0x07, 0x06, 0xFF

KJ_MtEmber_RubyPath_B4F_BrailleGHI::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x21, 0x25, 0x23, 0x27, 0x26, 0xFF

KJ_MtEmber_RubyPath_B4F_BrailleMNO::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x29, 0x2D, 0x2B, 0x2F, 0x2E, 0xFF

KJ_MtEmber_RubyPath_B4F_BrailleTUV::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x19, 0x1D, 0x1B, 0x1F, 0x1E, 0xFF

KJ_MtEmber_RubyPath_B4F_BrailleDEF::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x11, 0x15, 0x13, 0x17, 0x16, 0xFF

KJ_MtEmber_RubyPath_B4F_BrailleJKL::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x31, 0x35, 0x33, 0x37, 0x36, 0xFF

KJ_MtEmber_RubyPath_B4F_BraillePQRS::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x39, 0x3D, 0x3B, 0x3F, 0x3E, 0xFF

KJ_MtEmber_RubyPath_B4F_BrailleWXYZ::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x09, 0x0D, 0x0B, 0x0F, 0x0E, 0xFF

KJ_MtEmber_RubyPath_B4F_BraillePeriod::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x12, 0x32, 0x1A, 0xFF

KJ_MtEmber_RubyPath_B4F_BrailleComma::
	brailleformat 3, 0, 25, 19, 6, 3
	.byte 0x10, 0x18, 0x38, 0xFF

