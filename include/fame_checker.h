#ifndef GUARD_FAME_CHECKER_H
#define GUARD_FAME_CHECKER_H

#include "main.h"
#include "constants/fame_checker.h"

enum {
    FCWINDOWID_LIST,
    FCWINDOWID_UIHELP,
    FCWINDOWID_MSGBOX,
    FCWINDOWID_ICONDESC
};

// ソウルフレイム: 2バイトに　する（packed が　ないと　4バイトに　なり　SaveBlock3 から　はみだす）
struct __attribute__((packed)) FameCheckerSaveData
{
    u16 pickState:2;
    u16 flavorTextFlags:12;
    u16 unk_0_E:2;
};
STATIC_ASSERT(sizeof(struct FameCheckerSaveData) == 2, FameCheckerSaveDataSize);

extern struct ListMenuTemplate gFameChecker_ListMenuTemplate;
extern u8 gIconDescriptionBoxIsOpen;

void ResetFameChecker(void);
void FullyUnlockFameChecker(void);
void UseFameChecker(MainCallback savedCallback);
void SetFlavorTextFlagFromSpecialVars(void);
void UpdatePickStateFromSpecialVar8005(void);

#endif //GUARD_FAME_CHECKER_H
