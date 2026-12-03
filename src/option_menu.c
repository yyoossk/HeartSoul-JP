#include "global.h"
#include "option_menu.h"
#include "bg.h"
#include "gpu_regs.h"
#include "international_string_util.h"
#include "list_menu.h"
#include "main.h"
#include "malloc.h"
#include "menu.h"
#include "palette.h"
#include "scanline_effect.h"
#include "sound.h"
#include "sprite.h"
#include "string_util.h"
#include "strings.h"
#include "task.h"
#include "text.h"
#include "text_window.h"
#include "window.h"
#include "gba/m4a_internal.h"
#include "constants/rgb.h"
#include "constants/songs.h"
#include "event_data.h"
#include "constants/flags.h"
#include "clock.h"
#include "wallclock.h"

// =============================================================================
// Tab definitions
// =============================================================================

enum {
    TAB_MAIN,
    TAB_BATTLE,
    TAB_SOUND,
    TAB_COUNT,
};

// =============================================================================
// Per-tab item enums
// =============================================================================

enum {
    ITEM_MAIN_TEXTSPEED,
    ITEM_MAIN_BATTLESCENE,
    ITEM_MAIN_BATTLESTYLE,
    ITEM_MAIN_BUTTONMODE,
    ITEM_MAIN_FOLLOWER,
    ITEM_MAIN_LARGE_FOLLOWER,
    ITEM_MAIN_AUTORUN,
    ITEM_MAIN_AUTORUN_SURF,
    ITEM_MAIN_FISHING,
    ITEM_MAIN_FASTER_JOY,
    ITEM_MAIN_SAVE_WAIT,
    ITEM_MAIN_UNIT_TYPE,
    ITEM_MAIN_MATCHCALL,
    ITEM_MAIN_TIMEOFDAY,
    ITEM_MAIN_WEEKDAY,
    ITEM_MAIN_CLOCK,
    ITEM_MAIN_FIELD_CONFIRM,
    ITEM_MAIN_DEXNAV_UNSEEN,
    ITEM_MAIN_POKEGEAR_SKIN,
    ITEM_MAIN_FRAMETYPE,
    ITEM_MAIN_COUNT,
};

enum {
    ITEM_BATTLE_FAST_INTRO,
    ITEM_BATTLE_FAST_BATTLES,
    ITEM_BATTLE_NEW_BACKGROUNDS,
    ITEM_BATTLE_NEW_BATTLEUI,
    ITEM_BATTLE_BALL_PROMPT,
    ITEM_BATTLE_RUN_TYPE,
    ITEM_BATTLE_LR_RUN,
    ITEM_BATTLE_LEVEL_CAP,
    ITEM_BATTLE_NICKNAME,
    ITEM_BATTLE_RETRY,
    ITEM_BATTLE_COUNT,
};

enum {
    ITEM_SOUND_SOUND,
    ITEM_SOUND_MUSIC,
    ITEM_SOUND_BIKE_MUSIC,
    ITEM_SOUND_SURF_MUSIC,
    ITEM_SOUND_COUNT,
};

#define MAX_ITEMS_PER_TAB 24
#define ITEMS_VISIBLE 5
#define Y_DIFF 16

// =============================================================================
// Menu item descriptor
// =============================================================================

struct OptionMenuItem
{
    const u8 *name;
    const u8 *const *descriptions;
    u8 numChoices;
    const u8 *const *choiceNames;
};

// =============================================================================
// EWRAM state
// =============================================================================

struct OptionMenuState
{
    u8 currentTab;
    u8 listTaskId;
    u8 arrowTaskId;
    u16 scrollOffset[TAB_COUNT];
    u16 selectedRow[TAB_COUNT];
    u8 selections[TAB_COUNT * MAX_ITEMS_PER_TAB];
};

static EWRAM_DATA struct OptionMenuState *sMenu = NULL;

// =============================================================================
// Window / BG templates
// =============================================================================

enum {
    WIN_TOPBAR,
    WIN_OPTIONS,
    WIN_DESCRIPTION,
};

static const struct WindowTemplate sWinTemplates[] = {
    [WIN_TOPBAR] = {
        .bg = 1,
        .tilemapLeft = 0,
        .tilemapTop = 0,
        .width = 30,
        .height = 2,
        .paletteNum = 1,
        .baseBlock = 2,
    },
    [WIN_OPTIONS] = {
        .bg = 0,
        .tilemapLeft = 2,
        .tilemapTop = 3,
        .width = 26,
        .height = 10,
        .paletteNum = 1,
        .baseBlock = 62,
    },
    [WIN_DESCRIPTION] = {
        .bg = 1,
        .tilemapLeft = 2,
        .tilemapTop = 15,
        .width = 26,
        .height = 4,
        .paletteNum = 1,
        .baseBlock = 500,
    },
    DUMMY_WIN_TEMPLATE,
};

static const struct BgTemplate sBgTemplates[] = {
    {
        .bg = 0,
        .charBaseIndex = 1,
        .mapBaseIndex = 30,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 1,
        .baseTile = 0,
    },
    {
        .bg = 1,
        .charBaseIndex = 1,
        .mapBaseIndex = 31,
        .screenSize = 0,
        .paletteMode = 0,
        .priority = 0,
        .baseTile = 0,
    },
};

static const u16 sBgPal[] = {RGB(14, 20, 24)};
static const u16 sTextPal[] = INCBIN_U16("graphics/interface/option_menu_text_custom.gbapal");

#define TILE_TOP_CORNER_L 0x1A2
#define TILE_TOP_EDGE     0x1A3
#define TILE_TOP_CORNER_R 0x1A4
#define TILE_LEFT_EDGE    0x1A5
#define TILE_RIGHT_EDGE   0x1A7
#define TILE_BOT_CORNER_L 0x1A8
#define TILE_BOT_EDGE     0x1A9
#define TILE_BOT_CORNER_R 0x1AA

#define TEXT_COLOR_OPTIONS_WHITE              1
#define TEXT_COLOR_OPTIONS_GRAY_FG            2
#define TEXT_COLOR_OPTIONS_GRAY_SHADOW        3
#define TEXT_COLOR_OPTIONS_GRAY_LIGHT_FG      4
#define TEXT_COLOR_OPTIONS_ORANGE_FG          5
#define TEXT_COLOR_OPTIONS_ORANGE_SHADOW      6
#define TEXT_COLOR_OPTIONS_RED_FG             7
#define TEXT_COLOR_OPTIONS_RED_SHADOW         8
#define TEXT_COLOR_OPTIONS_GREEN_FG           9
#define TEXT_COLOR_OPTIONS_GREEN_SHADOW      10
#define TEXT_COLOR_OPTIONS_GREEN_DARK_FG     11
#define TEXT_COLOR_OPTIONS_GREEN_DARK_SHADOW 12
#define TEXT_COLOR_OPTIONS_RED_DARK_FG       13
#define TEXT_COLOR_OPTIONS_RED_DARK_SHADOW   14

// =============================================================================
// Choice strings
// =============================================================================

static const u8 *const sChoices_OnOff[] = {
    COMPOUND_STRING("オン"),
    COMPOUND_STRING("オフ"),
};

static const u8 *const sChoices_ShiftSet[] = {
    COMPOUND_STRING("いれかえ"),
    COMPOUND_STRING("かちぬき"),
};

static const u8 *const sChoices_MonoStereo[] = {
    COMPOUND_STRING("モノラル"),
    COMPOUND_STRING("ステレオ"),
};

static const u8 *const sChoices_ButtonMode[] = {
    COMPOUND_STRING("ノーマル"),
    COMPOUND_STRING("LR"),
    COMPOUND_STRING("LでA"),
};

static const u8 *const sChoices_TextSpeed[] = {
    COMPOUND_STRING("おそい"),
    COMPOUND_STRING("ふつう"),
    COMPOUND_STRING("はやい"),
    COMPOUND_STRING("さいそく"),
};

static const u8 *const sChoices_MetricImperial[] = {
    COMPOUND_STRING("メートル"),
    COMPOUND_STRING("ヤード"),
};

static const u8 *const sChoices_OldModern[] = {
    COMPOUND_STRING("むかし"),
    COMPOUND_STRING("いま"),
};

static const u8 *const sChoices_Gen3Gen4[] = {
    COMPOUND_STRING("3せだい"),
    COMPOUND_STRING("4せだい"),
};

static const u8 *const sChoices_RunType[] = {
    COMPOUND_STRING("なし"),
    COMPOUND_STRING("{L_BUTTON}{R_BUTTON}{A_BUTTON}で　にげる"),
    COMPOUND_STRING("{B_BUTTON}で　カーソル"),
    COMPOUND_STRING("{B_BUTTON}で　にげる"),
};

static const u8 sText_TopBar_Left[]  = _("{L_BUTTON}");
static const u8 sText_TopBar_Right[] = _("{R_BUTTON}");

// =============================================================================
// Frame type — special: draws "TYPE  N" instead of choice text
// =============================================================================

// numChoices = 0 signals special handling; we use WINDOW_FRAMES_COUNT for cycling
#define FRAME_TYPE_SPECIAL 0

// =============================================================================
// Descriptions
// =============================================================================

static const u8 sText_Desc_TextSpeed[] = _("はなしの　はやさを\n4つから　えらびます");
static const u8 *const sDesc_TextSpeed[] = {
    sText_Desc_TextSpeed,
    sText_Desc_TextSpeed,
    sText_Desc_TextSpeed,
    sText_Desc_TextSpeed,
};
static const u8 *const sDesc_BattleScene[] = {
    COMPOUND_STRING("ポケモンと　わざの\nアニメーションを　みせます"),
    COMPOUND_STRING("ポケモンと　わざの\nアニメーションを　とばします"),
};
static const u8 *const sDesc_BattleStyle[] = {
    COMPOUND_STRING("あいてを　たおしたあと\nポケモンを　いれかえられます"),
    COMPOUND_STRING("あいてを　たおしても\nいれかえは　できません"),
};
static const u8 *const sDesc_ButtonMode[] = {
    COMPOUND_STRING("すべての　ボタンが\nふつうに　はたらきます"),
    COMPOUND_STRING("いちぶの　がめんで　LとRが\nひだりと　みぎに　なります"),
    COMPOUND_STRING("Lボタンが　Aボタンの\nかわりに　なります"),
};
static const u8 *const sDesc_Follower[] = {
    COMPOUND_STRING("てもちの　せんとうの\nポケモンが　ついてきます"),
    COMPOUND_STRING("ひとりで　あるきます"),
};
static const u8 *const sDesc_LargeFollower[] = {
    COMPOUND_STRING("おおきな　ポケモンも　ついてくる\nがめんが　みだれる　ことあり"),
    COMPOUND_STRING("おおきな　ポケモンは\nついてきません　おすすめ"),
};
static const u8 *const sDesc_Autorun[] = {
    COMPOUND_STRING("Bを　おさなくても\nはしります"),
    COMPOUND_STRING("Bを　おしている　あいだ\nはしります"),
};
static const u8 *const sDesc_AutorunSurf[] = {
    COMPOUND_STRING("Bを　おさなくても\nはやく　なみのりします"),
    COMPOUND_STRING("Bを　おしている　あいだ\nはやく　なみのりします"),
};
static const u8 *const sDesc_Fishing[] = {
    COMPOUND_STRING("つりで　じどうで\nひきあげます"),
    COMPOUND_STRING("つりで　じぶんで\nひきあげます"),
};
static const u8 *const sDesc_FasterJoy[] = {
    COMPOUND_STRING("ジョーイさんが\nはやく　かいふく　します"),
    COMPOUND_STRING("ジョーイさんが　いつもどおりに\nかいふく　します"),
};
static const u8 *const sDesc_SaveWait[] = {
    COMPOUND_STRING("RetroArchで　こわれないように\nレポートの　あと　10びょう　まちます"),
    COMPOUND_STRING("レポートを　かいたら\nすぐに　おわります"),
};
static const u8 *const sChoices_DexNavUnseen[] = {
    COMPOUND_STRING("？"),
    COMPOUND_STRING("みせる"),
};
static const u8 *const sDesc_DexNavUnseen[] = {
    COMPOUND_STRING("でるポケモンで　まだ　みていない\nポケモンを　？で　かくします"),
    COMPOUND_STRING("でるポケモンで　まだ　みていない\nポケモンも　すがたと　なまえを　みせます"),
};
static const u8 *const sDesc_UnitType[] = {
    COMPOUND_STRING("きのみと　ポケモンの　おもさなどを\nkgと　mで　しめす"),
    COMPOUND_STRING("きのみと　ポケモンの　おもさなどを\nポンドと　インチで　しめす"),
};
static const u8 *const sChoices_MatchCall[] = {
    COMPOUND_STRING("おおい"),
    COMPOUND_STRING("ふつう"),
    COMPOUND_STRING("すくない"),
    COMPOUND_STRING("なし"),
};
static const u8 *const sDesc_MatchCall[] = {
    COMPOUND_STRING("トレーナーから　でんわが\nよく　かかって　きます"),
    COMPOUND_STRING("トレーナーから　でんわが\nかかって　きます"),
    COMPOUND_STRING("トレーナーから　でんわが\nたまに　かかって　きます"),
    COMPOUND_STRING("でんわは　かかって　きません\nイベントは　おこります"),
};
static const u8 *const sChoices_Weekday[] = {
    COMPOUND_STRING("じどう"),
    COMPOUND_STRING("にちようび"),
    COMPOUND_STRING("げつようび"),
    COMPOUND_STRING("かようび"),
    COMPOUND_STRING("すいようび"),
    COMPOUND_STRING("もくようび"),
    COMPOUND_STRING("きんようび"),
    COMPOUND_STRING("どようび"),
};
static const u8 *const sDesc_Weekday[] = {
    COMPOUND_STRING("とけいの　ひづけに　あわせて\nようびが　かわります"),
    COMPOUND_STRING("いつも　にちようびに　なります"),
    COMPOUND_STRING("いつも　げつようびに　なります"),
    COMPOUND_STRING("いつも　かようびに　なります"),
    COMPOUND_STRING("いつも　すいようびに　なります"),
    COMPOUND_STRING("いつも　もくようびに　なります"),
    COMPOUND_STRING("いつも　きんようびに　なります"),
    COMPOUND_STRING("いつも　どようびに　なります"),
};
static const u8 *const sDesc_Clock[] = {
    COMPOUND_STRING("Aボタンで　ゲームの　とけいの\nじかんを　あわせます"),
};
static const u8 *const sChoices_Confirm[] = {
    COMPOUND_STRING("する"),
    COMPOUND_STRING("しない"),
};
static const u8 *const sDesc_FieldConfirm[] = {
    COMPOUND_STRING("なみのりを\nつかう　まえに　きいて　きます"),
    COMPOUND_STRING("なみのりを\nきかずに　すぐ　つかいます"),
};
static const u8 *const sChoices_LevelCap[] = {
    COMPOUND_STRING("オフ"),
    COMPOUND_STRING("ふつう"),
    COMPOUND_STRING("むずかしい"),
};
static const u8 *const sDesc_LevelCap[] = {
    COMPOUND_STRING("レベルの　じょうげん　なし"),
    COMPOUND_STRING("さいこうレベルは　つぎの　ジムの\nいちばん　たかい　レベル"),
    COMPOUND_STRING("さいこうレベルは　つぎの　ジムの\nいちばん　ひくい　レベル"),
};
static const u8 *const sDesc_Nickname[] = {
    COMPOUND_STRING("つかまえた　ポケモンに\nニックネームを　つけるか　きく"),
    COMPOUND_STRING("つかまえた　ポケモンに\nニックネームを　つけるか　きかない"),
};
static const u8 *const sChoices_Retry[] = {
    COMPOUND_STRING("もどる"),
    COMPOUND_STRING("やりなおす"),
};
static const u8 *const sDesc_Retry[] = {
    COMPOUND_STRING("トレーナーに　まけたら\nポケモンセンターに　もどります"),
    COMPOUND_STRING("トレーナーに　まけたら　たたかう\nまえの　ようすに　もどります"),
};
static const u8 *const sChoices_PokegearSkin[] = {
    COMPOUND_STRING("いつもの"),
    COMPOUND_STRING("あか"),
    COMPOUND_STRING("あお"),
    COMPOUND_STRING("みどり"),
    COMPOUND_STRING("きいろ"),
    COMPOUND_STRING("ピンク"),
    COMPOUND_STRING("むらさき"),
};
static const u8 *const sDesc_PokegearSkin[] = {
    COMPOUND_STRING("ポケギアの　いろを　かえます"),
    COMPOUND_STRING("ポケギアの　いろを　かえます"),
    COMPOUND_STRING("ポケギアの　いろを　かえます"),
    COMPOUND_STRING("ポケギアの　いろを　かえます"),
    COMPOUND_STRING("ポケギアの　いろを　かえます"),
    COMPOUND_STRING("ポケギアの　いろを　かえます"),
    COMPOUND_STRING("ポケギアの　いろを　かえます"),
};
static const u8 *const sChoices_TimeOfDay[] = {
    COMPOUND_STRING("じどう"),
    COMPOUND_STRING("あさ"),
    COMPOUND_STRING("ひる"),
    COMPOUND_STRING("よる"),
};
static const u8 *const sDesc_TimeOfDay[] = {
    COMPOUND_STRING("とけいの　じかんに　あわせて\nあさ・ひる・よるが　かわります"),
    COMPOUND_STRING("いつも　あさに　なります\nでる　ポケモンは　ひると　おなじ"),
    COMPOUND_STRING("いつも　ひるに　なります\nでる　ポケモンも　かわります"),
    COMPOUND_STRING("いつも　よるに　なります\nでる　ポケモンも　かわります"),
};
static const u8 *const sDesc_FrameType[] = {
    COMPOUND_STRING("まどの　わくを\nえらびます"),
};
static const u8 *const sDesc_FastIntro[] = {
    COMPOUND_STRING("バトルの　はじめの\nえんしゅつを　とばします"),
    COMPOUND_STRING("バトルを　ふつうの\nはやさで　はじめます"),
};
static const u8 *const sDesc_FastBattles[] = {
    COMPOUND_STRING("バトルの　まちじかんを\nすべて　とばします"),
    COMPOUND_STRING("AかBで　まちじかんを\nとばせます"),
};
static const u8 *const sDesc_NewBackgrounds[] = {
    COMPOUND_STRING("もとの　バトルはいけい\nです"),
    COMPOUND_STRING("HnSの　あたらしい\nバトルはいけい　です"),
};
static const u8 *const sDesc_NewBattleUI[] = {
    COMPOUND_STRING("だい3せだいの\nバトルがめん　です"),
    COMPOUND_STRING("だい4せだいの\nバトルがめん　です"),
};
static const u8 *const sDesc_BallPrompt[] = {
    COMPOUND_STRING("バトルで　{R_BUTTON}を　おすと　ボールを\nなげます　{L_BUTTON}{R_BUTTON}で　ボールを　かえる"),
    COMPOUND_STRING("ボールを　すばやく　なげる\nひょうじを　だしません"),
};
static const u8 *const sDesc_RunType[] = {
    COMPOUND_STRING("バトルから　すばやく\nにげられません"),
    COMPOUND_STRING("{L_BUTTON}と{R_BUTTON}を　おしたまま　{A_BUTTON}で\nバトルの　まえに　にげます"),
    COMPOUND_STRING("バトルが　はじまったら　{B_BUTTON}で\nカーソルが　にげるに　うごく"),
    COMPOUND_STRING("{B_BUTTON}で　バトルの　まえに\nにげます"),
};
static const u8 *const sDesc_LRRun[] = {
    COMPOUND_STRING("バトルから　にげられる\nことを　ひょうじ　します"),
    COMPOUND_STRING("にげる　ひょうじを　けします\nボタンそうさは　つかえます"),
};
static const u8 *const sDesc_Sound[] = {
    COMPOUND_STRING("すべての　スピーカーから\nおなじ　おとが　でます"),
    COMPOUND_STRING("ひだりと　みぎの　おとを\nわけて　ながします"),
};
static const u8 *const sDesc_Music[] = {
    COMPOUND_STRING("おんがくを　ながします\nマップを　かえると　かわります"),
    COMPOUND_STRING("おんがくを　とめます\nマップを　かえると　かわります"),
};
static const u8 *const sDesc_BikeMusic[] = {
    COMPOUND_STRING("じてんしゃの　おんがくを\nながします"),
    COMPOUND_STRING("じてんしゃの　おんがくを\nながしません"),
};
static const u8 *const sDesc_SurfMusic[] = {
    COMPOUND_STRING("なみのりの　おんがくを\nながします"),
    COMPOUND_STRING("なみのりの　おんがくを\nながしません"),
};

// =============================================================================
// Tab item tables
// =============================================================================

static const struct OptionMenuItem sTabItems_Main[] = {
    [ITEM_MAIN_TEXTSPEED] = {
        .name         = COMPOUND_STRING("メッセージ"),
        .descriptions = sDesc_TextSpeed,
        .numChoices   = 4,
        .choiceNames  = sChoices_TextSpeed,
    },
    [ITEM_MAIN_BATTLESCENE] = {
        .name         = COMPOUND_STRING("せんとうアニメ"),
        .descriptions = sDesc_BattleScene,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_MAIN_BATTLESTYLE] = {
        .name         = COMPOUND_STRING("しあいのルール"),
        .descriptions = sDesc_BattleStyle,
        .numChoices   = 2,
        .choiceNames  = sChoices_ShiftSet,
    },
    [ITEM_MAIN_BUTTONMODE] = {
        .name         = COMPOUND_STRING("ボタンせってい"),
        .descriptions = sDesc_ButtonMode,
        .numChoices   = 3,
        .choiceNames  = sChoices_ButtonMode,
    },
    [ITEM_MAIN_FOLLOWER] = {
        .name         = COMPOUND_STRING("つれあるき"),
        .descriptions = sDesc_Follower,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_MAIN_LARGE_FOLLOWER] = {
        .name         = COMPOUND_STRING("おおきいポケモン"),
        .descriptions = sDesc_LargeFollower,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_MAIN_AUTORUN] = {
        .name         = COMPOUND_STRING("オートダッシュ"),
        .descriptions = sDesc_Autorun,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_MAIN_AUTORUN_SURF] = {
        .name         = COMPOUND_STRING("オートなみのり"),
        .descriptions = sDesc_AutorunSurf,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_MAIN_FISHING] = {
        .name         = COMPOUND_STRING("かんたんつり"),
        .descriptions = sDesc_Fishing,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_MAIN_FASTER_JOY] = {
        .name         = COMPOUND_STRING("はやいかいふく"),
        .descriptions = sDesc_FasterJoy,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_MAIN_SAVE_WAIT] = {
        .name         = COMPOUND_STRING("レポートまち"),
        .descriptions = sDesc_SaveWait,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_MAIN_UNIT_TYPE] = {
        .name         = COMPOUND_STRING("たんい"),
        .descriptions = sDesc_UnitType,
        .numChoices   = 2,
        .choiceNames  = sChoices_MetricImperial,
    },
    [ITEM_MAIN_MATCHCALL] = {
        .name         = COMPOUND_STRING("でんわ"),
        .descriptions = sDesc_MatchCall,
        .numChoices   = 4,
        .choiceNames  = sChoices_MatchCall,
    },
    [ITEM_MAIN_TIMEOFDAY] = {
        .name         = COMPOUND_STRING("じかんたい"),
        .descriptions = sDesc_TimeOfDay,
        .numChoices   = 4,
        .choiceNames  = sChoices_TimeOfDay,
    },
    [ITEM_MAIN_WEEKDAY] = {
        .name         = COMPOUND_STRING("ようび"),
        .descriptions = sDesc_Weekday,
        .numChoices   = 8,
        .choiceNames  = sChoices_Weekday,
    },
    [ITEM_MAIN_CLOCK] = {
        .name         = COMPOUND_STRING("とけい"),
        .descriptions = sDesc_Clock,
        .numChoices   = 0,
        .choiceNames  = NULL,
    },
    [ITEM_MAIN_FIELD_CONFIRM] = {
        .name         = COMPOUND_STRING("わざの　かくにん"),
        .descriptions = sDesc_FieldConfirm,
        .numChoices   = 2,
        .choiceNames  = sChoices_Confirm,
    },
    [ITEM_MAIN_DEXNAV_UNSEEN] = {
        .name         = COMPOUND_STRING("でるポケモン"),
        .descriptions = sDesc_DexNavUnseen,
        .numChoices   = 2,
        .choiceNames  = sChoices_DexNavUnseen,
    },
    [ITEM_MAIN_POKEGEAR_SKIN] = {
        .name         = COMPOUND_STRING("ポケギアのいろ"),
        .descriptions = sDesc_PokegearSkin,
        .numChoices   = 7,
        .choiceNames  = sChoices_PokegearSkin,
    },
    [ITEM_MAIN_FRAMETYPE] = {
        .name         = COMPOUND_STRING("ウインドウ"),
        .descriptions = sDesc_FrameType,
        .numChoices   = FRAME_TYPE_SPECIAL,
        .choiceNames  = NULL,
    },
};

static const struct OptionMenuItem sTabItems_Battle[] = {
    [ITEM_BATTLE_FAST_INTRO] = {
        .name         = COMPOUND_STRING("オープニング"),
        .descriptions = sDesc_FastIntro,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_BATTLE_FAST_BATTLES] = {
        .name         = COMPOUND_STRING("はやいバトル"),
        .descriptions = sDesc_FastBattles,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_BATTLE_NEW_BACKGROUNDS] = {
        .name         = COMPOUND_STRING("バトルはいけい"),
        .descriptions = sDesc_NewBackgrounds,
        .numChoices   = 2,
        .choiceNames  = sChoices_OldModern,
    },
    [ITEM_BATTLE_NEW_BATTLEUI] = {
        .name         = COMPOUND_STRING("バトルがめん"),
        .descriptions = sDesc_NewBattleUI,
        .numChoices   = 2,
        .choiceNames  = sChoices_Gen3Gen4,
    },
    [ITEM_BATTLE_BALL_PROMPT] = {
        .name         = COMPOUND_STRING("ボールひょうじ"),
        .descriptions = sDesc_BallPrompt,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_BATTLE_RUN_TYPE] = {
        .name         = COMPOUND_STRING("すばやくにげる"),
        .descriptions = sDesc_RunType,
        .numChoices   = 4,
        .choiceNames  = sChoices_RunType,
    },
    [ITEM_BATTLE_LR_RUN] = {
        .name         = COMPOUND_STRING("にげるひょうじ"),
        .descriptions = sDesc_LRRun,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_BATTLE_LEVEL_CAP] = {
        .name         = COMPOUND_STRING("レベルキャップ"),
        .descriptions = sDesc_LevelCap,
        .numChoices   = 3,
        .choiceNames  = sChoices_LevelCap,
    },
    [ITEM_BATTLE_NICKNAME] = {
        .name         = COMPOUND_STRING("ニックネーム"),
        .descriptions = sDesc_Nickname,
        .numChoices   = 2,
        .choiceNames  = sChoices_Confirm,
    },
    [ITEM_BATTLE_RETRY] = {
        .name         = COMPOUND_STRING("まけたら"),
        .descriptions = sDesc_Retry,
        .numChoices   = 2,
        .choiceNames  = sChoices_Retry,
    },
};

static const struct OptionMenuItem sTabItems_Sound[] = {
    [ITEM_SOUND_SOUND] = {
        .name         = COMPOUND_STRING("サウンド"),
        .descriptions = sDesc_Sound,
        .numChoices   = 2,
        .choiceNames  = sChoices_MonoStereo,
    },
    [ITEM_SOUND_MUSIC] = {
        .name         = COMPOUND_STRING("おんがく"),
        .descriptions = sDesc_Music,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_SOUND_BIKE_MUSIC] = {
        .name         = COMPOUND_STRING("じてんしゃBGM"),
        .descriptions = sDesc_BikeMusic,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
    [ITEM_SOUND_SURF_MUSIC] = {
        .name         = COMPOUND_STRING("なみのりBGM"),
        .descriptions = sDesc_SurfMusic,
        .numChoices   = 2,
        .choiceNames  = sChoices_OnOff,
    },
};

// =============================================================================
// Per-tab metadata
// =============================================================================

struct TabDef
{
    const u8 *tabName;
    const struct OptionMenuItem *items;
    u8 count;
};

static const struct TabDef sTabs[TAB_COUNT] = {
    [TAB_MAIN]   = { COMPOUND_STRING("せってい"),        sTabItems_Main,   ITEM_MAIN_COUNT },
    [TAB_BATTLE] = { COMPOUND_STRING("バトルせってい"), sTabItems_Battle, ITEM_BATTLE_COUNT },
    [TAB_SOUND]  = { COMPOUND_STRING("サウンド"),          sTabItems_Sound,  ITEM_SOUND_COUNT },
};

// =============================================================================
// Forward declarations
// =============================================================================

static void MainCB2(void);
static void VBlankCB(void);
static void Task_FadeIn(u8 taskId);
static void Task_ProcessInput(u8 taskId);
static void Task_Save(u8 taskId);
static void Task_FadeOut(u8 taskId);
static void Task_FadeOutToClock(u8 taskId);
static void SaveOptions(void);
static void InitListMenu(void);
static void DestroyCurrentListMenu(void);
static void DrawTopBar(void);
static void DrawDescription(void);
static void DrawBgFrames(void);
static void OptionMenu_MoveCursorFunc(s32 itemIndex, bool8 onInit, struct ListMenu *list);
static void OptionMenu_ItemPrintFunc(u8 windowId, u32 itemId, u8 y);

static u8 *GetSelectionPtr(u8 tab, u8 itemIndex);

static EWRAM_DATA struct ListMenuItem sListItems[MAX_ITEMS_PER_TAB] = {0};

// =============================================================================
// Helpers
// =============================================================================

static u8 *GetSelectionPtr(u8 tab, u8 itemIndex)
{
    return &sMenu->selections[tab * MAX_ITEMS_PER_TAB + itemIndex];
}

static u8 GetCurrentTabItemCount(void)
{
    return sTabs[sMenu->currentTab].count;
}

static const struct OptionMenuItem *GetCurrentTabItems(void)
{
    return sTabs[sMenu->currentTab].items;
}

// =============================================================================
// Conditions
// =============================================================================

static bool8 CheckConditions(u8 tab, u8 itemIndex)
{
    if (tab == TAB_BATTLE && itemIndex == ITEM_BATTLE_LR_RUN)
    {
        u8 runType = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_RUN_TYPE);
        return runType == 1 || runType == 3;
    }
    return TRUE;
}

// =============================================================================
// Callbacks
// =============================================================================

static void MainCB2(void)
{
    RunTasks();
    AnimateSprites();
    BuildOamBuffer();
    UpdatePaletteFade();
}

static void VBlankCB(void)
{
    LoadOam();
    ProcessSpriteCopyRequests();
    TransferPlttBuffer();
}

// =============================================================================
// Row highlight
// =============================================================================

static void HighlightRow(void)
{
    u16 scrollOffset, selectedRow;
    ListMenuGetScrollAndRow(sMenu->listTaskId, &scrollOffset, &selectedRow);
    SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(Y_DIFF, 224));
    SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(selectedRow * Y_DIFF + 24, selectedRow * Y_DIFF + 40));
}

// =============================================================================
// Right-side choice drawing
// =============================================================================

static void DrawRightSideChoiceText(const u8 *text, int x, int y, bool8 chosen, bool8 active)
{
    u8 color[3];
    color[0] = TEXT_COLOR_TRANSPARENT;
    if (active)
    {
        color[1] = chosen ? TEXT_COLOR_OPTIONS_RED_FG : TEXT_COLOR_OPTIONS_GRAY_FG;
        color[2] = chosen ? TEXT_COLOR_OPTIONS_RED_SHADOW : TEXT_COLOR_OPTIONS_GRAY_SHADOW;
    }
    else
    {
        color[1] = chosen ? TEXT_COLOR_OPTIONS_RED_DARK_FG : TEXT_COLOR_OPTIONS_GRAY_LIGHT_FG;
        color[2] = chosen ? TEXT_COLOR_OPTIONS_RED_DARK_SHADOW : TEXT_COLOR_OPTIONS_GRAY_SHADOW;
    }
    AddTextPrinterParameterized4(WIN_OPTIONS, FONT_NORMAL, x, y, 0, 0, color, TEXT_SKIP_DRAW, text);
}

static int GetMiddleX(const u8 *txt1, const u8 *txt2, const u8 *txt3)
{
    int widthLeft = GetStringWidth(FONT_NORMAL, txt1, 0);
    int widthMid = GetStringWidth(FONT_NORMAL, txt2, 0);
    int widthRight = GetStringWidth(FONT_NORMAL, txt3, 0);
    widthMid -= (198 - 104);
    return (widthLeft - widthMid - widthRight) / 2 + 104;
}

static void DrawChoices_Two(const u8 *const *strings, int selection, int y, bool8 active)
{
    DrawRightSideChoiceText(strings[0], 104, y + 1, selection == 0, active);
    DrawRightSideChoiceText(strings[1], GetStringRightAlignXOffset(FONT_NORMAL, strings[1], 198), y + 1, selection == 1, active);
}

static void DrawChoices_Three(const u8 *const *strings, int selection, int y, bool8 active)
{
    int xMid = GetMiddleX(strings[0], strings[1], strings[2]);
    DrawRightSideChoiceText(strings[0], 104, y + 1, selection == 0, active);
    DrawRightSideChoiceText(strings[1], xMid, y + 1, selection == 1, active);
    DrawRightSideChoiceText(strings[2], GetStringRightAlignXOffset(FONT_NORMAL, strings[2], 198), y + 1, selection == 2, active);
}

static void DrawChoices_Four(const u8 *const *strings, int selection, int y, bool8 active)
{
    static const u8 orders[][3] = { {0, 1, 2}, {0, 1, 2}, {1, 2, 3}, {1, 2, 3} };
    const u8 *order = orders[selection];
    int xMid = GetMiddleX(strings[order[0]], strings[order[1]], strings[order[2]]);
    DrawRightSideChoiceText(strings[order[0]], 104, y + 1, selection == order[0], active);
    DrawRightSideChoiceText(strings[order[1]], xMid, y + 1, selection == order[1], active);
    DrawRightSideChoiceText(strings[order[2]], GetStringRightAlignXOffset(FONT_NORMAL, strings[order[2]], 198), y + 1, selection == order[2], active);
}

// Frame type: draws "TYPE  N" on the right side
static void DrawFrameTypeChoice(u8 selection, int y, bool8 active)
{
    u8 text[16];
    u8 n = selection + 1;
    u8 i = 0;

    if (n / 10 != 0)
    {
        text[i++] = n / 10 + CHAR_0;
        text[i++] = n % 10 + CHAR_0;
    }
    else
    {
        text[i++] = n % 10 + CHAR_0;
        text[i++] = CHAR_SPACER;
    }
    text[i] = EOS;

    DrawRightSideChoiceText(COMPOUND_STRING("タイプ"), 104, y + 1, FALSE, active);
    DrawRightSideChoiceText(text, 136, y + 1, TRUE, active);
}

// =============================================================================
// ListMenu callbacks
// =============================================================================

static void OptionMenu_MoveCursorFunc(s32 itemIndex, bool8 onInit, struct ListMenu *list)
{
    if (!onInit)
        PlaySE(SE_SELECT);

    ListMenuGetScrollAndRow(sMenu->listTaskId, &sMenu->scrollOffset[sMenu->currentTab], &sMenu->selectedRow[sMenu->currentTab]);
    HighlightRow();
    DrawDescription();
}

static void OptionMenu_ItemPrintFunc(u8 windowId, u32 itemId, u8 y)
{
    const struct OptionMenuItem *items = GetCurrentTabItems();

    if (itemId >= GetCurrentTabItemCount())
        return;

    bool8 active = CheckConditions(sMenu->currentTab, itemId);

    if (!active)
    {
        u8 color[3] = { TEXT_COLOR_TRANSPARENT, TEXT_COLOR_OPTIONS_GRAY_LIGHT_FG, TEXT_COLOR_OPTIONS_GRAY_SHADOW };
        AddTextPrinterParameterized4(windowId, FONT_NORMAL, 8, y + 1, 0, 0, color, TEXT_SKIP_DRAW, items[itemId].name);
    }

    // Frame type is special — no choiceNames array
    if (sMenu->currentTab == TAB_MAIN && itemId == ITEM_MAIN_FRAMETYPE)
    {
        DrawFrameTypeChoice(*GetSelectionPtr(sMenu->currentTab, itemId), y, active);
        return;
    }

    if (items[itemId].numChoices == 0 || items[itemId].choiceNames == NULL)
        return;

    u8 sel = *GetSelectionPtr(sMenu->currentTab, itemId);
    if (sel >= items[itemId].numChoices)
        sel = 0;

    switch ((sMenu->currentTab == TAB_BATTLE && itemId == ITEM_BATTLE_RUN_TYPE) ? 0 : items[itemId].numChoices)
    {
    case 2:
        DrawChoices_Two(items[itemId].choiceNames, sel, y, active);
        break;
    case 3:
        DrawChoices_Three(items[itemId].choiceNames, sel, y, active);
        break;
    case 4:
        DrawChoices_Four(items[itemId].choiceNames, sel, y, active);
        break;
    default: // HnS JP: many choices — show only the current one, centered
        DrawRightSideChoiceText(items[itemId].choiceNames[sel],
            151 - GetStringWidth(FONT_NORMAL, items[itemId].choiceNames[sel], 0) / 2, y + 1, TRUE, active);
        break;
    }
}

// =============================================================================
// List menu init / teardown
// =============================================================================

static void InitListMenu(void)
{
    struct ListMenuTemplate template;
    const struct OptionMenuItem *items = GetCurrentTabItems();
    u8 count = GetCurrentTabItemCount();

    for (u8 i = 0; i < count; i++)
    {
        sListItems[i].name = items[i].name;
        sListItems[i].id = i;
    }

    memset(&template, 0, sizeof(template));
    template.items = sListItems;
    template.moveCursorFunc = OptionMenu_MoveCursorFunc;
    template.itemPrintFunc = OptionMenu_ItemPrintFunc;
    template.totalItems = count;
    template.maxShowed = (count < ITEMS_VISIBLE) ? count : ITEMS_VISIBLE;
    template.windowId = WIN_OPTIONS;
    template.header_X = 0;
    template.item_X = 8;
    template.cursor_X = 0;
    template.upText_Y = 1;
    template.cursorPal = TEXT_COLOR_OPTIONS_ORANGE_FG;
    template.fillValue = 1;
    template.cursorShadowPal = TEXT_COLOR_OPTIONS_ORANGE_SHADOW;
    template.lettersSpacing = 0;
    template.itemVerticalPadding = 0;
    template.scrollMultiple = LIST_NO_MULTIPLE_SCROLL;
    template.fontId = FONT_NORMAL;
    template.cursorKind = CURSOR_INVISIBLE;

    sMenu->listTaskId = ListMenuInit(&template,
        sMenu->scrollOffset[sMenu->currentTab],
        sMenu->selectedRow[sMenu->currentTab]);

    HighlightRow();

    if (count > ITEMS_VISIBLE)
    {
        sMenu->arrowTaskId = AddScrollIndicatorArrowPairParameterized(
            SCROLL_ARROW_UP, 240 / 2, 20, 110,
            count - ITEMS_VISIBLE,
            110, 110,
            &sMenu->scrollOffset[sMenu->currentTab]);
    }
    else
    {
        sMenu->arrowTaskId = TASK_NONE;
    }
}

static void DestroyCurrentListMenu(void)
{
    DestroyListMenuTask(sMenu->listTaskId,
        &sMenu->scrollOffset[sMenu->currentTab],
        &sMenu->selectedRow[sMenu->currentTab]);

    if (sMenu->arrowTaskId != TASK_NONE)
    {
        RemoveScrollIndicatorArrowPair(sMenu->arrowTaskId);
        sMenu->arrowTaskId = TASK_NONE;
    }
}

// =============================================================================
// Drawing
// =============================================================================

static void DrawTopBar(void)
{
    const u8 color[3] = { TEXT_DYNAMIC_COLOR_6, TEXT_COLOR_OPTIONS_WHITE, TEXT_COLOR_OPTIONS_GRAY_FG };
    const u8 *tabName = sTabs[sMenu->currentTab].tabName;
    int width = GetStringWidth(FONT_SMALL, tabName, 0) / 2;

    FillWindowPixelBuffer(WIN_TOPBAR, PIXEL_FILL(15));

    AddTextPrinterParameterized3(WIN_TOPBAR, FONT_SMALL, 120 - width, 1, color, 0, tabName);

    if (sMenu->currentTab > 0)
        AddTextPrinterParameterized3(WIN_TOPBAR, FONT_SMALL, 2, 1, color, 0, sText_TopBar_Left);
    if (sMenu->currentTab < TAB_COUNT - 1)
        AddTextPrinterParameterized3(WIN_TOPBAR, FONT_SMALL, 222, 1, color, 0, sText_TopBar_Right);

    PutWindowTilemap(WIN_TOPBAR);
    CopyWindowToVram(WIN_TOPBAR, COPYWIN_FULL);
}

static void DrawDescription(void)
{
    const u8 color[3] = { TEXT_COLOR_TRANSPARENT, TEXT_COLOR_OPTIONS_GRAY_FG, TEXT_COLOR_OPTIONS_GRAY_SHADOW };
    u16 scrollOffset, selectedRow;
    ListMenuGetScrollAndRow(sMenu->listTaskId, &scrollOffset, &selectedRow);
    u8 itemIndex = scrollOffset + selectedRow;

    FillWindowPixelBuffer(WIN_DESCRIPTION, PIXEL_FILL(1));

    const struct OptionMenuItem *items = GetCurrentTabItems();
    if (itemIndex < GetCurrentTabItemCount() && items[itemIndex].descriptions != NULL)
    {
        u8 sel = *GetSelectionPtr(sMenu->currentTab, itemIndex);
        u8 descIndex = sel;

        // For items with only 1 description (text speed, frame type), always use index 0
        if (items[itemIndex].numChoices <= 1 || (sMenu->currentTab == TAB_MAIN && itemIndex == ITEM_MAIN_FRAMETYPE))
            descIndex = 0;
        else if (descIndex >= items[itemIndex].numChoices)
            descIndex = 0;

        const u8 *desc = items[itemIndex].descriptions[descIndex];
        if (desc != NULL)
        {
            AddTextPrinterParameterized4(WIN_DESCRIPTION, FONT_NORMAL,
                8, 1, 0, 0, color, TEXT_SKIP_DRAW, desc);
        }
    }

    CopyWindowToVram(WIN_DESCRIPTION, COPYWIN_FULL);
}

static void DrawBgFrames(void)
{
    FillBgTilemapBufferRect(1, TILE_TOP_CORNER_L,  1,  2,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_EDGE,      2,  2, 26,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_CORNER_R, 28,  2,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_LEFT_EDGE,     1,  3,  1, 16,  7);
    FillBgTilemapBufferRect(1, TILE_RIGHT_EDGE,   28,  3,  1, 16,  7);

    FillBgTilemapBufferRect(1, TILE_BOT_CORNER_L,  1, 13,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_EDGE,      2, 13, 26,  1,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_CORNER_R, 28, 13,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_CORNER_L,  1, 14,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_EDGE,      2, 14, 26,  1,  7);
    FillBgTilemapBufferRect(1, TILE_TOP_CORNER_R, 28, 14,  1,  1,  7);

    FillBgTilemapBufferRect(1, TILE_BOT_CORNER_L,  1, 19,  1,  1,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_EDGE,      2, 19, 26,  1,  7);
    FillBgTilemapBufferRect(1, TILE_BOT_CORNER_R, 28, 19,  1,  1,  7);

    CopyBgTilemapBufferToVram(1);
}

// =============================================================================
// Tab switching
// =============================================================================

static void SwitchTab(s8 direction)
{
    s8 newTab = sMenu->currentTab + direction;

    if (newTab < 0 || newTab >= TAB_COUNT)
        return;

    DestroyCurrentListMenu();
    FillWindowPixelBuffer(WIN_OPTIONS, PIXEL_FILL(1));

    sMenu->currentTab = newTab;

    InitListMenu();
    DrawTopBar();
    DrawDescription();
    CopyWindowToVram(WIN_OPTIONS, COPYWIN_GFX);

    PlaySE(SE_SELECT);
}

// =============================================================================
// Input: cycle selection left/right
// =============================================================================

static void ProcessLeftRight(void)
{
    u16 scrollOffset, selectedRow;
    ListMenuGetScrollAndRow(sMenu->listTaskId, &scrollOffset, &selectedRow);
    u8 itemIndex = scrollOffset + selectedRow;

    const struct OptionMenuItem *items = GetCurrentTabItems();
    if (itemIndex >= GetCurrentTabItemCount())
        return;
    if (!CheckConditions(sMenu->currentTab, itemIndex))
        return;

    // Frame type special handling
    if (sMenu->currentTab == TAB_MAIN && itemIndex == ITEM_MAIN_FRAMETYPE)
    {
        u8 *sel = GetSelectionPtr(sMenu->currentTab, itemIndex);
        u8 prev = *sel;

        if (JOY_NEW(DPAD_RIGHT))
        {
            if (*sel < WINDOW_FRAMES_COUNT - 1)
                (*sel)++;
            else
                *sel = 0;
        }
        else if (JOY_NEW(DPAD_LEFT))
        {
            if (*sel > 0)
                (*sel)--;
            else
                *sel = WINDOW_FRAMES_COUNT - 1;
        }

        if (*sel != prev)
        {
            LoadBgTiles(1, GetWindowFrameTilesPal(*sel)->tiles, 0x120, 0x1A2);
            LoadPalette(GetWindowFrameTilesPal(*sel)->pal, 0x70, 0x20);
            PlaySE(SE_SELECT);
            RedrawListMenu(sMenu->listTaskId);
            HighlightRow();
            CopyWindowToVram(WIN_OPTIONS, COPYWIN_GFX);
            DrawDescription();
        }
        return;
    }

    if (items[itemIndex].numChoices == 0)
        return;

    u8 *sel = GetSelectionPtr(sMenu->currentTab, itemIndex);
    u8 prev = *sel;

    if (JOY_NEW(DPAD_RIGHT))
    {
        if (*sel < items[itemIndex].numChoices - 1)
            (*sel)++;
        else
            *sel = 0;
    }
    else if (JOY_NEW(DPAD_LEFT))
    {
        if (*sel > 0)
            (*sel)--;
        else
            *sel = items[itemIndex].numChoices - 1;
    }

    if (*sel != prev)
    {
        // Sound setting side effect
        if (sMenu->currentTab == TAB_SOUND && itemIndex == ITEM_SOUND_SOUND)
            SetPokemonCryStereo(*sel);

        // Quick Run → disable LR Run when not applicable
        if (sMenu->currentTab == TAB_BATTLE && itemIndex == ITEM_BATTLE_RUN_TYPE)
        {
            if (*sel == 0 || *sel == 2)
                *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_LR_RUN) = 1; // OFF
        }

        PlaySE(SE_SELECT);
        RedrawListMenu(sMenu->listTaskId);
        HighlightRow();
        CopyWindowToVram(WIN_OPTIONS, COPYWIN_GFX);
        DrawDescription();
    }
}

// =============================================================================
// Tasks
// =============================================================================

static void Task_FadeIn(u8 taskId)
{
    if (!gPaletteFade.active)
        gTasks[taskId].func = Task_ProcessInput;
}

static void Task_ProcessInput(u8 taskId)
{
    if (JOY_NEW(DPAD_LEFT | DPAD_RIGHT))
    {
        ProcessLeftRight();
        return;
    }

    if (JOY_NEW(L_BUTTON))
    {
        SwitchTab(-1);
        return;
    }

    if (JOY_NEW(R_BUTTON))
    {
        SwitchTab(+1);
        return;
    }

    if (JOY_NEW(B_BUTTON))
    {
        gTasks[taskId].func = Task_Save;
        return;
    }

    if (JOY_NEW(A_BUTTON) && sMenu->currentTab == TAB_MAIN)
    {
        u16 scrollOffset, selectedRow;
        ListMenuGetScrollAndRow(sMenu->listTaskId, &scrollOffset, &selectedRow);
        if (scrollOffset + selectedRow == ITEM_MAIN_CLOCK)
        {
            PlaySE(SE_SELECT);
            SaveOptions();
            BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
            gTasks[taskId].func = Task_FadeOutToClock;
            return;
        }
    }

    ListMenu_ProcessInput(sMenu->listTaskId);
}

static void SaveOptions(void);
static void Task_Save(u8 taskId)
{
    SaveOptions();
    BeginNormalPaletteFade(PALETTES_ALL, 0, 0, 16, RGB_BLACK);
    gTasks[taskId].func = Task_FadeOut;
}

// HnS JP: "とけい" — open the wall clock, then come back to this menu
static EWRAM_DATA MainCallback sOptionsSavedCallback = NULL;
static EWRAM_DATA bool8 sReturnToClockRow = FALSE;

static void CB2_ReturnToOptionsFromClock(void)
{
    InitTimeBasedEvents();
    gMain.savedCallback = sOptionsSavedCallback;
    sReturnToClockRow = TRUE;
    SetMainCallback2(CB2_InitOptionMenu);
}

static void Task_FadeOutToClock(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        DestroyCurrentListMenu();
        DestroyTask(taskId);
        FreeAllWindowBuffers();
        FREE_AND_SET_NULL(sMenu);
        sOptionsSavedCallback = gMain.savedCallback;
        gMain.savedCallback = CB2_ReturnToOptionsFromClock;
        SetMainCallback2(CB2_StartWallClock);
    }
}

static void SaveOptions(void)
{
    // SaveBlock2 — original options
    gSaveBlock2Ptr->optionsTextSpeed        = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_TEXTSPEED);
    gSaveBlock2Ptr->optionsBattleSceneOff   = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_BATTLESCENE);
    gSaveBlock2Ptr->optionsBattleStyle      = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_BATTLESTYLE);
    gSaveBlock2Ptr->optionsButtonMode       = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_BUTTONMODE);
    gSaveBlock2Ptr->optionsWindowFrameType  = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FRAMETYPE);
    gSaveBlock2Ptr->optionsSound            = *GetSelectionPtr(TAB_SOUND, ITEM_SOUND_SOUND);

    // SaveBlock3 — HnS options plus
    struct ChallengeSettings *cs = &gSaveBlock3Ptr->challengeSettings;
    cs->followerEnable     = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FOLLOWER);
    cs->followerLargeEnable= *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_LARGE_FOLLOWER);
    cs->autoRun            = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_AUTORUN);
    cs->autorunSurf        = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_AUTORUN_SURF);
    cs->fishing            = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FISHING);
    cs->evenFasterJoy      = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FASTER_JOY);
    if (cs->evenFasterJoy == 0)
        FlagSet(FLAG_EVEN_FASTER_JOY);
    else
        FlagClear(FLAG_EVEN_FASTER_JOY);
    cs->saveWaitOff        = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_SAVE_WAIT);
    cs->unitSystem         = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_UNIT_TYPE);
    {
        u8 mc = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_MATCHCALL);
        cs->disableMatchCall = (mc == 3);
        cs->matchCallFreq    = (mc == 0) ? 1 : (mc == 2) ? 2 : 0;
    }
    cs->weekdayOverride    = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_WEEKDAY);
    cs->fieldMoveNoConfirm = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FIELD_CONFIRM);
    cs->tx_Challenges_LevelCap = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_LEVEL_CAP);
    cs->nicknameSkip       = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_NICKNAME);
    cs->battleRetry        = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_RETRY);
    cs->pokegearSkin       = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_POKEGEAR_SKIN);
    cs->timeOfDayMode      = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_TIMEOFDAY);
    cs->dexNavShowUnseen   = *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_DEXNAV_UNSEEN);

    cs->fastIntro          = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_FAST_INTRO);
    cs->fastBattle         = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_FAST_BATTLES);
    cs->newBackgrounds     = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_NEW_BACKGROUNDS);
    cs->newBattleUI        = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_NEW_BATTLEUI);
    cs->ballPrompt         = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_BALL_PROMPT);
    cs->lrToRun            = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_LR_RUN);
    cs->runType            = *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_RUN_TYPE);

    cs->musicOnOff         = *GetSelectionPtr(TAB_SOUND, ITEM_SOUND_MUSIC);
    cs->bikeMusic          = *GetSelectionPtr(TAB_SOUND, ITEM_SOUND_BIKE_MUSIC);
    cs->surfMusic          = *GetSelectionPtr(TAB_SOUND, ITEM_SOUND_SURF_MUSIC);
}

static void Task_FadeOut(u8 taskId)
{
    if (!gPaletteFade.active)
    {
        DestroyCurrentListMenu();
        DestroyTask(taskId);
        FreeAllWindowBuffers();
        FREE_AND_SET_NULL(sMenu);
        SetMainCallback2(gMain.savedCallback);
    }
}

// =============================================================================
// Init
// =============================================================================

void CB2_InitOptionMenu(void)
{
    switch (gMain.state)
    {
    default:
    case 0:
        SetVBlankCallback(NULL);
        gMain.state++;
        break;
    case 1:
        DmaClearLarge16(3, (void *)VRAM, VRAM_SIZE, 0x1000);
        DmaClear32(3, OAM, OAM_SIZE);
        DmaClear16(3, PLTT, PLTT_SIZE);
        SetGpuReg(REG_OFFSET_DISPCNT, 0);
        ResetBgsAndClearDma3BusyFlags(0);
        InitBgsFromTemplates(0, sBgTemplates, ARRAY_COUNT(sBgTemplates));
        ResetBgPositions();
        InitWindows(sWinTemplates);
        DeactivateAllTextPrinters();
        SetGpuReg(REG_OFFSET_WIN0H, WIN_RANGE(16, 224));
        SetGpuReg(REG_OFFSET_WIN0V, WIN_RANGE(24, 104));
        SetGpuReg(REG_OFFSET_WIN1H, 0); // KJ: タイトルの メニューの WIN1 が のこって いて がめんが くずれていた
        SetGpuReg(REG_OFFSET_WIN1V, 0);
        SetGpuReg(REG_OFFSET_WININ, WININ_WIN0_BG0 | WININ_WIN1_BG0 | WININ_WIN0_OBJ);
        SetGpuReg(REG_OFFSET_WINOUT, WINOUT_WIN01_BG0 | WINOUT_WIN01_BG1 | WINOUT_WIN01_OBJ | WINOUT_WIN01_CLR);
        SetGpuReg(REG_OFFSET_BLDCNT, BLDCNT_EFFECT_DARKEN | BLDCNT_TGT1_BG0);
        SetGpuReg(REG_OFFSET_BLDALPHA, 0);
        SetGpuReg(REG_OFFSET_BLDY, 4);
        SetGpuReg(REG_OFFSET_DISPCNT, DISPCNT_WIN0_ON | DISPCNT_WIN1_ON | DISPCNT_OBJ_ON | DISPCNT_OBJ_1D_MAP);
        ShowBg(0);
        ShowBg(1);
        gMain.state++;
        break;
    case 2:
        ResetPaletteFade();
        ScanlineEffect_Stop();
        ResetTasks();
        ResetSpriteData();
        gMain.state++;
        break;
    case 3:
        LoadBgTiles(1, GetWindowFrameTilesPal(gSaveBlock2Ptr->optionsWindowFrameType)->tiles, 0x120, 0x1A2);
        gMain.state++;
        break;
    case 4:
        LoadPalette(sBgPal, 0, sizeof(sBgPal));
        LoadPalette(GetWindowFrameTilesPal(gSaveBlock2Ptr->optionsWindowFrameType)->pal, 0x70, 0x20);
        gMain.state++;
        break;
    case 5:
        LoadPalette(sTextPal, 16, sizeof(sTextPal));
        gMain.state++;
        break;
    case 6:
    {
        sMenu = AllocZeroed(sizeof(struct OptionMenuState));
        sMenu->currentTab = TAB_MAIN;
        if (sReturnToClockRow)
        {
            sReturnToClockRow = FALSE;
            sMenu->scrollOffset[TAB_MAIN] = ITEM_MAIN_CLOCK - (ITEMS_VISIBLE - 1);
            sMenu->selectedRow[TAB_MAIN] = ITEMS_VISIBLE - 1;
        }
        sMenu->arrowTaskId = TASK_NONE;

        // Load SaveBlock2 options
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_TEXTSPEED)    = gSaveBlock2Ptr->optionsTextSpeed;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_BATTLESCENE)  = gSaveBlock2Ptr->optionsBattleSceneOff;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_BATTLESTYLE)  = gSaveBlock2Ptr->optionsBattleStyle;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_BUTTONMODE)   = gSaveBlock2Ptr->optionsButtonMode;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FRAMETYPE)    = gSaveBlock2Ptr->optionsWindowFrameType;
        *GetSelectionPtr(TAB_SOUND, ITEM_SOUND_SOUND)      = gSaveBlock2Ptr->optionsSound;

        // Load SaveBlock3 HnS options
        struct ChallengeSettings *cs = &gSaveBlock3Ptr->challengeSettings;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FOLLOWER)       = cs->followerEnable;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_LARGE_FOLLOWER) = cs->followerLargeEnable;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_AUTORUN)        = cs->autoRun;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_AUTORUN_SURF)   = cs->autorunSurf;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FISHING)        = cs->fishing;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FASTER_JOY)     = cs->evenFasterJoy;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_SAVE_WAIT)      = cs->saveWaitOff;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_UNIT_TYPE)      = cs->unitSystem;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_MATCHCALL)    = cs->disableMatchCall ? 3 : (cs->matchCallFreq == 1) ? 0 : (cs->matchCallFreq == 2) ? 2 : 1;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_WEEKDAY)      = cs->weekdayOverride;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_FIELD_CONFIRM) = cs->fieldMoveNoConfirm;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_LEVEL_CAP) = cs->tx_Challenges_LevelCap;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_NICKNAME)  = cs->nicknameSkip;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_RETRY)     = cs->battleRetry;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_POKEGEAR_SKIN) = (cs->pokegearSkin < 7) ? cs->pokegearSkin : 0;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_TIMEOFDAY)    = cs->timeOfDayMode;
        *GetSelectionPtr(TAB_MAIN, ITEM_MAIN_DEXNAV_UNSEEN) = cs->dexNavShowUnseen;

        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_FAST_INTRO)      = cs->fastIntro;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_FAST_BATTLES)    = cs->fastBattle;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_NEW_BACKGROUNDS) = cs->newBackgrounds;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_NEW_BATTLEUI)    = cs->newBattleUI;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_BALL_PROMPT)     = cs->ballPrompt;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_LR_RUN)          = cs->lrToRun;
        *GetSelectionPtr(TAB_BATTLE, ITEM_BATTLE_RUN_TYPE)        = cs->runType;

        *GetSelectionPtr(TAB_SOUND, ITEM_SOUND_MUSIC)      = cs->musicOnOff;
        *GetSelectionPtr(TAB_SOUND, ITEM_SOUND_BIKE_MUSIC) = cs->bikeMusic;
        *GetSelectionPtr(TAB_SOUND, ITEM_SOUND_SURF_MUSIC) = cs->surfMusic;

        gMain.state++;
        break;
    }
    case 7:
        PutWindowTilemap(WIN_TOPBAR);
        PutWindowTilemap(WIN_OPTIONS);
        PutWindowTilemap(WIN_DESCRIPTION);
        DrawTopBar();
        DrawBgFrames();
        InitListMenu();
        DrawDescription();
        CopyWindowToVram(WIN_TOPBAR, COPYWIN_FULL);
        CopyWindowToVram(WIN_OPTIONS, COPYWIN_FULL);
        CopyWindowToVram(WIN_DESCRIPTION, COPYWIN_FULL);
        gMain.state++;
        break;
    case 8:
        CreateTask(Task_FadeIn, 0);
        BeginNormalPaletteFade(PALETTES_ALL, 0, 16, 0, RGB_BLACK);
        SetVBlankCallback(VBlankCB);
        SetMainCallback2(MainCB2);
        break;
    }
}
