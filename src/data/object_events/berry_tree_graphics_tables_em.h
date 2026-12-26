// 3ちほうばん（トライ）: ホウエンの マップで つかう エメラルドの きのみの き（ハート＆ソウルの えは みのだけで、しげみは マップの え）
const u32 gObjectEventPic_BerryTreeDirtPile_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/dirt_pile.4bpp");
const u32 gObjectEventPic_BerryTreeSprout_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/sprout.4bpp");
const u32 gObjectEventPic_CheriBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/cheri.4bpp");
const u32 gObjectEventPic_ChestoBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/chesto.4bpp");
const u32 gObjectEventPic_PechaBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/pecha.4bpp");
const u32 gObjectEventPic_RawstBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/rawst.4bpp");
const u32 gObjectEventPic_AspearBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/aspear.4bpp");
const u32 gObjectEventPic_LeppaBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/leppa.4bpp");
const u32 gObjectEventPic_OranBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/oran.4bpp");
const u32 gObjectEventPic_PersimBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/persim.4bpp");
const u32 gObjectEventPic_LumBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/lum.4bpp");
const u32 gObjectEventPic_SitrusBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/sitrus.4bpp");
const u32 gObjectEventPic_FigyBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/figy.4bpp");
const u32 gObjectEventPic_WikiBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/wiki.4bpp");
const u32 gObjectEventPic_MagoBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/mago.4bpp");
const u32 gObjectEventPic_AguavBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/aguav.4bpp");
const u32 gObjectEventPic_IapapaBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/iapapa.4bpp");
const u32 gObjectEventPic_RazzBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/razz.4bpp");
const u32 gObjectEventPic_WepearBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/wepear.4bpp");
const u32 gObjectEventPic_PomegBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/pomeg.4bpp");
const u32 gObjectEventPic_KelpsyBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/kelpsy.4bpp");
const u32 gObjectEventPic_HondewBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/hondew.4bpp");
const u32 gObjectEventPic_GrepaBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/grepa.4bpp");
const u32 gObjectEventPic_TamatoBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/tamato.4bpp");
const u32 gObjectEventPic_CornnBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/cornn.4bpp");
const u32 gObjectEventPic_RabutaBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/rabuta.4bpp");
const u32 gObjectEventPic_NomelBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/nomel.4bpp");
const u32 gObjectEventPic_SpelonBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/spelon.4bpp");
const u32 gObjectEventPic_PamtreBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/pamtre.4bpp");
const u32 gObjectEventPic_DurinBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/durin.4bpp");
const u32 gObjectEventPic_LiechiBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/liechi.4bpp");
const u32 gObjectEventPic_LansatBerryTree_Em[] = INCBIN_U32("graphics/object_events/pics/berry_trees/lansat.4bpp");

static const struct SpriteFrameImage sPicTable_CheriBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_CheriBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_CheriBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_CheriBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_CheriBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_CheriBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_CheriBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Cheri_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_ChestoBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_ChestoBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_ChestoBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_ChestoBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_ChestoBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_ChestoBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_ChestoBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Chesto_Em[] = {3, 4, 2, 2, 2, 2, 2};

static const struct SpriteFrameImage sPicTable_PechaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_PechaBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_PechaBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_PechaBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_PechaBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_PechaBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_PechaBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Pecha_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_RawstBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_RawstBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_RawstBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_RawstBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_RawstBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_RawstBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_RawstBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Rawst_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_AspearBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_AspearBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_AspearBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_AspearBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_AspearBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_AspearBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_AspearBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Aspear_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_LeppaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_LeppaBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_LeppaBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_LeppaBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_LeppaBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_LeppaBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_LeppaBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Leppa_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_OranBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_OranBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_OranBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_OranBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_OranBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_OranBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_OranBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Oran_Em[] = {3, 4, 2, 2, 2, 2, 2};

static const struct SpriteFrameImage sPicTable_PersimBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_PersimBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_PersimBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_PersimBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_PersimBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_PersimBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_PersimBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Persim_Em[] = {3, 4, 2, 2, 2, 2, 2};

static const struct SpriteFrameImage sPicTable_LumBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_LumBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_LumBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_LumBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_LumBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_LumBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_LumBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Lum_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_SitrusBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_SitrusBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_SitrusBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_SitrusBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_SitrusBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_SitrusBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_SitrusBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Sitrus_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_FigyBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_FigyBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_FigyBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_FigyBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_FigyBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_FigyBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_FigyBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Figy_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_WikiBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_WikiBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_WikiBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_WikiBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_WikiBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_WikiBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_WikiBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Wiki_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_MagoBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_MagoBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_MagoBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_MagoBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_MagoBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_MagoBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_MagoBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Mago_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_AguavBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_AguavBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_AguavBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_AguavBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_AguavBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_AguavBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_AguavBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Aguav_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_IapapaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_IapapaBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_IapapaBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_IapapaBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_IapapaBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_IapapaBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_IapapaBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Iapapa_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_RazzBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_RazzBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_RazzBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_RazzBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_RazzBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_RazzBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_RazzBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Razz_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_WepearBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_WepearBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_WepearBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_WepearBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_WepearBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_WepearBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_WepearBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Wepear_Em[] = {3, 4, 2, 2, 2, 2, 2};

static const struct SpriteFrameImage sPicTable_PomegBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_PomegBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_PomegBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_PomegBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_PomegBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_PomegBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_PomegBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Pomeg_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_KelpsyBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_KelpsyBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_KelpsyBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_KelpsyBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_KelpsyBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_KelpsyBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_KelpsyBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Kelpsy_Em[] = {3, 4, 2, 2, 2, 2, 2};

static const struct SpriteFrameImage sPicTable_HondewBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_HondewBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_HondewBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_HondewBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_HondewBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_HondewBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_HondewBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Hondew_Em[] = {3, 4, 5, 5, 5, 5, 5};

static const struct SpriteFrameImage sPicTable_GrepaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_GrepaBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_GrepaBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_GrepaBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_GrepaBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_GrepaBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_GrepaBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Grepa_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_TamatoBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_TamatoBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_TamatoBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_TamatoBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_TamatoBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_TamatoBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_TamatoBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Tamato_Em[] = {3, 4, 2, 2, 2, 2, 2};

static const struct SpriteFrameImage sPicTable_CornnBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_CornnBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_CornnBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_CornnBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_CornnBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_CornnBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_CornnBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Cornn_Em[] = {3, 4, 2, 2, 2, 2, 2};

static const struct SpriteFrameImage sPicTable_RabutaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_RabutaBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_RabutaBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_RabutaBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_RabutaBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_RabutaBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_RabutaBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Rabuta_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_NomelBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_NomelBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_NomelBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_NomelBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_NomelBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_NomelBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_NomelBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Nomel_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_SpelonBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_SpelonBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_SpelonBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_SpelonBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_SpelonBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_SpelonBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_SpelonBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Spelon_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_PamtreBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_PamtreBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_PamtreBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_PamtreBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_PamtreBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_PamtreBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_PamtreBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Pamtre_Em[] = {3, 4, 2, 2, 2, 2, 2};

static const struct SpriteFrameImage sPicTable_DurinBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_DurinBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_DurinBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_DurinBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_DurinBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_DurinBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_DurinBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Durin_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_OccaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_OccaBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_OccaBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_OccaBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_OccaBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_OccaBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_OccaBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Occa_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_YacheBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_YacheBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_YacheBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_YacheBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_YacheBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_YacheBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_YacheBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Yache_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_ChopleBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_ChopleBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_ChopleBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_ChopleBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_ChopleBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_ChopleBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_ChopleBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Chople_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_KebiaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_KebiaBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_KebiaBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_KebiaBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_KebiaBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_KebiaBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_KebiaBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Kebia_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_ShucaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_ShucaBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_ShucaBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_ShucaBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_ShucaBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_ShucaBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_ShucaBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Shuca_Em[] = {3, 4, 5, 5, 5, 5, 5};

static const struct SpriteFrameImage sPicTable_PayapaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_PayapaBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_PayapaBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_PayapaBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_PayapaBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_PayapaBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_PayapaBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Payapa_Em[] = {3, 4, 5, 5, 5, 5, 5};

static const struct SpriteFrameImage sPicTable_TangaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_TangaBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_TangaBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_TangaBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_TangaBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_TangaBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_TangaBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Tanga_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_KasibBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_KasibBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_KasibBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_KasibBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_KasibBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_KasibBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_KasibBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Kasib_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_HabanBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_HabanBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_HabanBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_HabanBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_HabanBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_HabanBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_HabanBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Haban_Em[] = {3, 4, 3, 3, 3, 3, 3};

static const struct SpriteFrameImage sPicTable_ColburBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_ColburBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_ColburBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_ColburBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_ColburBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_ColburBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_ColburBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Colbur_Em[] = {3, 4, 5, 5, 5, 5, 5};

static const struct SpriteFrameImage sPicTable_RoseliBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_RoseliBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_RoseliBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_RoseliBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_RoseliBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_RoseliBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_RoseliBerryTree, 2, 4, 5)
};

static const u8 gBerryTreePaletteSlotTable_Roseli_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_LiechiBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_LiechiBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_LiechiBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_LiechiBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_LiechiBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_LiechiBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_LiechiBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Liechi_Em[] = {3, 4, 4, 4, 4, 4, 4};

static const struct SpriteFrameImage sPicTable_LansatBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_LansatBerryTree_Em, 2, 4, 0),
    overworld_frame(gObjectEventPic_LansatBerryTree_Em, 2, 4, 1),
    overworld_frame(gObjectEventPic_LansatBerryTree_Em, 2, 4, 2),
    overworld_frame(gObjectEventPic_LansatBerryTree_Em, 2, 4, 3),
    overworld_frame(gObjectEventPic_LansatBerryTree_Em, 2, 4, 4),
    overworld_frame(gObjectEventPic_LansatBerryTree_Em, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Lansat_Em[] = {3, 4, 2, 2, 2, 2, 2};

const struct SpriteFrameImage sPicTable_MicleBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_MicleBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_MicleBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_MicleBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_MicleBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_MicleBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_MicleBerryTree, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Micle_Em[] = {3, 4, 4, 4, 4, 4, 4};

const struct SpriteFrameImage sPicTable_CustapBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_CustapBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_CustapBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_CustapBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_CustapBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_CustapBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_CustapBerryTree, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Custap_Em[] = {3, 4, 5, 5, 5, 5, 5};

const struct SpriteFrameImage sPicTable_JabocaBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_JabocaBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_JabocaBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_JabocaBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_JabocaBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_JabocaBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_JabocaBerryTree, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Jaboca_Em[] = {3, 4, 5, 5, 5, 5, 5};

const struct SpriteFrameImage sPicTable_RowapBerryTree_Em[] = {
    overworld_frame(gObjectEventPic_BerryTreeDirtPile_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 0),
    overworld_frame(gObjectEventPic_BerryTreeSprout_Em, 2, 2, 1),
    overworld_frame(gObjectEventPic_RowapBerryTree, 2, 4, 0),
    overworld_frame(gObjectEventPic_RowapBerryTree, 2, 4, 1),
    overworld_frame(gObjectEventPic_RowapBerryTree, 2, 4, 2),
    overworld_frame(gObjectEventPic_RowapBerryTree, 2, 4, 3),
    overworld_frame(gObjectEventPic_RowapBerryTree, 2, 4, 4),
    overworld_frame(gObjectEventPic_RowapBerryTree, 2, 4, 5),
};

static const u8 gBerryTreePaletteSlotTable_Rowap_Em[] = {3, 4, 5, 5, 5, 5, 5};



const struct SpriteFrameImage *const gBerryTreePicTablePointersEm[] = {
    [ITEM_CHERI_BERRY - FIRST_BERRY_INDEX]            = sPicTable_CheriBerryTree_Em,
    [ITEM_CHESTO_BERRY - FIRST_BERRY_INDEX]           = sPicTable_ChestoBerryTree_Em,
    [ITEM_PECHA_BERRY - FIRST_BERRY_INDEX]            = sPicTable_PechaBerryTree_Em,
    [ITEM_RAWST_BERRY - FIRST_BERRY_INDEX]            = sPicTable_RawstBerryTree_Em,
    [ITEM_ASPEAR_BERRY - FIRST_BERRY_INDEX]           = sPicTable_AspearBerryTree_Em,
    [ITEM_LEPPA_BERRY - FIRST_BERRY_INDEX]            = sPicTable_LeppaBerryTree_Em,
    [ITEM_ORAN_BERRY - FIRST_BERRY_INDEX]             = sPicTable_OranBerryTree_Em,
    [ITEM_PERSIM_BERRY - FIRST_BERRY_INDEX]           = sPicTable_PersimBerryTree_Em,
    [ITEM_LUM_BERRY - FIRST_BERRY_INDEX]              = sPicTable_LumBerryTree_Em,
    [ITEM_SITRUS_BERRY - FIRST_BERRY_INDEX]           = sPicTable_SitrusBerryTree_Em,
    [ITEM_FIGY_BERRY - FIRST_BERRY_INDEX]             = sPicTable_FigyBerryTree_Em,
    [ITEM_WIKI_BERRY - FIRST_BERRY_INDEX]             = sPicTable_WikiBerryTree_Em,
    [ITEM_MAGO_BERRY - FIRST_BERRY_INDEX]             = sPicTable_MagoBerryTree_Em,
    [ITEM_AGUAV_BERRY - FIRST_BERRY_INDEX]            = sPicTable_AguavBerryTree_Em,
    [ITEM_IAPAPA_BERRY - FIRST_BERRY_INDEX]           = sPicTable_IapapaBerryTree_Em,
    [ITEM_RAZZ_BERRY - FIRST_BERRY_INDEX]             = sPicTable_RazzBerryTree_Em,
    [ITEM_BLUK_BERRY - FIRST_BERRY_INDEX]             = sPicTable_RazzBerryTree_Em,
    [ITEM_NANAB_BERRY - FIRST_BERRY_INDEX]            = sPicTable_MagoBerryTree_Em,
    [ITEM_WEPEAR_BERRY - FIRST_BERRY_INDEX]           = sPicTable_WepearBerryTree_Em,
    [ITEM_PINAP_BERRY - FIRST_BERRY_INDEX]            = sPicTable_IapapaBerryTree_Em,
    [ITEM_POMEG_BERRY - FIRST_BERRY_INDEX]            = sPicTable_PomegBerryTree_Em,
    [ITEM_KELPSY_BERRY - FIRST_BERRY_INDEX]           = sPicTable_KelpsyBerryTree_Em,
    [ITEM_QUALOT_BERRY - FIRST_BERRY_INDEX]           = sPicTable_WepearBerryTree_Em,
    [ITEM_HONDEW_BERRY - FIRST_BERRY_INDEX]           = sPicTable_HondewBerryTree_Em,
    [ITEM_GREPA_BERRY - FIRST_BERRY_INDEX]            = sPicTable_GrepaBerryTree_Em,
    [ITEM_TAMATO_BERRY - FIRST_BERRY_INDEX]           = sPicTable_TamatoBerryTree_Em,
    [ITEM_CORNN_BERRY - FIRST_BERRY_INDEX]            = sPicTable_CornnBerryTree_Em,
    [ITEM_MAGOST_BERRY - FIRST_BERRY_INDEX]           = sPicTable_PomegBerryTree_Em,
    [ITEM_RABUTA_BERRY - FIRST_BERRY_INDEX]           = sPicTable_RabutaBerryTree_Em,
    [ITEM_NOMEL_BERRY - FIRST_BERRY_INDEX]            = sPicTable_NomelBerryTree_Em,
    [ITEM_SPELON_BERRY - FIRST_BERRY_INDEX]           = sPicTable_SpelonBerryTree_Em,
    [ITEM_PAMTRE_BERRY - FIRST_BERRY_INDEX]           = sPicTable_PamtreBerryTree_Em,
    [ITEM_WATMEL_BERRY - FIRST_BERRY_INDEX]           = sPicTable_RabutaBerryTree_Em,
    [ITEM_DURIN_BERRY - FIRST_BERRY_INDEX]            = sPicTable_DurinBerryTree_Em,
    [ITEM_BELUE_BERRY - FIRST_BERRY_INDEX]            = sPicTable_HondewBerryTree_Em,
    [ITEM_CHILAN_BERRY - FIRST_BERRY_INDEX]           = sPicTable_GrepaBerryTree_Em,
    [ITEM_OCCA_BERRY - FIRST_BERRY_INDEX]             = sPicTable_OccaBerryTree_Em,
    [ITEM_PASSHO_BERRY - FIRST_BERRY_INDEX]           = sPicTable_CornnBerryTree_Em,
    [ITEM_WACAN_BERRY - FIRST_BERRY_INDEX]            = sPicTable_RazzBerryTree_Em,
    [ITEM_RINDO_BERRY - FIRST_BERRY_INDEX]            = sPicTable_TamatoBerryTree_Em,
    [ITEM_YACHE_BERRY - FIRST_BERRY_INDEX]            = sPicTable_YacheBerryTree_Em,
    [ITEM_CHOPLE_BERRY - FIRST_BERRY_INDEX]           = sPicTable_ChopleBerryTree_Em,
    [ITEM_KEBIA_BERRY - FIRST_BERRY_INDEX]            = sPicTable_KebiaBerryTree_Em,
    [ITEM_SHUCA_BERRY - FIRST_BERRY_INDEX]            = sPicTable_ShucaBerryTree_Em,
    [ITEM_COBA_BERRY - FIRST_BERRY_INDEX]             = sPicTable_RawstBerryTree_Em,
    [ITEM_PAYAPA_BERRY - FIRST_BERRY_INDEX]           = sPicTable_PayapaBerryTree_Em,
    [ITEM_TANGA_BERRY - FIRST_BERRY_INDEX]            = sPicTable_TangaBerryTree_Em,
    [ITEM_CHARTI_BERRY - FIRST_BERRY_INDEX]           = sPicTable_LansatBerryTree_Em,
    [ITEM_KASIB_BERRY - FIRST_BERRY_INDEX]            = sPicTable_KasibBerryTree_Em,
    [ITEM_HABAN_BERRY - FIRST_BERRY_INDEX]            = sPicTable_HabanBerryTree_Em,
    [ITEM_COLBUR_BERRY - FIRST_BERRY_INDEX]           = sPicTable_ColburBerryTree_Em,
    [ITEM_BABIRI_BERRY - FIRST_BERRY_INDEX]           = sPicTable_LiechiBerryTree_Em,
    [ITEM_ROSELI_BERRY - FIRST_BERRY_INDEX]           = sPicTable_RoseliBerryTree_Em,
    [ITEM_LIECHI_BERRY - FIRST_BERRY_INDEX]           = sPicTable_LiechiBerryTree_Em,
    [ITEM_GANLON_BERRY - FIRST_BERRY_INDEX]           = sPicTable_HondewBerryTree_Em,
    [ITEM_SALAC_BERRY - FIRST_BERRY_INDEX]            = sPicTable_AguavBerryTree_Em,
    [ITEM_PETAYA_BERRY - FIRST_BERRY_INDEX]           = sPicTable_PomegBerryTree_Em,
    [ITEM_APICOT_BERRY - FIRST_BERRY_INDEX]           = sPicTable_GrepaBerryTree_Em,
    [ITEM_LANSAT_BERRY - FIRST_BERRY_INDEX]           = sPicTable_LansatBerryTree_Em,
    [ITEM_STARF_BERRY - FIRST_BERRY_INDEX]            = sPicTable_CornnBerryTree_Em,
    [ITEM_ENIGMA_BERRY - FIRST_BERRY_INDEX]           = sPicTable_DurinBerryTree_Em,
    [ITEM_MICLE_BERRY - FIRST_BERRY_INDEX]            = sPicTable_MicleBerryTree_Em,
    [ITEM_CUSTAP_BERRY - FIRST_BERRY_INDEX]           = sPicTable_CustapBerryTree_Em,
    [ITEM_JABOCA_BERRY - FIRST_BERRY_INDEX]           = sPicTable_JabocaBerryTree_Em,
    [ITEM_ROWAP_BERRY - FIRST_BERRY_INDEX]            = sPicTable_RowapBerryTree_Em,
    [ITEM_KEE_BERRY - FIRST_BERRY_INDEX]              = sPicTable_PechaBerryTree_Em,
    [ITEM_MARANGA_BERRY - FIRST_BERRY_INDEX]          = sPicTable_OccaBerryTree_Em,
    [ITEM_ENIGMA_BERRY_E_READER - FIRST_BERRY_INDEX]  = sPicTable_DurinBerryTree_Em,
};

const u8 *const gBerryTreePaletteSlotTablePointersEm[] = {
    [ITEM_CHERI_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Cheri_Em,
    [ITEM_CHESTO_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Chesto_Em,
    [ITEM_PECHA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Pecha_Em,
    [ITEM_RAWST_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Rawst_Em,
    [ITEM_ASPEAR_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Aspear_Em,
    [ITEM_LEPPA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Leppa_Em,
    [ITEM_ORAN_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Oran_Em,
    [ITEM_PERSIM_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Persim_Em,
    [ITEM_LUM_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Lum_Em,
    [ITEM_SITRUS_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Sitrus_Em,
    [ITEM_FIGY_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Figy_Em,
    [ITEM_WIKI_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Wiki_Em,
    [ITEM_MAGO_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Mago_Em,
    [ITEM_AGUAV_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Aguav_Em,
    [ITEM_IAPAPA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Iapapa_Em,
    [ITEM_RAZZ_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Razz_Em,
    [ITEM_BLUK_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Razz_Em,
    [ITEM_NANAB_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Mago_Em,
    [ITEM_WEPEAR_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Wepear_Em,
    [ITEM_PINAP_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Iapapa_Em,
    [ITEM_POMEG_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Pomeg_Em,
    [ITEM_KELPSY_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Kelpsy_Em,
    [ITEM_QUALOT_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Wepear_Em,
    [ITEM_HONDEW_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Hondew_Em,
    [ITEM_GREPA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Grepa_Em,
    [ITEM_TAMATO_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Tamato_Em,
    [ITEM_CORNN_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Cornn_Em,
    [ITEM_MAGOST_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Pomeg_Em,
    [ITEM_RABUTA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Rabuta_Em,
    [ITEM_NOMEL_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Nomel_Em,
    [ITEM_SPELON_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Spelon_Em,
    [ITEM_PAMTRE_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Pamtre_Em,
    [ITEM_WATMEL_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Rabuta_Em,
    [ITEM_DURIN_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Durin_Em,
    [ITEM_BELUE_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Hondew_Em,
    [ITEM_CHILAN_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Grepa_Em,
    [ITEM_OCCA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Occa_Em,
    [ITEM_PASSHO_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Cornn_Em,
    [ITEM_WACAN_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Razz_Em,
    [ITEM_RINDO_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Tamato_Em,
    [ITEM_YACHE_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Yache_Em,
    [ITEM_CHOPLE_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Chople_Em,
    [ITEM_KEBIA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Kebia_Em,
    [ITEM_SHUCA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Shuca_Em,
    [ITEM_COBA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Rawst_Em,
    [ITEM_PAYAPA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Payapa_Em,
    [ITEM_TANGA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Tanga_Em,
    [ITEM_CHARTI_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Lansat_Em,
    [ITEM_KASIB_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Kasib_Em,
    [ITEM_HABAN_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Haban_Em,
    [ITEM_COLBUR_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Colbur_Em,
    [ITEM_BABIRI_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Liechi_Em,
    [ITEM_ROSELI_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Roseli_Em,
    [ITEM_LIECHI_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Liechi_Em,
    [ITEM_GANLON_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Hondew_Em,
    [ITEM_SALAC_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Aguav_Em,
    [ITEM_PETAYA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Pomeg_Em,
    [ITEM_APICOT_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Grepa_Em,
    [ITEM_LANSAT_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Lansat_Em,
    [ITEM_STARF_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Cornn_Em,
    [ITEM_ENIGMA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Durin_Em,
    [ITEM_MICLE_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Micle_Em,
    [ITEM_CUSTAP_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Custap_Em,
    [ITEM_JABOCA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Jaboca_Em,
    [ITEM_ROWAP_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Rowap_Em,
    [ITEM_KEE_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Pecha_Em,
    [ITEM_MARANGA_BERRY - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Occa_Em,
    [ITEM_ENIGMA_BERRY_E_READER - FIRST_BERRY_INDEX] = gBerryTreePaletteSlotTable_Durin_Em,
};
