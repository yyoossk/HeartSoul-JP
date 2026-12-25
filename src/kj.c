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
    // ソウルフレイム: カントー編で　いった　まちの　フラグ（ファイアレッドの　そらを　とぶ　フラグと　おなじ）を　けす。
    // のこって　いると、ふねで　カントーに　つく　まえや　チャンピオンロードを　ぬける　まえに　そらを　とんで
    // カントーや　セキエイこうげんへ　いけて　しまい、イベントの　じゅんばんが　くるう
    {
        static const u16 sKantoVisitedFlags[] = {
            FLAG_VISITED_PALLET_TOWN, FLAG_VISITED_VIRIDIAN_CITY, FLAG_VISITED_PEWTER_CITY, FLAG_VISITED_CERULEAN_CITY,
            FLAG_VISITED_LAVENDER_TOWN, FLAG_VISITED_VERMILION_CITY, FLAG_VISITED_CELADON_CITY, FLAG_VISITED_FUCHSIA_CITY,
            FLAG_VISITED_CINNABAR_ISLAND, FLAG_VISITED_SAFFRON_CITY, FLAG_VISITED_INDIGO_PLATEAU,
            FLAG_VISITED_ROUTE4, FLAG_VISITED_ROUTE10,
        };
        u32 i;
        for (i = 0; i < ARRAY_COUNT(sKantoVisitedFlags); i++)
            FlagClear(sKantoVisitedFlags[i]);
    }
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

// ソウルフレイム: ウツギはかせに　あずかった　たまごから　かえった　ポケモンを　てもちに　つれて　いるか。
// ランダム（たまごの　ポケモン）を　オンに　すると　トゲピーでは　なく　べつの　ポケモンが　かえるので、
// かえる　ときと　おなじ　けいさんで　かわりの　ポケモンを　だして、その　しんかけいも　みる
// （まえは　トゲピー・トゲチック・トゲキッスしか　みず、ほうこくしても「たまごは　どうかな？」の　ままだった）
#include "pokemon.h"
#include "randomizer.h"
#include "constants/species.h"

static bool32 KJ_IsInEvoLine(u16 base, u16 species, u32 depth)
{
    const struct Evolution *evo;
    u32 i;

    if (base == species)
        return TRUE;
    if (depth == 0 || base == SPECIES_NONE)
        return FALSE;
    evo = GetSpeciesEvolutions(base);
    if (evo == NULL)
        return FALSE;
    for (i = 0; evo[i].method != EVOLUTIONS_END; i++)
    {
        if (KJ_IsInEvoLine(evo[i].targetSpecies, species, depth - 1))
            return TRUE;
    }
    return FALSE;
}

void KJ_CheckElmEggHatched(void)
{
    u32 i;
    u16 hatched = SPECIES_TOGEPI;

#if RANDOMIZER_AVAILABLE == TRUE
    if (RandomizerFeatureEnabled(RANDOMIZE_EGG_MON))
        hatched = RandomizeMon(RANDOMIZER_REASON_EGG, GetRandomizerOption(RANDOMIZER_OPTION_SPECIES_MODE), GetRandomizerSeed() ^ SPECIES_TOGEPI, SPECIES_TOGEPI);
#endif
    gSpecialVar_Result = FALSE;
    for (i = 0; i < PARTY_SIZE; i++)
    {
        u16 species = GetMonData(&gPlayerParty[i], MON_DATA_SPECIES_OR_EGG);
        if (species == SPECIES_NONE || species == SPECIES_EGG)
            continue;
        if (KJ_IsInEvoLine(SPECIES_TOGEPI, species, 2) || KJ_IsInEvoLine(hatched, species, 2))
        {
            gSpecialVar_Result = TRUE;
            return;
        }
    }
}
