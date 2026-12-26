typedef unsigned char u8;typedef unsigned short u16;typedef unsigned int u32;typedef signed int s32;
#define ARRAY_COUNT(a) (sizeof(a)/sizeof((a)[0]))
#define TRUE 1
#define FALSE 0
#include "kana.inc"
#include "chars.inc"
#define EOS 0xFF
u32 KbChar(u8 *ns,u32 idx,s32 x)
{
    u8 c=sKb[idx*16+x];
    if(c==0xF2||c==0xF3)
    {
        u8 *t=ns+0x1800;int i=0;
        while(i<15&&t[i+1]!=EOS)i++;
        if(t[0]==EOS)return EOS;
        u8 r=(c==0xF2)?GetDakuten(t[i]):GetHandakuten(t[i]);
        t[i]=EOS;
        return r;
    }
    return c;
}
__attribute__((naked,used,section(".text.a"))) void KbHook(void)
{
    asm("push {r0,r4,r5,lr}\n movs r1,r3\n bl KbChar\n movs r6,r0\n pop {r0,r4,r5}\n pop {r3}\n bx r3\n");
}
/* ---- narrow digits in the Japanese font: 0xA1-0xAA, '/', spacer 0xF6, Lv 0xF5 */
#include "wfn.inc"
static inline u32 conv(u32 *g)
{
    u32 c=*g;
    if((c>=0xA1&&c<=0xAA)||c==0xBA)return 1;
    if(c==0xF6){*g=0x77;return 1;}
    if(c==0xF5){*g=0x34;return 1;}
    return 0;
}
#define W(n) __attribute__((used)) u32 W##n(u16 gg,int j){u32 g=gg;if(conv(&g))j=0;return ((u32(*)(u16,int))F##n)(g,j);}
W(0) W(1) W(2) W(3) W(4) W(5) W(6) W(7) W(8) W(9) W(10) W(11) W(12)

/* ---- 小さい字（バトルの表示） */
#include "tiny.inc"
#define KW(c) (tB2G[c]!=0xFF&&tB2G[c]&&tGlw[c])
static s32 tinydraw(s32 x,s32 y,const u8 *s,u32 col,u32 w,u32 h,u32 *buf)
{
    for(;*s;s++)
    {
        u32 c=*s;s32 r,i;
        if(c==0x0F&&s[1])
        {
            c=*++s;
            for(r=0;r<7;r++){u32 b=tWb[c*7+r];s32 yy=y-1+r;if((u32)yy<h)for(i=0;b;i++,b>>=1)if(b&1){s32 xx=x+i;if((u32)xx<w*8){u32 *p=buf+((yy>>3)*w+(xx>>3))*8+(yy&7);u32 q=(xx&7)*4;*p=(*p&~(15u<<q))|(col<<q);}}}
            x+=tWu[c]*4;continue;
        }
        if(tGlw[c])
        {
            for(r=0;r<7;r++){u32 b=tGl[c*8+r];s32 yy=y-1+r;
                if(b&&(u32)yy<h)for(i=0;i<8;i++)if(b&(0x80>>i)){s32 xx=x+i;if((u32)xx<w*8){u32 *p=buf+((yy>>3)*w+(xx>>3))*8+(yy&7);u32 q=(xx&7)*4;*p=(*p&~(15u<<q))|(col<<q);}}}
            x+=8;
        }
        else
        {
            u32 b=tSm[c];
            for(r=0;r<5&&b;r++)for(i=0;i<3;i++,b>>=1)if(b&1){s32 xx=x+i,yy=y+r;if((u32)xx<w*8&&(u32)yy<h){u32 *p=buf+((yy>>3)*w+(xx>>3))*8+(yy&7);u32 q=(xx&7)*4;*p=(*p&~(15u<<q))|(col<<q);}}
            x+=4;
        }
    }
    return x;
}
__attribute__((used)) s32 TinyA(s32 x,s32 y,const u8 *s,u32 col){return tinydraw(x,y,s,col,*(u32*)0x3002614,*(u32*)0x3002618,*(u32**)0x3002610);}
__attribute__((used)) s32 TinyB(s32 x,s32 y,const u8 *s,u32 col){return tinydraw(x,y,s,col,*(u32*)0x3001920,*(u32*)0x3001924,*(u32**)0x3001928);}
static u32 units(const u8 *s){u32 n=0;for(;*s;s++){if(*s==0x0F&&s[1]){s++;n+=tWu[*s];}else n+=tGlw[*s]?2:1;}return n;}
__attribute__((used)) u32 TinyLen(const u8 *s){return units(s-1)-1;}
__attribute__((used)) void TinyEnc(u8 *d,const u8 *s,u32 n)
{
    const u8 *t=tG2B;u32 i=0;
    while(*s!=0xFF&&i+1<n)
    {
        u32 c=*s++;
        if(c==0xFC){c=*s;if(c==0xFF)break;if(c==0x15)t=tG2B;if(c==0x16)t=tG2A;if(c<=28){u32 k=tFc[c];while(k--){if(*s==0xFF)goto e;s++;}}else s++;continue;}
        if(c==0xFD){if(*s==0xFF)break;s++;continue;}
        c=t[c];if(c)d[i++]=c;
    }
e:  d[i]=0;
}
__attribute__((used)) u8 *TinyDec(u8 *d,const u8 *s,u32 n)
{
    u32 i=0;for(;*s&&i+1<n;s++){u32 c=tB2G[*s];if(c!=0xFF)d[i++]=c;}
    d[i]=0xFF;return d;
}

__attribute__((used)) unsigned long long TinySplit(u8 *s)
{
    s32 len=0,w=0,best=-1,bd=999,x=0,i;
    for(i=0;s[i];i++)w+=tGlw[s[i]]?2:1;
    len=i;
    if(w<=28)return ((unsigned long long)0xFFFFFFFFu<<32)|(u32)(len?len:1);
    for(i=0;i<len;i++)
    {
        if(s[i]==' '&&i){s32 d=x>28?99+x:(w-x-1>28?50+w-x:(2*x>w?2*x-w:w-2*x));if(d<bd){bd=d;best=i;}}
        x+=tGlw[s[i]]?2:1;
    }
    if(best<0||(bd>=50&&w<=56))
    {
        for(i=0,x=0;i<len&&x<(w+1)/2;i++)x+=tGlw[s[i]]?2:1;
        if(len<57){s32 k;for(k=len;k>=i;k--)s[k+1]=s[k];s[i]=' ';len++;}
        best=i;
    }
    /* わざの説明の1行目が長いと、つかまえた印のボールに字がかくれる：最後のすきまを1つ減らす */
    {
        s32 g=-1,c=0;
        for(i=0,x=0;i<best;i++){if(s[i]==' ')g=i;x+=tGlw[s[i]]?2:1;}
        for(;i<len;i++)if(s[i]==':')c=1;
        if(c&&x>27&&g>0){for(i=g;s[i];i++)s[i]=s[i+1];best--;len--;}
    }
    return ((unsigned long long)(u32)best<<32)|(u32)(len<29?29:len);
}

__attribute__((used)) void Tiny2(u8 *d,u8 *s)
{
    unsigned long long r=TinySplit(s);s32 k=(s32)(r>>32),i,j=0;
    d[58]=0;
    if(k<0){for(i=0;i<57&&s[i];i++)d[i]=s[i];d[i]=0;return;}
    for(i=0;i<k&&i<57;i++)d[i]=s[i];
    d[i]=0;
    for(i=k+1;s[i]&&j<56;i++)d[58+j++]=s[i];
    d[58+j]=0;
}

/* タッグバトルの文を2行に分ける（1行 58 = 232ドットまで） */
__attribute__((used)) void TagSplit(u8 *d,const u8 *s)
{
    s32 n,w=0,x=0,i,best=-1,bd=9999,j=0;
    for(n=0;s[n];n++){if(s[n]==0x0F&&s[n+1]){n++;w+=tWu[s[n]];}else w+=tGlw[s[n]]?2:1;}
    if(w>58)
    {
        for(i=0;i<n;i++)
        {
            if(s[i]==' '){s32 a=x,b=w-x-1,k=a>b?a-b:b-a;if(a>58)k+=1000+a;if(b>58)k+=500+b;if(k<bd){bd=k;best=i;}}
            x+=tGlw[s[i]]?2:1;
        }
        if(bd>=500){for(i=0,x=0;i<n&&x<57;i++)x+=tGlw[s[i]]?2:1;best=i;}
    }
    if(best<0)best=n;
    for(i=0;i<best&&i<59;i++)d[i]=s[i];
    d[i]=0;
    if(s[best]==' ')best++;
    for(i=best;i<n&&j<59;i++)d[60+j++]=s[i];
    d[60+j]=0;
}

#define GSW ((s32(*)(u32,const u8*,s32))0x82cd77d)
#define ATP ((void(*)(u32,u32,u32,u32,const u8*,s32,const u8*))0x81c2f29)
__attribute__((used)) s32 FitText(u32 win,u32 x,u32 y,u32 col,const u8 *s,s32 mw)
{
    u8 c[4];s32 w=GSW(0,s,0),n,i,cum=0,lw;u8 b[2];
    c[0]=0;c[1]=col;c[2]=2;c[3]=0;
    for(n=0;s[n]!=0xFF;n++)if(s[n]>=0xF7)mw=0;
    if(mw<=0||w<=mw||n<2){ATP(win,0,(u8)x,(u8)y,c,-1,s);return w;}
    b[1]=0xFF;b[0]=s[n-1];lw=GSW(0,b,0);if(lw>7)lw=7;
    for(i=0;i<n;i++)
    {
        b[0]=s[i];
        ATP(win,0,(u8)(x+cum*(mw-lw)/(w-lw)),(u8)y,c,-1,b);
        cum+=GSW(0,b,0);
    }
    return mw;
}
__attribute__((used)) void TinyCtr(s32 x,s32 y,const u8 *s,u32 col){const u8 *t=s;while(*t)if(tGlw[*t++])x-=2;TinyA(x,s[0]&&tGlw[s[0]]?y-2:y,s,col);}
/* タイプの札2つが入る分だけ、相手の名前の幅をせまくする */
__attribute__((used)) u32 TagNeed(const u8 *hud)
{
    u32 n=0,i;
    for(i=110;i<112;i++){u32 t=hud[i];if(t&&t<=19)n+=units(((const u8*const*)0x917e248)[t-1]);}
    return 18+4*n;
}
__attribute__((naked,used)) void NameMax(void)
{
    asm("push {r3,lr}\n movs r0,r4\n bl TagNeed\n pop {r3}\n sub r3,r3,r0\n pop {r1}\n str r3,[sp,#8]\n bx r1\n");
}
/* 状態の札：相手は名前の枠の左、自分は「けいけん」の場所に出す */
#define LABEL ((s32(*)(s32,s32,const u8*,u32))0x8207e4d)
__attribute__((used)) void FoeStatus(const u8 *hud)
{
    u32 t=hud[19];const u8 *s=((const u8*const*)0x8d88348)[t];
    LABEL(120-(4*units(s)+3),17,s,((const u8*)0x8d88340)[t]);
}
__attribute__((used)) void MyStatus2(s32 x,s32 y,const u8 *s,const u8 *hud)
{
    u32 t=hud[20];const u8 *b=*(const u8*const*)0x81e83c8;
    if(t)LABEL(4,26,*(const u8*const*)(b+116+4*t),b[108+t]);
    else TinyA(x,y,s,6);
}
__attribute__((naked,used)) void MyStatus(void){asm("mov r3,r10\n push {lr}\n bl MyStatus2\n pop {r0}\n bx r0\n");}
__attribute__((used)) s32 FitLen(const u8 *s,s32 mw){s32 w=GSW(0,s,0);return mw>0&&w>mw?mw:w;}

/* ==== 元パッチのバグの修正 ==== */
#include "msg.inc"
#define ZB ((u8*)0x201FDB4)
#define ZMON(s) (*(u8**)(ZB+0xA4+4*(s)))
#define GMD ((u32(*)(void*,s32,void*))0x826883D)
#define ABIL ((u32(*)(u32))0x81DF729)
#define CHFORM ((void(*)(void*,u32))0x81E8D9D)
#define REOBJ ((void(*)(void*,void*))0x8139031)
#define PARTY ((u8*)0x20002D8)
#define OBJS ((u8*)0x20009A8)
#define NTILE 1024
/* 画像をほどく前に、入る場所があるかを確かめる（サファリなどの処理落ち） */
static u32 room(u32 n)
{
    const u8 *bm=(const u8*)0x202330C;u32 i=*(u16*)0x203BC74,r=0;
    while(i<NTILE)
    {
        u32 b;
        if(!(i&7))
        {
            b=bm[i>>3];
            if(b==0xFF){r=0;i+=8;continue;}
            if(!b){r+=8;if(r>=n)return 1;i+=8;continue;}
        }
        else b=bm[i>>3];
        if(b>>(i&7)&1)r=0;else if(++r>=n)return 1;
        i++;
    }
    return 0;
}
__attribute__((used)) u32 SheetLoad(void *t,u32 off)
{
    const u32 *src=**(const u32***)((u8*)t+12);u32 h=*src,sz=0;
    if(((u32(*)(const void*))0x8121D0D)(src))
    {
        u32 k=h&15;
        sz=k==0?(h>>8)&0xFFFF:k==8?(h<<14)>>18:((h<<14)>>18)<<2;
        if(sz&&!room(((sz+off)&0xFFFF)>>5))return 0xFFFF;
    }
    return ((u32(*)(void*,u32))0x8123A65)(t,off);
}
/* バトルのポケモンの、歩いている姿 */
static u8 *objof(u32 side)
{
    u32 i;
    if(side){i=ZB[0xAC];return i<16&&(OBJS[i*0x24]&1)&&(*(u16*)(OBJS+i*0x24+4)&0x4000)?OBJS+i*0x24:0;}
    for(i=0;i<16;i++)if((OBJS[i*0x24]&1)&&OBJS[i*0x24+8]==0xFE)return OBJS+i*0x24;
    return 0;
}
static void refresh(u32 side,u8 *mon){u8 *o=objof(side);u8 *q;if(!o)return;REOBJ(o,mon);if(o[0x23]<64){q=(u8*)0x201D9F4+o[0x23]*0x44+0x3F;*q=(*q&~0x10)|4;}}
struct Ill{u8 *mon,*cur;const u8 *txt;u16 hp;u8 msg,pad;u32 pid;};
#define IL ((struct Ill*)0x203F800)
/* 自分の側は交代で中身だけ入れかわるので、個体の番号も見る */
#define SAME(s,m) (IL[s].mon==(m)&&IL[s].pid==*(u32*)(m))
static u8 *Disg(u8 *mon)
{
    u32 s;if(!mon||!ZB[0])return mon;
    for(s=0;s<2;s++)if(ZMON(s)==mon&&SAME(s,mon)&&IL[s].cur)return IL[s].cur;
    return mon;
}
static u32 natab(u8 *m){return ((u32(*)(u32,u32))0x8264C45)(GMD(m,0x12,0)&0xFFFF,GMD(m,0x37,0)&0xFF)&0xFFFF;}
static u8 *pick(u32 side,u8 *mon,u32 ab)
{
    u8 *p=PARTY+(side?600:0);s32 i;
    if(mon<p||mon>=p+600||ab!=149)return mon;
    for(i=5;i>=0;i--)
    {
        u8 *m=p+100*i;u32 sp=GMD(m,0x12,0);
        if(!sp||!*(u16*)(m+0x56)||GMD(m,0x36,0))continue;
        return m;
    }
    return mon;
}
static u32 strl(const u8*s){u32 n=0;while(s[n]!=0xFF)n++;return n;}
__attribute__((used)) void BName(u32 side,u8 *d)
{
    u8 *mon=ZMON(side==1),*q=Disg(mon);u32 i;
    if(ZB[0]&&mon&&!SAME(side==1,mon))q=pick(side==1,mon,natab(mon)); /* くりだした直後 */
    if(side!=1)
    {
        GMD(q,0x10,d);
        for(i=0;i<12;i++)if(d[i]==0xFF)return;
        d[12]=0xFF;return;
    }
    i=*(u16*)(ZB+0x1C0);
    if(q!=mon||!i||mon!=*(u8**)(ZB+0x1C8))i=GMD(q,0x12,0)&0xFFFF;
    if(i>0x625)i=0;
    {const u8 *s=(const u8*)0x894F92C+i*0x10C+0x2C;while(*s!=0xFF)*d++=*s++;*d=0xFF;}
}
#define SAY ((void(*)(const u8*))0x81DE84D)
/* ダブルバトルで後ろに立っているゾロアーク（0xE7=相手 0xE8=自分） */
static void partner(u32 s)
{
    u32 i,k;u8 *p=PARTY+(s?600:0);
    for(i=0;i<16;i++)
    {
        u8 *o=OBJS+i*0x24,*q;
        if(!(o[0]&1)||o[8]!=(s?0xE7:0xE8)||(*(u16*)(o+4)&0x7FF)!=571)continue;
        for(k=0;k<6;k++)
        {
            u8 *m=p+100*k;
            if(m==ZMON(s)||(GMD(m,0x12,0)&0xFFFF)!=571||!*(u16*)(m+0x56)||pick(s,m,natab(m))==m)continue;
            REOBJ(o,m);
            if(o[0x23]<64){q=(u8*)0x201D9F4+o[0x23]*0x44+0x3F;*q=(*q&~0x10)|4;}
            break;
        }
    }
}
static void tick(void)
{
    u32 s;
    for(s=0;s<2;s++)
    {
        struct Ill *p=IL+s;u8 *m=ZMON(s);u32 hp;
        if(!m)continue;
        hp=*(u16*)(m+0x56);
        if(!SAME(s,m))
        {
            p->mon=m;p->pid=*(u32*)m;p->hp=hp;p->msg=0;p->cur=pick(s,m,natab(m));
            if(p->cur!=m)refresh(s,m);
            partner(s);
        }
        else if(p->cur!=m&&((hp<p->hp&&ZB[2]==9&&ZB[0xBD]!=s)||!hp||ABIL(s)!=149))
        {
            p->cur=m;refresh(s,m);if(hp){p->msg=50;p->txt=sIllEnd;}
        }
        p->hp=hp;
        if(p->msg&&!--p->msg&&hp){BName(s,(u8*)0x20010E0);SAY(p->txt);}
    }
}
__attribute__((used)) u32 MonDataD(u8 *mon,s32 f,void *b)
{
    if(f==0x10&&ZB[0]&&mon==ZMON(0))tick();
    return GMD(Disg(mon),f,b);
}
__attribute__((used)) u32 GenderD(u8 *mon){return ((u32(*)(void*))0x81DE201)(Disg(mon));}
__attribute__((used)) u32 TypeD(u8 *mon,u32 k){return ((u32(*)(void*,u32))0x81DF4E5)(Disg(mon),k);}
/* 後ろに控えるゾロアークも化けて見せる */
static u8 *Disg2(u8 *mon)
{
    u32 s;
    if(!mon||!ZB[0]||mon==ZMON(0)||mon==ZMON(1))return Disg(mon);
    for(s=0;s<2;s++){u8 *p=PARTY+(s?600:0);if(mon>=p&&mon<p+600)return pick(s,mon,natab(mon));}
    return mon;
}
__attribute__((used)) u32 MonGfx(u8 *mon,void *a,void *b,void *c){u32 r=((u32(*)(void*,void*,void*,void*))0x8146F6D)(Disg2(mon),a,b,c);if(*(u32*)a==1156)*(u32*)a=681;return r;}
/* ギルガルド */
#define SHIELD 681
#define BLADE 1156
static void bench(u8 *act){u32 i;for(i=0;i<6;i++){u8 *m=PARTY+100*i;if(m!=act&&(GMD(m,0x12,0)&0xFFFF)==BLADE)CHFORM(m,SHIELD);}}
__attribute__((used)) void DeductPP(u32 side,u32 move)
{
    u8 *m=ZMON(side);
    if(m)
    {
        u32 sp=GMD(m,0x12,0)&0xFFFF,to=0;
        if(sp==SHIELD||sp==BLADE)
        {
            u32 st=(((const u8*)0x89B68F4)[move*0x44+2]>>5)&3;
            if(sp==SHIELD&&move&&move<=0x3A6&&st!=2)to=BLADE;
            if(sp==BLADE&&move==588)to=SHIELD;
            if(to&&ABIL(side)==176){CHFORM(m,to);IL[side].msg=60;IL[side].txt=to==BLADE?sBlade:sShield;}
        }
        bench(ZMON(0));
    }
    ((void(*)(u32,u32))0x81E8B59)(side,move);
}
__attribute__((used)) void Revert(u8 *act)
{
    u32 s,ill=IL[0].mon&&IL[0].cur!=IL[0].mon;
    for(s=0;s<2;s++){IL[s].mon=0;IL[s].cur=0;IL[s].msg=0;}
    {u8 *f=ZMON(1);if(f&&(GMD(f,0x12,0)&0xFFFF)==BLADE)CHFORM(f,SHIELD);}
    if(ZMON(0)&&(ill||(GMD(ZMON(0),0x12,0)&0xFFFF)==BLADE))ill=1;
    bench(0);
    ((void(*)(u8*))0x81E8DE5)(act);
    if(ill)refresh(0,ZMON(0));
}

/* 「○○は △△を　くりだした！」の名前 */
__attribute__((used)) u32 SendSp(u8 *mon,s32 f,void *b){return GMD(pick(1,mon,natab(mon)),f,b);}

/* マップを組み直している間は、色を画面に送らない（1コマだけ乱れるのを防ぐ） */
#define NOPAL (*(volatile u8*)(0x20012D8+0x12))

static void unquiet(u32 old){NOPAL=(NOPAL&~1)|old;}
__attribute__((used)) void MapBack(u32 a,u32 b)
{
    u32 o=NOPAL&1;NOPAL|=1;
    ((void(*)(u32,u32))0x81DDE61)(a,b);
    unquiet(o);
}
__attribute__((used)) void MapBackBlack(u32 a,u32 b)
{
    u32 o=NOPAL&1;NOPAL|=1;
    ((void(*)(u32,u32))0x81DDE61)(a,b);
    ((void(*)(u32,u32,u32))0x8245821)(0xFFFFFFFF,16,0);
    unquiet(o);
}
__attribute__((used)) void MapPal(void *lay){NOPAL|=1;((void(*)(void*))0x8196699)(lay);}
__attribute__((used)) void MapPalEnd(u32 sel,u32 a,u32 b,u32 c,u32 d){((void(*)(u32,u32,u32,u32,u32))0x8244FA5)(sel,a,b,c,d);NOPAL&=~1;}

/* 入れかえの画面を開く間は、枠の面を消しておく（並びだけ先に変わり、数コマ乱れて見えるのを防ぐ） */
#define VBCB (*(volatile u32*)(0x3003698+0xC))
__attribute__((used)) void PickOpen(void *a,u32 b,u32 c,u32 d)
{
    volatile u16 *io=(volatile u16*)0x4000000;u32 cb=VBCB;VBCB=0;*io&=~0x100;
    ((void(*)(void*,u32,u32,u32))0x8240801)(a,b,c,d);
    VBCB=cb;
    while(io[3]>=160);
    while(io[3]<160); /* 新しい絵が入るのを待ってから出す */
    *io|=0x100;
}
