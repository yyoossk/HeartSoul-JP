#ifndef GUARD_HNS_OUTBREAK_H
#define GUARD_HNS_OUTBREAK_H

void HnsOutbreak_UpdatePerDay(u16 days);
bool8 HnsOutbreak_TryTriggerCall(void);
bool32 HnsOutbreak_GetActive(u16 *species, u16 *mapSec);

#endif // GUARD_HNS_OUTBREAK_H
