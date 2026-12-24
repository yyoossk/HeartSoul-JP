#include "global.h"
#include "event_data.h"
#include "data.h"
#include "pokemon.h"
#include "level_scaling.h"
#include "constants/trainers.h"
#include "constants/wild_encounter.h"

// 3ちほうばん: どの地方から回っても進めるように、レベルを合わせる。
//  - やせいと トレーナーは、いまの進み具合（バッジの数・殿堂入りの数）より
//    強すぎるときだけ、全体を同じだけ下げる（低いところは そのまま）。
//  - ジムリーダー・してんのう・チャンピオンは、弱すぎるときは上げる。
//  - 下げて レベルが足りなくなったら 進化前に もどす。上げたら 進化させる。

#if IS_HNS

s32 LevelScale_WildShiftRange(const struct WildPokemon *wildPokemon, u32 start, u32 n);

static const u8 sCurve[] = {15, 19, 24, 29, 31, 35, 40, 44, 48};

static u32 CountAllBadges(void)
{
    u32 i, n = 0;
    for (i = FLAG_BADGE01_GET; i < FLAG_BADGE01_GET + NUM_BADGES; i++)
        if (FlagGet(i))
            n++;
    for (i = FLAG_HOENN_BADGE01_GET; i <= FLAG_HOENN_BADGE08_GET; i++)
        if (FlagGet(i))
            n++;
    return n;
}

u32 LevelScale_CountLeagues(void)
{
    return FlagGet(FLAG_IS_CHAMPION) + FlagGet(FLAG_IS_KANTO_CHAMPION) + FlagGet(FLAG_HOENN_GAME_CLEAR);
}

u32 LevelScale_Curve(void)
{
    u32 b = CountAllBadges();
    if (b < ARRAY_COUNT(sCurve))
        return sCurve[b];
    return 48 + (5 * (b - 8)) / 2;
}

// やせいの いちばん高い レベルの上限
u32 LevelScale_WildCap(void)
{
    u32 leagues = LevelScale_CountLeagues();
    u32 cap = LevelScale_Curve();
    if (leagues >= 2)
        return MAX_LEVEL;
    if (leagues == 1 && cap < 70)
        cap = 70;
    return cap;
}

static bool32 IsBossClass(u32 trainerClass)
{
    switch (trainerClass)
    {
    case TRAINER_CLASS_LEADER:
    case TRAINER_CLASS_LEADER_FRLG:
    case TRAINER_CLASS_LEADER_HNS:
    case TRAINER_CLASS_LEADER_KANTO_HNS:
        return TRUE;
    }
    return FALSE;
}

static bool32 IsLeagueClass(u32 trainerClass)
{
    switch (trainerClass)
    {
    case TRAINER_CLASS_ELITE_FOUR:
    case TRAINER_CLASS_ELITE_FOUR_FRLG:
    case TRAINER_CLASS_ELITE_FOUR_HNS:
    case TRAINER_CLASS_CHAMPION:
    case TRAINER_CLASS_CHAMPION_FRLG:
    case TRAINER_CLASS_CHAMPION_HNS:
    case TRAINER_CLASS_PKMN_TRAINER_1_HNS:
        return TRUE;
    }
    return FALSE;
}

s32 LevelScale_TrainerShift(const struct Trainer *trainer, u32 monsCount)
{
    u32 i, ace = 0, cap, leagues = LevelScale_CountLeagues();
    s32 floor;

    for (i = 0; i < trainer->partySize; i++)
        if (trainer->party[i].lvl > ace)
            ace = trainer->party[i].lvl;
    if (ace == 0)
        return 0;

    // 殿堂入りのあとの つよい あいて（ダイゴ・レッドなど）は さげない
    if (leagues >= 2 || (leagues >= 1 && ace >= 75))
        cap = MAX_LEVEL;
    else
        cap = LevelScale_WildCap() + (IsLeagueClass(trainer->trainerClass) ? 10 : 3);

    if (ace > cap)
        return (s32)cap - (s32)ace;

    if (IsBossClass(trainer->trainerClass) || (IsLeagueClass(trainer->trainerClass) && ace < 75))
    {
        floor = (s32)LevelScale_Curve() - 7;
        if (floor > MAX_LEVEL)
            floor = MAX_LEVEL;
        if ((s32)ace < floor)
            return floor - (s32)ace;
    }
    return 0;
}

static u32 WildCount(enum WildPokemonArea area)
{
    switch (area)
    {
    case WILD_AREA_LAND:    return LAND_WILD_COUNT;
    case WILD_AREA_WATER:   return WATER_WILD_COUNT;
    case WILD_AREA_ROCKS:   return ROCK_WILD_COUNT;
    case WILD_AREA_FISHING: return FISH_WILD_COUNT;
    default:                return HIDDEN_WILD_COUNT;
    }
}

s32 LevelScale_WildShift(const struct WildPokemon *wildPokemon, enum WildPokemonArea area)
{
    return LevelScale_WildShiftRange(wildPokemon, 0, WildCount(area));
}

// つりは つりざおごとに 分けて みる（ボロ 0-1・いい 2-4・すごい 5-9）
s32 LevelScale_FishingShift(const struct WildPokemon *wildPokemon, u32 wildMonIndex)
{
    if (wildMonIndex < 2)
        return LevelScale_WildShiftRange(wildPokemon, 0, 2);
    if (wildMonIndex < 5)
        return LevelScale_WildShiftRange(wildPokemon, 2, 3);
    return LevelScale_WildShiftRange(wildPokemon, 5, 5);
}

s32 LevelScale_WildShiftRange(const struct WildPokemon *wildPokemon, u32 start, u32 n)
{
    u32 i, top = 0, cap = LevelScale_WildCap();
    for (i = start; i < start + n; i++)
    {
        if (wildPokemon[i].maxLevel > top)
            top = wildPokemon[i].maxLevel;
        if (wildPokemon[i].minLevel > top)
            top = wildPokemon[i].minLevel;
    }
    if (top > cap)
        return (s32)cap - (s32)top;
    return 0;
}

u32 LevelScale_Apply(u32 level, s32 shift)
{
    s32 l = (s32)level + shift;
    if (l < 2)
        l = 2;
    if (l > MAX_LEVEL)
        l = MAX_LEVEL;
    return l;
}

static u32 NeededLevel(const struct Evolution *evo, u32 preSpecies, u32 species)
{
    switch (evo->method)
    {
    case EVO_LEVEL:
    case EVO_LEVEL_BATTLE_ONLY:
        if (evo->param != 0)
            return evo->param;
        // なつき などで 進化する ベビィポケモン（ピチュー など）には もどさない
        if (gSpeciesInfo[preSpecies].eggGroups[0] == EGG_GROUP_NO_EGGS_DISCOVERED
         && gSpeciesInfo[species].eggGroups[0] != EGG_GROUP_NO_EGGS_DISCOVERED)
            return 0;
        return 20;
    case EVO_TRADE:
        return 35;
    default:
        return 30;
    }
}

// レベルが 足りない ときは 進化前に もどす
u32 LevelScale_Devolve(u32 species, u32 level)
{
    u32 guard;
    for (guard = 0; guard < 3; guard++)
    {
        u32 i, j, pre = SPECIES_NONE, need = 0;
        for (i = SPECIES_BULBASAUR; i < NUM_SPECIES && pre == SPECIES_NONE; i++)
        {
            const struct Evolution *evos;
            if (!IsSpeciesEnabled(i))
                continue;
            evos = GetSpeciesEvolutions(i);
            if (evos == NULL)
                continue;
            for (j = 0; evos[j].method != EVOLUTIONS_END; j++)
            {
                if (evos[j].method == EVO_NONE || evos[j].method == EVO_SPLIT_FROM_EVO)
                    continue;
                if (evos[j].targetSpecies == species)
                {
                    pre = i;
                    need = NeededLevel(&evos[j], i, species);
                    break;
                }
            }
        }
        if (pre == SPECIES_NONE || need == 0 || level >= need)
            break;
        species = pre;
    }
    return species;
}

// レベルを 上げた ときは レベルで 進化する ものだけ 進化させる
u32 LevelScale_Evolve(u32 species, u32 level)
{
    u32 guard;
    for (guard = 0; guard < 3; guard++)
    {
        const struct Evolution *evos = GetSpeciesEvolutions(species);
        u32 j, next = SPECIES_NONE;
        if (evos == NULL)
            break;
        for (j = 0; evos[j].method != EVOLUTIONS_END; j++)
        {
            if (evos[j].method == EVO_LEVEL && evos[j].param != 0 && evos[j].params == NULL
             && evos[j].param <= level && IsSpeciesEnabled(evos[j].targetSpecies))
            {
                next = evos[j].targetSpecies;
                break;
            }
        }
        if (next == SPECIES_NONE)
            break;
        species = next;
    }
    return species;
}

#endif // IS_HNS
