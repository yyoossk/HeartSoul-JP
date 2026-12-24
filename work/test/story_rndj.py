from story_rnd import *
import story_rnd
def prep(b):
    b.clear_flag(0x500+348); b.clear_flag(0x23B); b.clear_flag(0x964)
    b.log('BADGES', [b.flag(f'FLAG_BADGE0{i}_GET') for i in range(1,9)], 'startnuz', b.flag('FLAG_START_NUZLOCKE'), 'johto', b.flag('FLAG_KJ_JOHTO_STARTED'))
    s3=b.r32(b.S['gSaveBlock3Ptr'])+16
    b.cmd('w8 %x 0'%(s3+12)); b.cmd('w8 %x 0'%(s3+13)); b.cmd('w8 %x 0'%(s3+14)); b.cmd('w8 %x 0'%(s3+15)); b.cmd('w8 %x 0'%(s3+16)); b.cmd('w8 %x 0'%(s3+17))
    return True
STEPS=[('setchal',),('prep',),('map','MAP_ROUTE43_HNS'),('talk','Route43_EventScript_Spencer'),('busy',),('enc',3)]
def nosc(b):
    s3=b.r32(b.S['gSaveBlock3Ptr'])+16
    b.cmd('w8 %x %x'%(s3+11,b.r8(s3+11)&~4)); b.cmd('w8 %x 0'%(s3+12+5))
    return True
if os.environ.get('NOSC'): STEPS=STEPS[:4]+[('nosc',),('enc',3)]
