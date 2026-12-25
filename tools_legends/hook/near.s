.thumb
.syntax unified
.global NearHook
NearHook:
 movs r3,#0x23
 ldrb r3,[r4,r3]
 lsls r3,r3,#0x1a
 push {r2}
 movs r2,r5
 subs r2,#0xA1
 cmp r2,#9
 bls 1f
 cmp r5,#0xBA
 beq 1f
 cmp r5,#0xF6
 beq 2f
 cmp r5,#0xF5
 bne 3f
 movs r5,#0x34
 b 1f
2: movs r5,#0x77
1: movs r3,#0
3: pop {r2}
 cmp r3,#0
 bx lr
