#include "global.h"
#include "item.h"
#include "pokedex.h"
#include "constants/items.h"
#include "constants/berry.h"
#include "berry.h"
#include "event_data.h"
#include "regions.h"
#include "constants/flags.h"
#include "constants/vars.h"
#include "constants/region_map_sections.h"

// 3ちほうばん（トライ）: はじめて カントーに はいった ときの じゅんび。
// ハート＆ソウルでは アクア号で クチバに ついた ときだけ やっていたが、トライでは
// どうくつ・ほかの ふね・そらをとぶ などでも カントーに はいれるので、どの みちでも 1かいだけ やる。
// （やらないと ハナダジムの ロケットだんいんが まんなかで かたまる・24ばんどうろの だんいんと
//   さきに たたかえて きかいのぶひんが てに はいらない など）
// あとから アクア号に のっても もう やらない（すすみぐあいが もどらない）。

static void KantoFirstArrival(void)
{
    // ジョウトの ジムリーダーが あちこちに あらわれるのは ジョウトの でんどういりの あと（PokemonLeague_HallOfFame_hns）
    FlagSet(FLAG_HIDE_COPYCAT_CLEFAIRY_DOLL);
    FlagSet(FLAG_HIDE_CERULEAN_GYM_TRAINERS);
    FlagSet(FLAG_HIDE_CERULEAN_CAPE_ROCKET);
    FlagSet(FLAG_HIDE_CERULEAN_GYM_ROCKET);
    FlagSet(FLAG_HIDDEN_ITEM_MACHINE_PART);
    FlagSet(FLAG_HIDE_ROUTE25_MISTY);
    FlagSet(FLAG_HIDE_ROUTE25_EUSINE);
    FlagSet(FLAG_HIDE_ROUTE25_SUICUNE);
    FlagSet(FLAG_HIDE_CELADON_EUSINE);
    FlagSet(FLAG_HIDE_SEAFOAM_GYMGUY);
    FlagSet(FLAG_HIDE_VIRIDIAN_BLUE);
    FlagSet(FLAG_HIDE_ROUTE14_EUSINE);
    FlagSet(FLAG_HIDE_ROUTE14_SUICUNE);
    FlagSet(FLAG_HIDE_VIRIDIAN_FOREST_SPIKY_EARED_PICHU);
    FlagSet(FLAG_HIDE_VIRIDIAN_FOREST_SPIKY_EARED_PICHU1);
    FlagSet(FLAG_HIDE_VIRIDIAN_FOREST_SPIKY_EARED_PICHU2);
    FlagSet(FLAG_HIDE_VIRIDIAN_FOREST_SPIKY_EARED_PICHU3);
    FlagSet(FLAG_HIDE_VIRIDIAN_FOREST_SPIKY_EARED_PICHU4);
    FlagSet(FLAG_HIDE_ROUTE13_BOAT);
    FlagSet(FLAG_MT_SILVER_1F_HIDE_SCIENTIST);
    FlagSet(FLAG_HIDE_VERMILION_CITY_SAMSON);
    FlagSet(FLAG_HIDE_ROUTE28_SCIENTIST);
    FlagClear(FLAG_BADGE09_GET);
    FlagClear(FLAG_BADGE10_GET);
    FlagClear(FLAG_BADGE11_GET);
    FlagClear(FLAG_BADGE12_GET);
    FlagClear(FLAG_BADGE13_GET);
    FlagClear(FLAG_BADGE14_GET);
    FlagClear(FLAG_BADGE15_GET);
    FlagClear(FLAG_BADGE16_GET);
    FlagClear(FLAG_GOT_VERMILION_HP_UP);
    FlagClear(FLAG_KANTO_RADIO_GOT);
    FlagClear(FLAG_HIDE_VERMILION_SNORLAX);
    FlagClear(FLAG_HIDE_FAN_CLUB_CLEFAIRY_DOLL);
    FlagClear(FLAG_FOUND_BOTH_VERMILION_GYM_SWITCHES);
    FlagClear(FLAG_RETURNED_MACHINE_PART);
    FlagClear(FLAG_GOT_TM_PSYCHIC);
    FlagClear(FLAG_GOT_HOENN_STARTER);
    FlagClear(FLAG_GOT_UP_GRADE);
    FlagClear(FLAG_GOT_CLEANSE_TAG);
    FlagClear(FLAG_ROUTE25_GOT_NUGGET);
    FlagClear(FLAG_HIDE_POWER_PLANT_ENGINEER);
    FlagClear(FLAG_HIDE_ZAPDOS);
    FlagClear(FLAG_HIDE_ARTICUNO);
    FlagClear(FLAG_HIDE_MOLTRES);
    FlagClear(FLAG_GOT_TM_SLEEP_TALK);
    FlagClear(FLAG_GOT_SUPER_ROD);
    FlagClear(FLAG_HIDE_CINNABAR_BLUE);
    FlagClear(FLAG_GOT_ROUTE2_NUGGET);
    FlagClear(FLAG_GOT_VIRIDIAN_TM_DREAM_EATER);
    FlagClear(FLAG_GOT_ROUTE_14_AERIAL_ACE);
    FlagClear(FLAG_HIDE_PEWTER_ROOT_FOSSIL);
    FlagClear(FLAG_HIDE_PEWTER_CLAW_FOSSIL);
    FlagClear(FLAG_HIDE_MTMOON_SILVER);
    FlagClear(FLAG_GOT_TM_STEEL_WING);
    FlagClear(FLAG_HIDE_CERULEANCAVE_GUARD);
    FlagClear(FLAG_HIDE_MTSILVER_RED);
    FlagClear(FLAG_HIDE_MEWTWO);
    FlagClear(FLAG_HIDE_LATIAS);
    FlagClear(FLAG_HIDE_LATIOS);
    FlagClear(FLAG_HIDE_GROUDON);
    FlagClear(FLAG_HIDE_KYOGRE);
    FlagClear(FLAG_HIDE_RAYQUAZA);
    FlagClear(FLAG_HIDE_SEAFOAM_BLAINE);
    VarSet(VAR_KANTO_ROCKET_STORY_STATE, 0);
    VarSet(VAR_BILLS_GRANDPA, 0);
    VarSet(VAR_VERMILION_CITY_STEVEN, 0);
    VarSet(VAR_OAK_MT_SILVER_CALL, 0);
    VarSet(VAR_VIRIDIAN_FOREST_PICHU, 0);
    VarSet(VAR_FAN_CLUB_CLEFAIRY, 0);
    VarSet(VAR_FAN_CLUB_GUY, 0);
    VarSet(VAR_CLEFAIRY_DOLL_STATE, 0);
    VarSet(VAR_VERMILION_CITY_STATE, 1);
    VarSet(VAR_KANTO_SAFARI_ZONE_PROGRESS, 0);
    FlagClear(FLAG_IN_KANTO_SAFARI_ZONE);
    FlagClear(FLAG_IS_KANTO_CHAMPION);
    VarSet(VAR_BAOBA_QUEST_STATE, 0);
    VarSet(VAR_CINNABAR_ISLAND_STATE, 0);
    VarSet(VAR_MT_SILVER_STATE, 0);
    VarSet(VAR_PALLETTOWN_LABSTATE, 0);
    FlagClear(FLAG_HIDE_LEAGUE_BLACKBELT);
    FlagSet(FLAG_HIDE_DOJO_FALKNER);
    FlagSet(FLAG_HIDE_DOJO_BUGSY);
    FlagSet(FLAG_HIDE_DOJO_WHITNEY);
    FlagSet(FLAG_HIDE_DOJO_MORTY);
    FlagSet(FLAG_HIDE_DOJO_CHUCK);
    FlagSet(FLAG_HIDE_DOJO_JASMINE);
    FlagSet(FLAG_HIDE_DOJO_PRYCE);
    FlagSet(FLAG_HIDE_DOJO_CLAIR);
    FlagSet(FLAG_HIDE_DOJO_BROCK);
    FlagSet(FLAG_HIDE_DOJO_MISTY);
    FlagSet(FLAG_HIDE_DOJO_SURGE);
    FlagSet(FLAG_HIDE_DOJO_ERIKA);
    FlagSet(FLAG_HIDE_DOJO_JANINE);
    FlagSet(FLAG_HIDE_DOJO_SABRINA);
    FlagSet(FLAG_HIDE_DOJO_BLAINE);
    FlagSet(FLAG_HIDE_DOJO_BLUE);
}

// まえの セーブで、じゅんびを しないまま カントーを すすめて しまった ときの なおし
static void RepairKantoRocketStory(void)
{
    u16 state = VarGet(VAR_KANTO_ROCKET_STORY_STATE);

    if (state != 2)
        FlagSet(FLAG_HIDE_CERULEAN_GYM_ROCKET);   // ジムの だんいんは じょうたい 2 の ときだけ
    if (state <= 2)
        FlagSet(FLAG_HIDE_CERULEAN_CAPE_ROCKET);  // 24ばんどうろの だんいんは ジムの あと
    if (state < 5)
        FlagSet(FLAG_HIDDEN_ITEM_MACHINE_PART);
    else if (state == 5)
        FlagClear(FLAG_HIDDEN_ITEM_MACHINE_PART); // ぶひんは ジムの プールに ある
}

static bool32 HasKantoProgress(void)
{
    u32 i;

    for (i = FLAG_VISITED_PALLET_TOWN; i <= FLAG_VISITED_CINNABAR_ISLAND; i++)
        if (FlagGet(i))
            return TRUE;
    for (i = FLAG_BADGE09_GET; i <= FLAG_BADGE16_GET; i++)
        if (FlagGet(i))
            return TRUE;
    return FlagGet(FLAG_VISITED_ROUTE4) || FlagGet(FLAG_VISITED_ROUTE10)
        || VarGet(VAR_KANTO_ROCKET_STORY_STATE) != 0;
}

void Tri_TryKantoFirstArrival(u16 mapSecId)
{
    // 3ちほうばん: ふえた さいせんの じょうたいの ばしょは、まえの セーブでは ごみが はいって いる ことが あるので いちどだけ 0 に する
    if (!FlagGet(FLAG_TRI_REMATCH_EXT_INIT))
    {
        memset(gSaveBlock3Ptr->triRematches, 0, sizeof(gSaveBlock3Ptr->triRematches));
        FlagSet(FLAG_TRI_REMATCH_EXT_INIT);
    }
    // オダマキから ずかんを もらって いるのに ぜんこくずかんに なって いない まえの セーブを なおす
    if (FlagGet(FLAG_RECEIVED_POKEDEX_FROM_BIRCH) && !IsNationalPokedexEnabled())
    {
        FlagSet(FLAG_SYS_NATIONAL_DEX);
        EnableNationalPokedex();
    }
    // ダイゴの ひでんマシン ダイビングが うずしお（ひでんマシン08）に なって いた まえの セーブを なおす
    if (FlagGet(FLAG_RECEIVED_HM_DIVE) && !CheckBagHasItem(ITEM_HM_DIVE, 1))
    {
        if (CheckBagHasItem(ITEM_HM_WHIRLPOOL, 2))
            RemoveBagItem(ITEM_HM_WHIRLPOOL, 1);
        AddBagItem(ITEM_HM_DIVE, 1);
    }
    // ジョウト・カントーの きのみの きで、ホウエンの きと おなじ ばんごうを つかって いた ものを わけた。
    // まえの セーブでは あたらしい ばんごうの きが からっぽなので、いちどだけ みの なった きを うえる
    if (!FlagGet(FLAG_TRI_BERRY_TREE_SPLIT))
    {
        PlantBerryTree(BERRY_TREE_TRI_ROUTE30_ORAN, ITEM_TO_BERRY(ITEM_ORAN_BERRY), BERRY_STAGE_BERRIES, FALSE);
        PlantBerryTree(BERRY_TREE_TRI_ROUTE26_SITRUS, ITEM_TO_BERRY(ITEM_SITRUS_BERRY), BERRY_STAGE_BERRIES, FALSE);
        PlantBerryTree(BERRY_TREE_TRI_FUCHSIA_SITRUS, ITEM_TO_BERRY(ITEM_SITRUS_BERRY), BERRY_STAGE_BERRIES, FALSE);
        PlantBerryTree(BERRY_TREE_TRI_ROUTE1_SITRUS, ITEM_TO_BERRY(ITEM_SITRUS_BERRY), BERRY_STAGE_BERRIES, FALSE);
        if (GetStageByBerryTreeId(BERRY_TREE_TRI_ROUTE4_TAMATO) == BERRY_STAGE_NO_BERRY)
            PlantBerryTree(BERRY_TREE_TRI_ROUTE4_TAMATO, ITEM_TO_BERRY(ITEM_TAMATO_BERRY), BERRY_STAGE_BERRIES, FALSE);
        FlagSet(FLAG_TRI_BERRY_TREE_SPLIT);
    }
    // チャンピオンロードの ライバルは イベントの ときだけ だす（addobject）。まえの セーブで
    // 27ばんどうろを とおらずに きて、ライバルが かたまって たって いたのを なおす
    if (!FlagGet(FLAG_HIDE_VICTORY_ROAD_SILVER))
        FlagSet(FLAG_HIDE_VICTORY_ROAD_SILVER);
    if (FlagGet(FLAG_TRI_KANTO_ARRIVED))
        return;
    if (GetRegionForSectionId(mapSecId) != REGION_KANTO || GetKantoSubregion(mapSecId) != KANTO_SUBREGION_KANTO)
        return;
    if (mapSecId == MAPSEC_INDIGO_PLATEAU)
        return;                       // セキエイこうげん（ジョウトの リーグ）は カントーに きた ことに しない
    FlagSet(FLAG_TRI_KANTO_ARRIVED);
    if (VarGet(VAR_SSAQUA_STATE) >= 7)
        return;                       // まえの セーブ：アクア号で もう じゅんび ずみ
    if (HasKantoProgress())
    {
        RepairKantoRocketStory();     // まえの セーブ：じゅんび なしで すすめて いた
        return;
    }
    KantoFirstArrival();
}

// アクア号で クチバに ついた とき（VAR_SSAQUA_STATE を 7 に する まえに よぶ）
void Tri_KantoArrivalByShip(void)
{
    Tri_TryKantoFirstArrival(MAPSEC_VERMILION_CITY);
}
