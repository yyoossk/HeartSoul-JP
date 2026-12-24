#ifndef GUARD_LEVEL_SCALING_H
#define GUARD_LEVEL_SCALING_H

#include "wild_encounter.h"

struct Trainer;

u32 LevelScale_CountLeagues(void);
u32 LevelScale_Curve(void);
s32 LevelScale_TrainerShift(const struct Trainer *trainer, u32 monsCount);
s32 LevelScale_WildShift(const struct WildPokemon *wildPokemon, enum WildPokemonArea area);
s32 LevelScale_WildShiftRange(const struct WildPokemon *wildPokemon, u32 start, u32 n);
s32 LevelScale_FishingShift(const struct WildPokemon *wildPokemon, u32 wildMonIndex);
u32 LevelScale_WildCap(void);
u32 LevelScale_Apply(u32 level, s32 shift);
u32 LevelScale_Devolve(u32 species, u32 level);
u32 LevelScale_Evolve(u32 species, u32 level);

#endif // GUARD_LEVEL_SCALING_H
