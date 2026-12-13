# エメラルド・FRLG の「0 に潰された」フラグと、HnS と番号がぶつかるエメラルドの変数に
# SaveBlock3 の拡張領域の番号をわりあてる（一度だけ実行）
import re, sys
FH='include/constants/flags_hns.h'
src=open(FH).read().split('\n')
start=next(i for i,l in enumerate(src) if 'Emerald/FRLG stubs' in l)
n=0; seen=set()
for i in range(start,len(src)):
    m=re.match(r'#define (FLAG_\w+)(\s+)(0|FLAG_HIDDEN_ITEMS_START)\s*(//.*)?$',src[i])
    if m and m.group(1) not in seen:
        seen.add(m.group(1))
        src[i]='#define %s%s(EXT_FLAGS_START + 0x%03X)%s'%(m.group(1),m.group(2),n,(' '+m.group(4)) if m.group(4) else '')
        n+=1
open(FH,'w').write('\n'.join(src))
print('ext flags',n)
V=open('include/constants/vars.h').read(); H=open('include/constants/vars_hns.h').read()
hn=set(re.findall(r'#define (VAR_\w+)',H))
em=[(a,int(b,16)) for a,b in re.findall(r'#define (VAR_\w+)\s+(0x40[0-9A-Fa-f]{2})',V)]
em=[a for a,b in em if b>=0x4010 and a not in hn]
out=['#ifndef GUARD_CONSTANTS_VARS_EXT_HNS_H','#define GUARD_CONSTANTS_VARS_EXT_HNS_H','',
     '// 3ちほうばん: エメラルドの変数を SaveBlock3 の拡張領域へ（HnS の変数と番号がぶつかるため）','']
for i,a in enumerate(em):
    out+=['#undef %s'%a,'#define %s (EXT_VARS_START + 0x%02X)'%(a,i)]
out+=['','#endif','']
open('include/constants/vars_ext_hns.h','w').write('\n'.join(out))
print('ext vars',len(em))
