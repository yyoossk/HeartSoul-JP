#ifndef GUARD_TRI_REMATCH_H
#define GUARD_TRI_REMATCH_H

// 3ちほうばん（トライ）: ホウエンの トレーナーを ポケギアの でんわちょうに いれるため、
// さいせんの ひょう（gRematchTable）を 90 より おおきく した。
// とうろくの フラグと さいせんの じょうたいは 90（または 100）こめ から さきを べつの ばしょに おく。
#include "global.h"
#include "constants/rematches.h"
#include "constants/flags.h"

#if IS_HNS
#define FLAG_TRI_REGISTERED_EXTRA_START (EXT_FLAGS_START + 0xF40) // 0xF40〜0xF5F（32こ）
#define TRAINER_REGISTERED_FLAG(i) ((u32)(i) < REMATCH_TRI_EXTRA_START ? TRAINER_REGISTERED_FLAGS_START + (i) : FLAG_TRI_REGISTERED_EXTRA_START + (i) - REMATCH_TRI_EXTRA_START)
static inline u8 *TriRematchSlot(u32 i)
{
    if (i < MAX_REMATCH_ENTRIES)
        return &gSaveBlock1Ptr->trainerRematches[i];
    return &gSaveBlock3Ptr->triRematches[i - MAX_REMATCH_ENTRIES];
}
#define TRAINER_REMATCH(i) (*TriRematchSlot(i))
#else
#define TRAINER_REGISTERED_FLAG(i) (TRAINER_REGISTERED_FLAGS_START + (i))
#define TRAINER_REMATCH(i) (gSaveBlock1Ptr->trainerRematches[i])
#endif

#endif // GUARD_TRI_REMATCH_H
