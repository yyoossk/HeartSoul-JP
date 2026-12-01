#include "global.h"
#include "hns_outbreak.h"
#include "event_data.h"
#include "overworld.h"
#include "random.h"
#include "region_map.h"
#include "script.h"
#include "string_util.h"
#include "constants/maps.h"
#include "constants/species.h"
#include "constants/region_map_sections.h"

#if IS_HNS
// HnS JP: たいりょうはっせい（まいにち どこかで おこる）
struct HnsOutbreak
{
    u16 species;
    u16 map;      // MAP_xxx
    u8 level;
    u8 minBadges;
    bool8 postGame;
};

static const struct HnsOutbreak sHnsOutbreaks[] =
{
    { SPECIES_SUNKERN,   MAP_ROUTE32_HNS,                 6, 0, FALSE },
    { SPECIES_DUNSPARCE, MAP_DARK_CAVE_SOUTH_SIDE_HNS,    4, 1, FALSE },
    { SPECIES_DITTO,     MAP_ROUTE34_HNS,                13, 2, FALSE },
    { SPECIES_YANMA,     MAP_ROUTE35_HNS,                14, 2, FALSE },
    { SPECIES_SNUBBULL,  MAP_ROUTE38_HNS,                18, 3, FALSE },
    { SPECIES_MARILL,    MAP_MT_MORTAR_1F_SOUTH_HNS,     18, 4, FALSE },
    { SPECIES_PHANPY,    MAP_ROUTE45_HNS,                30, 7, FALSE },
    { SPECIES_CHANSEY,   MAP_ROUTE13_HNS,                45, 8, TRUE  },
};

#define OUTBREAK_PROBABILITY 40

static u32 CountBadges(void)
{
    u32 i, n = 0;
    for (i = FLAG_BADGE01_GET; i < FLAG_BADGE01_GET + 8; i++)
        if (FlagGet(i))
            n++;
    return n;
}

static void StartHnsOutbreak(void)
{
    u8 eligible[ARRAY_COUNT(sHnsOutbreaks)];
    u32 i, n = 0, badges = CountBadges();
    const struct HnsOutbreak *o;

    if (!FlagGet(FLAG_SYS_POKEDEX_GET))
        return;
    for (i = 0; i < ARRAY_COUNT(sHnsOutbreaks); i++)
    {
        if (sHnsOutbreaks[i].minBadges > badges)
            continue;
        if (sHnsOutbreaks[i].postGame && !FlagGet(FLAG_SYS_GAME_CLEAR))
            continue;
        eligible[n++] = i;
    }
    if (n == 0)
        return;

    o = &sHnsOutbreaks[eligible[Random() % n]];
    gSaveBlock1Ptr->outbreakPokemonSpecies = o->species;
    gSaveBlock1Ptr->outbreakLocationMapGroup = o->map >> 8;
    gSaveBlock1Ptr->outbreakLocationMapNum = o->map & 0xFF;
    gSaveBlock1Ptr->outbreakPokemonLevel = o->level;
    for (i = 0; i < MAX_MON_MOVES; i++)
        gSaveBlock1Ptr->outbreakPokemonMoves[i] = MOVE_NONE; // わざは レベルどおり
    gSaveBlock1Ptr->outbreakPokemonProbability = OUTBREAK_PROBABILITY;
    gSaveBlock1Ptr->outbreakDaysLeft = 1;
    FlagClear(FLAG_OUTBREAK_ANNOUNCED);
}

// TryEndMassOutbreak (tv.c) が さきに ふるい ものを おわらせる
void HnsOutbreak_UpdatePerDay(u16 days)
{
    if (gSaveBlock1Ptr->outbreakPokemonSpecies == SPECIES_NONE)
        StartHnsOutbreak();
}

bool32 HnsOutbreak_GetActive(u16 *species, u16 *mapSec)
{
    if (gSaveBlock1Ptr->outbreakPokemonSpecies == SPECIES_NONE)
        return FALSE;
    if (species != NULL)
        *species = gSaveBlock1Ptr->outbreakPokemonSpecies;
    if (mapSec != NULL)
        *mapSec = Overworld_GetMapHeaderByGroupAndId(gSaveBlock1Ptr->outbreakLocationMapGroup,
                                                     gSaveBlock1Ptr->outbreakLocationMapNum)->regionMapSectionId;
    return TRUE;
}

extern const u8 EventScript_OutbreakCall[];
bool8 HnsOutbreak_TryTriggerCall(void)
{
    u8 mapType = gMapHeader.mapType;
    u16 species, mapSec;

    if (FlagGet(FLAG_OUTBREAK_ANNOUNCED))
        return FALSE;
#ifdef FLAG_KJ_JOHTO_STARTED
    // カントー＆ジョウト: ジョウトの たいりょうはっせいの でんわは ジョウト編から
    if (!FlagGet(FLAG_KJ_JOHTO_STARTED))
        return FALSE;
#endif
    if (!HnsOutbreak_GetActive(&species, &mapSec))
        return FALSE;
    if (!FlagGet(FLAG_HAS_MATCH_CALL))
        return FALSE;
    if (gSaveBlock3Ptr->challengeSettings.disableMatchCall)
        return FALSE;
    if (mapType != MAP_TYPE_ROUTE && mapType != MAP_TYPE_OCEAN_ROUTE
     && mapType != MAP_TYPE_CITY && mapType != MAP_TYPE_TOWN)
        return FALSE;

    FlagSet(FLAG_OUTBREAK_ANNOUNCED);
    StringCopy(gStringVar1, GetSpeciesName(species));
    GetMapName(gStringVar2, mapSec, 0);
    ScriptContext_SetupScript(EventScript_OutbreakCall);
    return TRUE;
}

#else
void HnsOutbreak_UpdatePerDay(u16 days) {}
bool8 HnsOutbreak_TryTriggerCall(void) { return FALSE; }
bool32 HnsOutbreak_GetActive(u16 *species, u16 *mapSec) { return FALSE; }
#endif
