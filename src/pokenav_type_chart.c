#include "global.h"
#if IS_HNS
// HnS JP: ポケギアの「タイプ」— タイプの あいしょうを みる
#include "pokenav.h"
#include "window.h"
#include "bg.h"
#include "menu.h"
#include "sound.h"
#include "palette.h"
#include "gpu_regs.h"
#include "text.h"
#include "string_util.h"
#include "text_window.h"
#include "battle_main.h"
#include "battle_util.h"
#include "constants/songs.h"

#define TC_FRAME_BASE_TILE 450
#define TC_FRAME_PALETTE   4
#define TC_TEXT_PALETTE    5
#define TC_WIN_WIDTH       28
#define TC_WIN_HEIGHT      16
#define TC_LINE_HEIGHT     16
#define TC_LABEL_WIDTH     56
#define TC_MAX_LINES       8
#define TC_LINE_BUF        64

enum
{
    TC_FUNC_NONE,
    TC_FUNC_REDRAW,
    TC_FUNC_EXIT,
};

struct Pokenav_TypeChart
{
    u32 (*callback)(void);
    u8 typeIndex;
    u8 defending;
};

struct Pokenav_TypeChartGfx
{
    bool32 (*isTaskActiveCB)(void);
    u32 loopedTaskId;
    u16 windowId;
    u16 bgTilemapBuffer1[BG_SCREEN_SIZE / 2];
};

static u32 HandleTypeChartInput(void);
static u32 GetExitTypeChartMenuId(void);
static u32 LoopedTask_OpenTypeChart(s32 state);
static u32 LoopedTask_RedrawTypeChart(s32 state);
static u32 LoopedTask_ExitTypeChart(s32 state);
static bool32 GetCurrentTypeChartLoopedTaskActive(void);
static void DrawTypeChart(struct Pokenav_TypeChartGfx *gfx, struct Pokenav_TypeChart *chart);

static const LoopedTask sTypeChartLoopTaskFuncs[] =
{
    [TC_FUNC_NONE]   = NULL,
    [TC_FUNC_REDRAW] = LoopedTask_RedrawTypeChart,
    [TC_FUNC_EXIT]   = LoopedTask_ExitTypeChart,
};

static const struct BgTemplate sTypeChartBgTemplates[] =
{
    {
        .bg = 1,
        // ソウルフレイム: タイルは　charBase 2 へ（まえは　3 で、まどの　タイル 448こと　わくの　タイルが
        // マップ（0x1F）と　かさなり、まわりの　わくが　くずれて　いた）
        .charBaseIndex = 2,
        .mapBaseIndex = 0x1F,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 1,
        .baseTile = 0
    },
};

static const struct WindowTemplate sTypeChartWindowTemplate =
{
    .bg = 1,
    .tilemapLeft = 1,
    .tilemapTop = 1,
    .width = TC_WIN_WIDTH,
    .height = TC_WIN_HEIGHT,
    .paletteNum = TC_TEXT_PALETTE,
    .baseBlock = 1,
};

static const u8 sTextColors_Normal[] = {TEXT_COLOR_WHITE, TEXT_COLOR_DARK_GRAY, TEXT_COLOR_LIGHT_GRAY};
static const u8 sTextColors_Guide[]  = {2, 1, TEXT_COLOR_DARK_GRAY};
static const u8 sTextColors_Red[]    = {TEXT_COLOR_WHITE, TEXT_COLOR_RED, TEXT_COLOR_LIGHT_RED};
static const u8 sTextColors_Blue[]   = {TEXT_COLOR_WHITE, TEXT_COLOR_BLUE, TEXT_COLOR_LIGHT_BLUE};
static const u8 sTextColors_Gray[]   = {TEXT_COLOR_WHITE, TEXT_COLOR_LIGHT_GRAY, TEXT_COLOR_WHITE};

// ならびは ずかんと おなじ
static const u8 sChartTypes[] =
{
    TYPE_NORMAL, TYPE_FIRE, TYPE_WATER, TYPE_ELECTRIC, TYPE_GRASS, TYPE_ICE,
    TYPE_FIGHTING, TYPE_POISON, TYPE_GROUND, TYPE_FLYING, TYPE_PSYCHIC, TYPE_BUG,
    TYPE_ROCK, TYPE_GHOST, TYPE_DRAGON, TYPE_DARK, TYPE_STEEL, TYPE_FAIRY,
};

static u32 GetNumChartTypes(void)
{
    if (gSaveBlock3Ptr->challengeSettings.tx_Mode_Fairy_Types == 0)
        return ARRAY_COUNT(sChartTypes) - 1; // フェアリーなし
    return ARRAY_COUNT(sChartTypes);
}

bool32 PokenavCallback_Init_TypeChart(void)
{
    struct Pokenav_TypeChart *chart = AllocSubstruct(POKENAV_SUBSTRUCT_TYPE_CHART, sizeof(struct Pokenav_TypeChart));
    if (!chart)
        return FALSE;

    chart->callback = HandleTypeChartInput;
    chart->typeIndex = 0;
    chart->defending = FALSE;
    return TRUE;
}

u32 GetTypeChartCallback(void)
{
    struct Pokenav_TypeChart *chart = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART);
    return chart->callback();
}

void FreeTypeChartSubstruct1(void)
{
    FreePokenavSubstruct(POKENAV_SUBSTRUCT_TYPE_CHART);
}

static u32 HandleTypeChartInput(void)
{
    struct Pokenav_TypeChart *chart = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART);
    u32 count = GetNumChartTypes();

    if (JOY_NEW(B_BUTTON))
    {
        PlaySE(SE_SELECT);
        chart->callback = GetExitTypeChartMenuId;
        return TC_FUNC_EXIT;
    }
    if (JOY_REPEAT(DPAD_RIGHT))
    {
        chart->typeIndex = (chart->typeIndex + 1) % count;
        PlaySE(SE_SELECT);
        return TC_FUNC_REDRAW;
    }
    if (JOY_REPEAT(DPAD_LEFT))
    {
        chart->typeIndex = (chart->typeIndex + count - 1) % count;
        PlaySE(SE_SELECT);
        return TC_FUNC_REDRAW;
    }
    if (JOY_NEW(DPAD_UP | DPAD_DOWN | A_BUTTON))
    {
        chart->defending ^= 1;
        PlaySE(SE_SELECT);
        return TC_FUNC_REDRAW;
    }
    return TC_FUNC_NONE;
}

static u32 GetExitTypeChartMenuId(void)
{
    return POKENAV_MAIN_MENU_CURSOR_ON_TYPE_CHART;
}

bool32 OpenPokenavTypeChart(void)
{
    struct Pokenav_TypeChartGfx *gfx = AllocSubstruct(POKENAV_SUBSTRUCT_TYPE_CHART_GFX, sizeof(struct Pokenav_TypeChartGfx));
    if (!gfx)
        return FALSE;

    gfx->windowId = WINDOW_NONE;
    gfx->loopedTaskId = CreateLoopedTask(LoopedTask_OpenTypeChart, 1);
    gfx->isTaskActiveCB = GetCurrentTypeChartLoopedTaskActive;
    return TRUE;
}

void CreateTypeChartLoopedTask(s32 index)
{
    struct Pokenav_TypeChartGfx *gfx = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART_GFX);
    gfx->loopedTaskId = CreateLoopedTask(sTypeChartLoopTaskFuncs[index], 1);
    gfx->isTaskActiveCB = GetCurrentTypeChartLoopedTaskActive;
}

bool32 IsTypeChartLoopedTaskActive(void)
{
    struct Pokenav_TypeChartGfx *gfx = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART_GFX);
    return gfx->isTaskActiveCB();
}

void FreeTypeChartSubstruct2(void)
{
    struct Pokenav_TypeChartGfx *gfx = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART_GFX);
    if (gfx->windowId != WINDOW_NONE)
        RemoveWindow(gfx->windowId);
    FreePokenavSubstruct(POKENAV_SUBSTRUCT_TYPE_CHART_GFX);
}

static bool32 GetCurrentTypeChartLoopedTaskActive(void)
{
    struct Pokenav_TypeChartGfx *gfx = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART_GFX);
    return IsLoopedTaskActive(gfx->loopedTaskId);
}

static u32 LoopedTask_OpenTypeChart(s32 state)
{
    struct Pokenav_TypeChartGfx *gfx = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART_GFX);
    struct Pokenav_TypeChart *chart = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART);

    switch (state)
    {
    case 0:
        InitBgTemplates(sTypeChartBgTemplates, ARRAY_COUNT(sTypeChartBgTemplates));
        ChangeBgX(1, 0, BG_COORD_SET);
        ChangeBgY(1, 0, BG_COORD_SET);
        BgDmaFill(1, 0, 0, 1);
        SetBgTilemapBuffer(1, gfx->bgTilemapBuffer1);
        FillBgTilemapBufferRect_Palette0(1, 0, 0, 0, 32, 20);
        CopyBgTilemapBufferToVram(1);
        return LT_INC_AND_PAUSE;
    case 1:
        if (FreeTempTileDataBuffersIfPossible())
            return LT_PAUSE;
        gfx->windowId = AddWindow(&sTypeChartWindowTemplate);
        LoadPalette(gStandardMenuPalette, BG_PLTT_ID(TC_TEXT_PALETTE), PLTT_SIZE_4BPP);
        LoadUserWindowBorderGfx(gfx->windowId, TC_FRAME_BASE_TILE, BG_PLTT_ID(TC_FRAME_PALETTE));
        DrawStdFrameWithCustomTileAndPalette(gfx->windowId, FALSE, TC_FRAME_BASE_TILE, TC_FRAME_PALETTE);
        PutWindowTilemap(gfx->windowId);
        DrawTypeChart(gfx, chart);
        CopyBgTilemapBufferToVram(1);
        ShowBg(0);
        ShowBg(1);
        HideBg(2);
        HideBg(3);  // BG3 は　BG1 と　おなじ　マップ（0x1F）を　つかうので　だすと　わくの　そとに　ゴミが　でる
        PokenavFadeScreen(POKENAV_FADE_FROM_BLACK);
        return LT_INC_AND_PAUSE;
    case 2:
        if (IsPaletteFadeActive())
            return LT_PAUSE;
        break;
    }
    return LT_FINISH;
}

static u32 LoopedTask_RedrawTypeChart(s32 state)
{
    struct Pokenav_TypeChartGfx *gfx = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART_GFX);
    struct Pokenav_TypeChart *chart = GetSubstructPtr(POKENAV_SUBSTRUCT_TYPE_CHART);
    DrawTypeChart(gfx, chart);
    return LT_FINISH;
}

static u32 LoopedTask_ExitTypeChart(s32 state)
{
    switch (state)
    {
    case 0:
        PokenavFadeScreen(POKENAV_FADE_TO_BLACK);
        return LT_INC_AND_PAUSE;
    case 1:
        if (IsPaletteFadeActive())
            return LT_PAUSE;
        ShowBg(0);
        SetLeftHeaderSpritesInvisibility();
        SlideMenuHeaderDown();
        return LT_INC_AND_PAUSE;
    case 2:
        if (MainMenuLoopedTaskIsBusy())
            return LT_PAUSE;
        HideBg(1);
        HideBg(2);
        HideBg(3);
        return LT_INC_AND_PAUSE;
    }
    return LT_FINISH;
}

// ばいりつ（×4096）ごとに あつめる
static u32 CollectTypes(u8 baseType, bool32 defending, uq4_12_t want, u8 *out)
{
    u32 i, n = 0, count = GetNumChartTypes();
    for (i = 0; i < count; i++)
    {
        uq4_12_t mod = defending ? GetTypeModifier(sChartTypes[i], baseType) : GetTypeModifier(baseType, sChartTypes[i]);
        if (want == UQ_4_12(2.0) ? (mod > UQ_4_12(1.0)) : (want == UQ_4_12(0.0) ? (mod == UQ_4_12(0.0)) : (mod > UQ_4_12(0.0) && mod < UQ_4_12(1.0))))
            out[n++] = sChartTypes[i];
    }
    return n;
}

// ラベルと タイプの ならびを かく。つかった ぎょうの かずを かえす
static u32 PrintCategory(u32 windowId, u32 line, const u8 *label, const u8 *colors, const u8 *types, u32 n)
{
    u8 buf[TC_LINE_BUF];
    u32 i, x, maxWidth = TC_WIN_WIDTH * 8 - TC_LABEL_WIDTH - 4;
    u32 used = 1;

    if (line >= TC_MAX_LINES - 1)
        return 0;
    AddTextPrinterParameterized3(windowId, FONT_NORMAL, 2, line * TC_LINE_HEIGHT + 1, colors, TEXT_SKIP_DRAW, label);
    if (n == 0)
    {
        AddTextPrinterParameterized3(windowId, FONT_NORMAL, TC_LABEL_WIDTH, line * TC_LINE_HEIGHT + 1, sTextColors_Gray, TEXT_SKIP_DRAW, COMPOUND_STRING("ー"));
        return 1;
    }
    buf[0] = EOS;
    x = 0;
    for (i = 0; i < n; i++)
    {
        const u8 *name = gTypesInfo[types[i]].name;
        u32 w = GetStringWidth(FONT_NORMAL, name, 0) + 6;
        if (x != 0 && x + w > maxWidth)
        {
            AddTextPrinterParameterized3(windowId, FONT_NORMAL, TC_LABEL_WIDTH, line * TC_LINE_HEIGHT + 1, sTextColors_Normal, TEXT_SKIP_DRAW, buf);
            line++;
            used++;
            if (line >= TC_MAX_LINES - 1)
                return used - 1;
            buf[0] = EOS;
            x = 0;
        }
        if (x != 0)
            StringAppend(buf, COMPOUND_STRING(" "));
        StringAppend(buf, name);
        x += w;
    }
    AddTextPrinterParameterized3(windowId, FONT_NORMAL, TC_LABEL_WIDTH, line * TC_LINE_HEIGHT + 1, sTextColors_Normal, TEXT_SKIP_DRAW, buf);
    return used;
}

static void DrawTypeChart(struct Pokenav_TypeChartGfx *gfx, struct Pokenav_TypeChart *chart)
{
    u8 types[NUMBER_OF_MON_TYPES];
    u8 title[TC_LINE_BUF];
    u32 n, line;
    u8 baseType;
    u32 windowId = gfx->windowId;

    if (chart->typeIndex >= GetNumChartTypes())
        chart->typeIndex = 0;
    baseType = sChartTypes[chart->typeIndex];

    FillWindowPixelBuffer(windowId, PIXEL_FILL(1));

    // 1ぎょうめ：◀ ほのお ▶ と こうげき／ぼうぎょ
    StringCopy(title, COMPOUND_STRING("{LEFT_ARROW_2}"));
    StringAppend(title, gTypesInfo[baseType].name);
    StringAppend(title, COMPOUND_STRING("{RIGHT_ARROW_2}"));
    AddTextPrinterParameterized3(windowId, FONT_NORMAL, 2, 1, sTextColors_Blue, TEXT_SKIP_DRAW, title);
    AddTextPrinterParameterized3(windowId, FONT_NORMAL, 88, 1, sTextColors_Normal, TEXT_SKIP_DRAW,
        chart->defending ? COMPOUND_STRING("が　こうげきを　うけると")
                         : COMPOUND_STRING("の　わざで　こうげきすると"));

    line = 1;
    n = CollectTypes(baseType, chart->defending, UQ_4_12(2.0), types);
    line += PrintCategory(windowId, line, COMPOUND_STRING("ばつぐん"), sTextColors_Red, types, n);
    n = CollectTypes(baseType, chart->defending, UQ_4_12(0.5), types);
    line += PrintCategory(windowId, line, COMPOUND_STRING("いまひとつ"), sTextColors_Blue, types, n);
    n = CollectTypes(baseType, chart->defending, UQ_4_12(0.0), types);
    line += PrintCategory(windowId, line, COMPOUND_STRING("こうかなし"), sTextColors_Normal, types, n);

    // ボタンの アイコンは こい 色の 上でないと 見えないので、そうさの ぎょうだけ 地を こくする
    FillWindowPixelRect(windowId, PIXEL_FILL(2), 0, (TC_MAX_LINES - 1) * TC_LINE_HEIGHT + 2,
        GetWindowAttribute(windowId, WINDOW_WIDTH) * 8, GetWindowAttribute(windowId, WINDOW_HEIGHT) * 8 - (TC_MAX_LINES - 1) * TC_LINE_HEIGHT - 2);
    AddTextPrinterParameterized3(windowId, FONT_SMALL, 2, (TC_MAX_LINES - 1) * TC_LINE_HEIGHT + 3, sTextColors_Guide, TEXT_SKIP_DRAW,
        COMPOUND_STRING("{DPAD_LEFTRIGHT}タイプを　かえる　{DPAD_UPDOWN}{A_BUTTON}こうげき／ぼうぎょ　{B_BUTTON}もどる"));
    CopyWindowToVram(windowId, COPYWIN_FULL);
}
#endif // IS_HNS
