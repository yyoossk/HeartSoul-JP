// カントー＆ジョウト（カントーから ジョウトへ）
#include "global.h"
#include "event_data.h"
#include "constants/flags.h"
#include "constants/vars.h"

#if IS_HNS
// ジョウト編の はじまり: カントー編で ジョウトの変数と共用していた変数を 0 に戻す
void KJ_StartJohto(void)
{
#define X(v) VarSet(v, 0);
    KJ_SHARED_VARS_LIST
#undef X
    FlagSet(FLAG_KJ_JOHTO_STARTED);
}
// 1しゅうめの　カントー（ジョウトへ　いく　まえ）は　ファイアレッドと　おなじに　する
bool32 KJ_IsFirstKanto(void)
{
    return !FlagGet(FLAG_KJ_JOHTO_STARTED);
}

bool32 KJ_UseKantoDex(void)
{
    return !FlagGet(FLAG_KJ_JOHTO_STARTED) || !FlagGet(FLAG_DELIVERED_EGG);
}
#else
void KJ_StartJohto(void) {}
bool32 KJ_UseKantoDex(void) { return FALSE; }
bool32 KJ_IsFirstKanto(void) { return FALSE; }
#endif
