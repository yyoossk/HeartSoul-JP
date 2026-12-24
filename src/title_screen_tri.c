#include "global.h"
#include "title_screen.h"
#include "berry_fix_program.h"
#include "clear_save_data_menu.h"
#include "event_data.h"
#include "gpu_regs.h"
#include "intro.h"
#include "m4a.h"
#include "main.h"
#include "main_menu.h"
#include "palette.h"
#include "reset_rtc_screen.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "task.h"
#include "constants/rgb.h"
#include "constants/songs.h"

// ポケットモンスター トライの タイトル画面
//  BG0: タイトルの え（240いろ・8bpp）  BG1: PUSH START BUTTON（パレット15・てんめつ）
//  え の データは tools_ja/title_tri/make_title.py で つくる

#if IS_HNS

static const u16 sTriBgTiles[] = INCBIN_U16("graphics/title_screen/tri/bg_tiles.raw");
static const u16 sTriBgMap[] = INCBIN_U16("graphics/title_screen/tri/bg_map.raw");
static const u16 sTriBgPal[] = INCBIN_U16("graphics/title_screen/tri/bg_pal.raw");
static const u16 sTriPushTiles[] = INCBIN_U16("graphics/title_screen/tri/push_tiles.raw");
static const u16 sTriPushMap[] = INCBIN_U16("graphics/title_screen/tri/push_map.raw");
static const u16 sTriPushPal[] = INCBIN_U16("graphics/title_screen/tri/push_pal.raw");

#define CLEAR_SAVE_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON | DPAD_UP)
#define RESET_RTC_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON | DPAD_LEFT)
#define BERRY_UPDATE_BUTTON_COMBO (B_BUTTON | SELECT_BUTTON)

#define tCounter data[0]

static void MainCB2_Tri(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void VBlankCB_Tri(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

static void CB2_TriGoToMainMenu(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitMainMenu);
}

static void CB2_TriGoToCopyrightScreen(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitCopyrightScreenAfterTitleScreen);
}

static void CB2_TriGoToClearSaveDataScreen(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitClearSaveDataScreen);
}

static void CB2_TriGoToResetRtcScreen(void)
{
    if (!UpdatePaletteFade())
        SetMainCallback2(CB2_InitResetRtcScreen);
}

static void CB2_TriGoToBerryFixScreen(void)
{
    if (!UpdatePaletteFade())
    {
        m4aMPlayAllStop();
        SetMainCallback2(CB2_InitBerryFixProgram);
    }
}

static void Task_TitleScreenTri(u8 taskId)
{
    u16 dispcnt = DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON | DISPCNT_OBJ_ON;

    // PUSH START BUTTON は 32フレーム だして 16フレーム けす
    if ((gTasks[taskId].tCounter % 48) < 32)
        dispcnt |= DISPCNT_BG1_ON;
    SetGpuReg(REG_OFFSET_DISPCNT, dispcnt);
    gTasks[taskId].tCounter++;

    if (gPaletteFade.active)
        return;

    if (JOY_NEW(A_BUTTON) || JOY_NEW(START_BUTTON))
    {
        FadeOutBGM(4);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_WHITEALPHA);
        SetMainCallback2(CB2_TriGoToMainMenu);
    }
    else if (JOY_HELD(CLEAR_SAVE_BUTTON_COMBO) == CLEAR_SAVE_BUTTON_COMBO)
    {
        SetMainCallback2(CB2_TriGoToClearSaveDataScreen);
    }
    else if (JOY_HELD(RESET_RTC_BUTTON_COMBO) == RESET_RTC_BUTTON_COMBO && CanResetRTC() == TRUE)
    {
        FadeOutBGM(4);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        SetMainCallback2(CB2_TriGoToResetRtcScreen);
    }
    else if (JOY_HELD(BERRY_UPDATE_BUTTON_COMBO) == BERRY_UPDATE_BUTTON_COMBO)
    {
        FadeOutBGM(4);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
        SetMainCallback2(CB2_TriGoToBerryFixScreen);
    }
    else if ((gMPlayInfo_BGM.status & 0xFFFF) == 0)
    {
        BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_WHITEALPHA);
        SetMainCallback2(CB2_TriGoToCopyrightScreen);
    }
}

void CB2_InitTitleScreenTri(void)
{
    switch (gMain.state)
    {
    default:
    case 0:
        SetVBlankCallback(NULL);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        SetGpuReg(REG_OFFSET_BLDCNT, 0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 0);
        SetGpuReg(REG_OFFSET_BG0CNT, 0);
        SetGpuReg(REG_OFFSET_BG1CNT, 0);
        SetGpuReg(REG_OFFSET_BG2CNT, 0);
        SetGpuReg(REG_OFFSET_BG3CNT, 0);
        SetGpuReg(REG_OFFSET_BG0HOFS, 0);
        SetGpuReg(REG_OFFSET_BG0VOFS, 0);
        SetGpuReg(REG_OFFSET_BG1HOFS, 0);
        SetGpuReg(REG_OFFSET_BG1VOFS, 0);
        DmaFill16(3, 0, (void *)VRAM, VRAM_SIZE);
        DmaFill32(3, 0, (void *)OAM, OAM_SIZE);
        DmaFill16(3, 0, (void *)PLTT, PLTT_SIZE);
        ResetPaletteFade();
        gMain.state = 1;
        break;
    case 1:
        DmaCopy16(3, sTriBgTiles, (void *)BG_CHAR_ADDR(0), sizeof(sTriBgTiles));
        DmaCopy16(3, sTriBgMap, (void *)BG_SCREEN_ADDR(30), sizeof(sTriBgMap));
        DmaCopy16(3, sTriPushTiles, (void *)BG_CHAR_ADDR(3), sizeof(sTriPushTiles));
        DmaCopy16(3, sTriPushMap, (void *)BG_SCREEN_ADDR(31), sizeof(sTriPushMap));
        LoadPalette(sTriBgPal, BG_PLTT_ID(0), sizeof(sTriBgPal));
        LoadPalette(sTriPushPal, BG_PLTT_ID(15), sizeof(sTriPushPal));
        ScanlineEffect_Stop();
        ResetTasks();
        ResetSpriteData();
        FreeAllSpritePalettes();
        gMain.state = 2;
        break;
    case 2:
        CreateTask(Task_TitleScreenTri, 0);
        gMain.state = 3;
        break;
    case 3:
        BeginNormalPaletteFade(PALETTES_ALL, 1, 16, 0, RGB_WHITEALPHA);
        SetVBlankCallback(VBlankCB_Tri);
        gMain.state = 4;
        break;
    case 4:
        SetGpuReg(REG_OFFSET_BG0CNT, BGCNT_PRIORITY(1) | BGCNT_CHARBASE(0) | BGCNT_SCREENBASE(30) | BGCNT_256COLOR | BGCNT_TXT256x256);
        SetGpuReg(REG_OFFSET_BG1CNT, BGCNT_PRIORITY(0) | BGCNT_CHARBASE(3) | BGCNT_SCREENBASE(31) | BGCNT_16COLOR | BGCNT_TXT256x256);
        // もとの タイトル画面と おなじ ウィンドウの せってい にして おく（このあとの 画面が この あたいを つかう）
        SetGpuReg(REG_OFFSET_WIN0H, 0);
        SetGpuReg(REG_OFFSET_WIN0V, 0);
        SetGpuReg(REG_OFFSET_WIN1H, 0);
        SetGpuReg(REG_OFFSET_WIN1V, 0);
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG_ALL | WININ_WIN0_OBJ | WININ_WIN1_BG_ALL | WININ_WIN1_OBJ);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG_ALL | WINOUT_WIN01_OBJ | WINOUT_WINOBJ_ALL);
        EnableInterrupts(INTR_FLAG_VBLANK);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_MODE_0 | DISPCNT_OBJ_1D_MAP | DISPCNT_BG0_ON | DISPCNT_OBJ_ON);
        m4aSongNumStart(MUS_HG_TITLE, FlagGet(FLAG_SYS_GBS_ENABLED));
        gMain.state = 5;
        break;
    case 5:
        if (!UpdatePaletteFade())
            SetMainCallback2(MainCB2_Tri);
        break;
    }
}

#endif // IS_HNS
