#ifndef GUARD_KJ_H
#define GUARD_KJ_H

void KJ_StartJohto(void);
bool32 KJ_IsFirstKanto(void);

// 1しゅうめの　カントー（ジョウトへ　いく　まえ）は　ファイアレッドと　おなじ　うごき
#define IS_FRLG_KJ (IS_FRLG || (IS_HNS && KJ_IsFirstKanto()))
#define IS_HNS_KJ  (IS_HNS && !KJ_IsFirstKanto())

// ずかん: ジョウトで　オーキドに　ずかんを　ジョウトたいおうに　して　もらうまでは　カントーずかん
bool32 KJ_UseKantoDex(void);
#define IS_FRLG_DEX (IS_FRLG || (IS_HNS && KJ_UseKantoDex()))
#define IS_HNS_DEX  (IS_HNS && !KJ_UseKantoDex())

#endif // GUARD_KJ_H
