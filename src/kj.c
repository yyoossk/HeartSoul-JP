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
    // ナズロック：3ねんごの　ジョウトの　たびは　あたらしく　はじめる（カントーで　つかった　ばしょも　もういちど　つかまえられる）
    memset(gSaveBlock3Ptr->challengeSettings.nuzlockeEncounterFlags, 0, sizeof(gSaveBlock3Ptr->challengeSettings.nuzlockeEncounterFlags));
    FlagClear(FLAG_END_NUZLOCKE);  // ジョウトの　たびは　あたらしい　ナズロック
    FlagSet(FLAG_START_NUZLOCKE);
    FlagSet(FLAG_KJ_JOHTO_STARTED);
}
// 1しゅうめの　カントー（ジョウトへ　いく　まえ）は　ファイアレッドと　おなじに　する
bool32 KJ_IsFirstKanto(void)
{
    return !FlagGet(FLAG_KJ_JOHTO_STARTED);
}

// セキエイこうげんの　そと（ファイアレッドの　でんどういりの　あと）で　エンディング：1しゅうめは　日本版ファイアレッドの　もの
void CB2_StartCreditsSequenceFrlg(void);
void CB2_StartCreditsSequence(void);
void KJ_StartCredits(void)
{
    if (KJ_IsFirstKanto())
        CB2_StartCreditsSequenceFrlg();
    else
        CB2_StartCreditsSequence();
}

bool32 KJ_UseKantoDex(void)
{
    return !FlagGet(FLAG_KJ_JOHTO_STARTED) || !FlagGet(FLAG_DELIVERED_EGG);
}

// ラジオとうの　ロケットだんの　でんわ（ウツギはかせ）を　おこす　じょうけん：
// チョウジジムに　かって　ジョウトの　バッジが　7こ　いじょう。
// VAR_NUM_BADGES は　カントーの　バッジや　ふねで　かわって　しまうので　つかわない
// （まえの　バージョンで　でんわが　こなかった　セーブデータも　これで　すすめる）
void KJ_CheckElmRocketCall(void)
{
    u32 i, n = 0;

    if (VarGet(VAR_TRIGGER_ELM_ROCKET_CALL) != 0 || !FlagGet(FLAG_DEFEATED_MAHOGANY_TOWN_GYM))
        return;
    for (i = 0; i < 8; i++)
    {
        if (FlagGet(FLAG_BADGE01_GET + i))
            n++;
    }
    if (n >= 7)
        VarSet(VAR_TRIGGER_ELM_ROCKET_CALL, 1);
}
#else
void KJ_CheckElmRocketCall(void) {}
void KJ_StartJohto(void) {}
// セキエイこうげんの　そと（ファイアレッドの　でんどういりの　あと）で　エンディング：1しゅうめは　日本版ファイアレッドの　もの
void CB2_StartCreditsSequenceFrlg(void);
void CB2_StartCreditsSequence(void);
void KJ_StartCredits(void)
{
    if (KJ_IsFirstKanto())
        CB2_StartCreditsSequenceFrlg();
    else
        CB2_StartCreditsSequence();
}

bool32 KJ_UseKantoDex(void) { return FALSE; }
bool32 KJ_IsFirstKanto(void) { return FALSE; }
#endif
