.syntax unified
.thumb
 movs r3,r5
 movs r2,#128
 lsls r2,r2,#2
 adds r0,r1,r2
1: ldrb r2,[r0]
 adds r0,#1
 cmp r2,#255
 beq 2f
 strb r2,[r3]
 adds r3,#1
 b 1b
2: subs r3,#1
 ldrb r2,[r3]
 cmp r2,#0
 beq 2b
 adds r3,#1
 .hword 0x4800+((0x1be09c-((0x1bdf66+32+4)&~3))/4)
3: ldrb r2,[r0]
 strb r2,[r3]
 adds r0,#1
 adds r3,#1
 cmp r2,#255
 bne 3b
