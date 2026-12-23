"""places and drawing for tightring"""
import sys;sys.path[:0]=['/home/claude/px/vid/tightring','/home/claude/px']
from kit import *
import kit,functools,people
from people import Man
D_='/home/claude/px/vid/tightring/';ld=lambda n:pickle.load(open(D_+f'a/{n}.pkl','rb'))
BB=np.tile(B8+.5,(70,70));Bz=BB-.5
AN=ld('anat');TO=ld('torso');HN=ld('hand');SI=ld('sink');FRI=ld('fridge');PI=ld('pip');FG=ld('finger');GM=ld('gmap');DP=ld('deep');BUST=Man('bust');SB=ld('sinkb')
mix=lambda a,b,k:np.clip(a.astype(float)*(1-k)+b.astype(float)*k,0,255).astype(np.uint8)
_b=kit._b
def noi(h,w,s,seed):return noise(h,w,s,seed)
# ------------------------------------------------ kitchen
OLV=hx('0c1410 16241a 223628 2f4a36 3f6046 547a5a 6e9572 90b08e b6ccae dce6d0');NGT=hx('060a10 0a1218 101c22 18282c 223638 2e4644 3e5852 546e64 70887a 94a896')
WOOD=hx('180c08 2c160c 442414 5e341c 7a4826 966034 b27c4a cc9c68 e2be92 f4dec0');STO=hx('1a1a20 2c2c34 44444c 5e5e66 7a7a80 98989c b6b6b6 d0d0cc e6e4de f8f6f0');STL=hx('10141a 1e252e 303a46 46525f 60707e 7e909c a0b0b8 c0ccd0 dee6e6 f8fcfa')
def tiles(pal,seed=3,gl=(70,120,120),lv=0.):
    v=.42+.05*noi(H,W,14,seed)+.34*np.exp(-((X_-gl[0])**2+(Y_-gl[1])**2)/(2*gl[2]**2))+lv;s=30;x=(X_%s);y=(Y_%s);r=np.random.default_rng(seed);tn=r.uniform(-.05,.05,(20,12))[(Y_//s).astype(int),(X_//s).astype(int)];v=v+tn+.10*((y<3)|(x<3))-.12*((y>s-4)|(x>s-4));im=ramp(np.clip(v,0,.99),pal,.9);g=(x<1)|(y<1);im[g]=pal[1];return im
def window(im,x0,y0,x1,y1,night):
    im[y0-7:y1+9,x0-7:x1+7]=(30,18,14);im[y0-6:y1+6,x0-6:x1+6]=WOOD[6];im[y0-6:y0-4,x0-6:x1+6]=WOOD[8];v=np.linspace(.1,.9,y1-y0)[:,None]+.05*noi(y1-y0,x1-x0,9,4);p=hx('060a1c 0a1230 121e48 1c2e62 2c447c 40608e') if night else hx('5aa0c8 7cbcd8 a0d2e2 c8e6e6 f0ecd0 fce4b0');im[y0:y1,x0:x1]=ramp(np.clip(v,0,.99),p,.9)
    if night:
        r=np.random.default_rng(6)
        for _ in range(26):im[r.integers(y0,y1-40),r.integers(x0,x1)]=(210,220,250)
        cv2.circle(im,(x1-24,y0+26),11,(236,232,206),-1);cv2.circle(im,(x1-29,y0+23),9,tuple(int(c) for c in p[1]),-1)
    r=np.random.default_rng(9);x=x0
    while x<x1:
        w=r.integers(9,20);h=r.integers(14,42);im[y1-h:y1,x:min(x1,x+w)]=(10,12,26) if night else (120,150,150)
        for yy in range(y1-h+4,y1-3,6):
            for xx in range(x+3,min(x1,x+w)-2,5):
                if r.random()<.45:im[yy:yy+2,xx:xx+2]=(250,200,100) if night else (190,206,196)
        x+=w
    m=(x0+x1)//2;im[y0:y1,m-2:m+2]=WOOD[5];im[(y0+y1)//2-2:(y0+y1)//2+2,x0:x1]=WOOD[5];im[y1+5:y1+10,x0-10:x1+10]=WOOD[7]
def room(night):
    im=tiles(NGT if night else OLV,3,(60,150,130) if night else (210,120,140),-.06 if night else .04);window(im,168,46,272,196,night);
    im[232:240]=WOOD[2];im[226:232]=WOOD[6];im[226:228]=WOOD[8]                 # shelf
    for x,h,c in((14,34,hx('5a1c10 a03c20 e07840 ffb888')),(42,26,hx('1c3c44 2e6a70 54a0a0 a8dcd4')),(66,40,hx('4a3a10 8a6c1c d0a83c fae08c')),(252,30,hx('2a1c40 4e3870 8468ac c8b0e0'))):
        c=mix(c,np.uint8([20,30,50]),.45 if night else 0);yy,xx=np.mgrid[0:h,0:22];v=.35+.5*np.cos((xx-7)/10.)-.1*(yy/h);im[226-h:226,x:x+22]=ramp(np.clip(v,0,.99),c,.8);im[226-h:226,[x,x+21]]=(16,10,14);im[226-h-4:226-h+1,x+2:x+20]=mix(WOOD[5:6],np.uint8([20,30,50]),.3 if night else 0)[0];im[226-h-5,x+2:x+20]=(16,10,14)
    return im
ROOM=[room(0),room(1)]
def lamp(im,t,k=1.):
    """warm hanging lamp"""
    x=60;cv2.line(im,(x,0),(x,52),(16,12,16),2);p=np.array([(x-26,78),(x-12,54),(x+12,54),(x+26,78)]);cv2.fillPoly(im,[p],(196,112,34));cv2.polylines(im,[p],True,(24,12,10),1);im[76:81,x-20:x+20]=(255,240,180);q=np.clip(1-np.abs(X_-x)/(18+(Y_-78)*.62),0,1)*(Y_>80)*np.clip(1-(Y_-80)/300,0,1);m=q*.42*k>BB[:H,:W]*.75;im[m]=np.clip(im[m]*1.18+np.array([40,26,6]),0,255).astype(np.uint8)
def counter(im,t,night,water=0.):
    y=378;v=.50+.10*noi(H,W,3,8)+.10*np.sin(X_*.05);p=mix(STO,np.uint8([26,34,60]),.40 if night else 0);k=(Y_>=y)&(Y_<414);im[k]=ramp(np.clip(v+.16*(Y_<y+3),0,.99),p,.9)[k];im[y-1]=(14,12,18)
    e=((X_-226)/62)**2+((Y_-397)/13)**2;S=mix(STL,np.uint8([20,30,60]),.25 if night else 0);im[e<1.15]=S[8];im[e<1]=ramp(np.clip(.55-(Y_-388)*.028+.12*np.sin(X_*.2),0,.99),S,.8)[e<1];im[(e>1.15)&(e<1.28)]=(20,20,28)
    k=(Y_>=414);c=mix(WOOD,np.uint8([16,28,40]),.42 if night else .05);d=(X_%100);vv=.40+.08*np.sin(Y_*.35+3*np.sin(X_*.03))-.25*((d<4)|(d>95))+.12*((d>8)&(d<11));im[k]=ramp(np.clip(vv,0,.99),c,.8)[k];im[414:417]=(14,10,14)
    P=bez([(278,386),(280,300),(226,296),(224,348)],26).astype(np.int32)
    for th,cc in((11,(16,18,26)),(9,tuple(int(z) for z in S[4])),(5,tuple(int(z) for z in S[6])),(2,(250,252,250))):cv2.polylines(im,[P-(2 if th==2 else 0)],False,cc,th)
    if water>0:
        w=4;yy=np.arange(352,394);im[352:394,222:228]=np.where(((np.arange(6)[None]+yy[:,None]//3+int(t*40))%4<2)[...,None],np.uint8([190,226,240]),np.uint8([110,170,206]))
    elif int(t*30)%40<14:q=(t*30%40)/14;im[int(352+38*q*q):int(352+38*q*q)+4,223:226]=(170,216,236)
def seq(L,x):return L[int(cl(round(x*(len(L)-1)),0,len(L)-1))]
def sinkman(t,night,k,vom=None,who=None,dx=0,dy=0,sweat=0):
    im=ROOM[night].copy();lamp(im,t,1. if night else .5);d=SB if who else seq(SI['press'],k) if vom is None else seq(SI['vom'],vom);b=math.sin(t*2.2)*1.2
    if vom is None:put(im,d['im'],d['m'],150+dx,218+b+dy,1.)
    else:put(im,d['im'],d['m'],128+dx,226+b+dy,1.)
    counter(im,t,night);return im
# ------------------------------------------------ the shirt and the thumb
@functools.lru_cache(4)
def tback(night):
    a=ROOM[night];s=cv2.resize(a[60:380],(W,H),interpolation=0);s=cv2.blur(s,(5,5));s=(s//14*14);return (s*(.72 if not night else .8)).astype(np.uint8)
NB=np.array([[.62,.02,.02],[.04,.66,.04],[.05,.12,.86]])
def nightc(a,k):return a if k<=0 else np.clip(a*(1-k*np.array([.42,.44,.10]))+np.array([0,0,8])*k,0,255).astype(np.uint8)
LX,LY=TO['pix'][:2]
TN={}
def torso(t,who,A,press=None,night=0.,hand=True,jit=0.):
    """A lump 0..1.15, press = (gap in px, thumb pose 0..1)"""
    L=TO[who];top=1.15 if who=='A' else .8;i=int(cl(round(A/top*(len(L)-1)),0,len(L)-1));key=(who,i,int(night>.5))
    if key not in TN:
        im=tback(int(night>.5)).copy();m=TO['m'+who];im[m]=nightc(L[i],.55 if night>.5 else 0)[m];sd=np.roll(m,5,1)&~m;im[sd]=(im[sd]*.5).astype(np.uint8);TN[key]=im
    im=TN[key].copy()
    if hand and press is not None:
        g,pp=press;d=seq(HN[who],pp);h,w=d['m'].shape;tx,ty=d['tip'];x=LX-10-g+jit;y=LY+4-g*.45;x0,y0=int(x-tx),int(y-ty);a=nightc(d['im'],.45 if night>.5 else 0)
        for sh in(1,0):
            ox,oy=x0+(7 if sh else 0),y0+(9 if sh else 0);a0,a1,b0,b1=max(0,oy),min(H,oy+h),max(0,ox),min(W,ox+w)
            if a1>a0 and b1>b0:
                mm=d['m'][a0-oy:a1-oy,b0-ox:b1-ox];r=im[a0:a1,b0:b1]
                if sh:r[mm]=(r[mm]*.55).astype(np.uint8)
                else:r[mm]=a[a0-oy:a1-oy,b0-ox:b1-ox][mm]
    return im
def rings(v,x,y,t,c=(255,74,66),R=30):
    for j in range(3):
        q=(t*1.4+j/3)%1
        if q<.92:cv2.circle(v,(int(x),int(y)),int(R*.4+R*1.3*q),c,2 if q<.5 else 1)
# ------------------------------------------------ inside: the wall, the ring, the loop
PKB=hx('4e1220 7a2230 a23a42 c25a56 d87a6c e89a86 f4baa2 fcd6c0 ffeade').astype(float);PUB=hx('1e0a30 381248 56206a 763480 964e98 b26cae cc92c4 e4bcdc f8e8f6').astype(float);DKB=hx('0a060e 150d1a 22172a 32233a 44324c 584660 706078 928498 c0b4c4').astype(float)
YEF=hx('4a280e 744616 9c6a24 c08e3a d8ae54 eacb7c f6e4ae').astype(float);YED=hx('160c14 281624 3c2430 52363c 6a4c4a 86685e a88c7c').astype(float)
PL={0:hx('4a1c34 7c3a54 a85a72 c8808e e4aeb2 fae0da'),1:hx('2a0610 4c0c18 721620 982428 bc3a34 d85a48 ee8468 fab496'),2:hx('5a4a52 8c7a80 b8a8aa d8ccca efe8e2 fffdf8'),3:hx('54463e 8e7e6c bcac96 dccfb8 f2e8d4 fffcf0'),5:hx('3a0818 5c1024 8a2436 b04450 d07070 eca098'),6:hx('8a4a44 c88878 f0c0a8 ffe8d8'),8:hx('0a0c30 141c52 22307e 3450aa 4c72c8 6c94de 98b8ee d0e0fa'),9:hx('30040a 6a0c14 a81a20 da3430 f4604c ff9478 ffd0b8')}
def pal3(c):return PKB*(1-c)+PUB*c if c<=1 else PUB*(2-c)+DKB*(c-1)
FAT=cells(H,W,26,24,hx('24100c 422010 643616 865020 a4702e c0904a d8b270'),(66,34,14),5,jit=.36)[0]
def _deep():
    v=DP['v'].astype(float)/256;im=ramp(np.clip(.22+.05*noi(H,W,20,5),0,.99),hx('0c0a20 141230 1e1a42 2a2456'),.9);p=hx('140e2c 201642 2e1e58 3e2a6c 523a80 6a5096 8a72ae');m=DP['m'];im[m]=p[np.clip(np.floor(v*7*.9+Bz[:H,:W]*.8),0,6).astype(int)][m];im[DP['e']]=(10,6,22);return im
DEEP=_deep()
@functools.lru_cache(12)
def secbg(x0,y0,x1,y1):
    k=(Y_-y0)*(x1-x0)-(X_-x0)*(y1-y0)>0;im=DEEP.copy();im[k]=FAT[k];return im
def sec(d,t,c=0.,fa=(0,0),fv=0.,thr=.12,sp=0.,glow=0.,flow=True):
    """d baked frame; c colour 0..2 of what is beyond a>thr; fa/fv = artery/vein phase; sp dims"""
    wl=d['wl'];im=secbg(*[int(round(z)) for z in wl.ravel()]).copy();sac=d['sac'];pid=d['pid'];none=pid<0;k=(sac==1)&none;im[k]=ramp(np.clip(.30+.05*noi(H,W,9,2),0,.99),hx('1a0818 2a1024 3c1a32 502642'),.9)[k];k=(sac==2)&none;im[k]=(214,140,150);sh=(np.roll(np.roll(~none,5,0),4,1)&none);im[sh]=(im[sh]*.6).astype(np.uint8)
    v=d['v'];b=Bz[:H,:W]*.75;a=d['a']
    for i,p in PL.items():
        m=pid==i
        if m.any():im[m]=p[np.clip(np.floor(v[m]/256*len(p)+b[m]),0,len(p)-1).astype(int)]
    out=a+b*.5>thr
    for i,(p0,p1) in {4:(PKB,pal3(c)),7:(YEF,YEF*(1-min(1,c*.62))+YED*min(1,c*.62))}.items():
        m=pid==i;ix=np.clip(np.floor(v/256*len(p0)+b),0,len(p0)-1).astype(int);q=m&~out;im[q]=p0[ix[q]];q=m&out;im[q]=np.clip(p1[ix[q]],0,255)
    if c>1:                                       # stagnant blood darkens the vessels too
        q=((pid==8)|(pid==9))&out;im[q]=np.clip(im[q]*(1-.45*(c-1))+np.array([14,6,20])*(c-1),0,255).astype(np.uint8)
    im[d['e']]=(20,3,14)
    if flow:
        for nm,code,ph,co in(('art',9,fa,(255,214,190)),('vein',8,fv,(170,200,255))):
            P=d[nm];n=len(P)
            ph_=ph if np.isscalar(ph) else ph[0]
            for j in range(16):
                u=((j/16+ph_*(1 if nm=='art' else -1))%1)*(n-1);i=int(u);x,y=P[i]*(1-u+i)+P[min(n-1,i+1)]*(u-i);x,y=int(x),int(y)
                if 1<x<W-2 and 1<y<H-2 and pid[y,x]==code:
                    w=im[y-1:y+2,x-1:x+2];w[:]=co;w[2,2]=w[0,0]=(120,30,40) if nm=='art' else (40,60,140)
    return im
def ringpos(d):i=int(np.argmin(np.abs(d['vp']-.05)));return d['vein'][i]
def hud(v,t,c,t0,x=20,y=26):
    """COLOUR strip of the loop"""
    y=int(lp(-60,y,ss(t,t0,t0+.16)))
    if y<-46:return
    w,h=230,46;a=max(0,y);v[a+3:y+h+3,x+3:x+w+3]=(6,6,10);v[a:y+h,x:x+w]=(16,12,26);cc=pal3(c)[4];v[a:max(a,y+2),x:x+w]=np.clip(cc,0,255);
    if y>=0:
        txt(v,(x+8,y+25),'COLOUR',VT(32),(238,230,214),'lm');bx=x+96;bw=124;g=np.linspace(0,2,bw);g3=np.array([pal3(z)[5] for z in g]);bl=np.repeat(g3[None],18,0);bl[:5]=np.clip(bl[:5]*1.2+14,0,255);bl[14:]*=.7;v[y+12:y+30,bx:bx+bw]=np.clip(bl,0,255);v[y+11,bx:bx+bw]=(4,4,8);v[y+30,bx:bx+bw]=(4,4,8)
        px=bx+3+int(cl(c/2)*(bw-7));cv2.fillPoly(v,[np.array([(px-6,y+42),(px+6,y+42),(px,y+31)])],(255,250,236));v[y+10:y+32,px-1:px+2]=(255,250,236)
def pipbox(v,t,t0,kind,x=182,y=26):
    k=ss(t,t0,t0+.14);w=74;h=int(74*k)
    if h<4:return
    y0=y+(74-h)//2;q=ramp(np.clip(.5-.0045*np.mgrid[0:74,0:74][0]+0*.1,0,.99),hx('1e3a34 2e5548 42705c 5c8c72'),.9)
    d=PI['cough'][[0,1,2,1][int(t*7)%4] if kind=='cough' else 0] if kind!='lie' else PI['lie']
    if kind=='lie':
        q[50:58]=(226,220,206);q[58:64]=(120,82,50);q[64:74,8:12]=(70,46,30);q[64:74,62:66]=(70,46,30);q[44:51,56:72]=(244,240,230);a,m=d['im'][17:91,18:92],d['m'][17:91,18:92];a=np.roll(a,10,0);m=np.roll(m,10,0)
    else:a,m=d['im'][2:76,14:88],d['m'][2:76,14:88]
    q[m]=a[m]
    if kind=='cough' and int(t*7)%4>=1:
        for j,(dx,dy) in enumerate(((0,0),(5,-6),(6,6))):cv2.line(q,(56+dx,22+dy),(66+dx,20+int(dy*1.6)),(250,246,230),1)
    q=q[(74-h)//2:(74-h)//2+h];v[y0-3:y0+h+3,x-3:x+w+3]=(16,12,22);v[y0-2:y0+h+2,x-2:x+w+2]=(238,226,198);v[y0:y0+h,x:x+w]=q
# ------------------------------------------------ straight down through the ring
def xs_(cx,cy,rx,ry):return np.sqrt(((X_-cx)/rx)**2+((Y_-cy)/ry)**2),np.arctan2(Y_-cy,X_-cx)
XT=noi(H,W,1.3,11);XT2=noi(H,W,5,12);R0_=np.hypot(X_-150,(Y_-250));TH=np.arctan2(Y_-250,X_-150)
XBG=ramp(np.clip(.46+.17*np.sin(R0_*.42+2.2*np.sin(TH*5)+XT2*.8)-.0011*(R0_-100)+.05*XT-.16*((X_-150)+(Y_-250))/220,0,.99),PL[1],.9)
def cell(im,x,y,t,j,r,pal,ln):
    x,y=int(x),int(y);cv2.ellipse(im,(x,y),(r,max(2,int(r*(.6+.4*abs(math.sin(t*1.3+j)))))),(j*47+t*30)%180,0,360,ln,-1);cv2.ellipse(im,(x,y),(r-1,max(1,int((r-1)*(.6+.4*abs(math.sin(t*1.3+j)))))),(j*47+t*30)%180,0,360,pal,-1)
def xsec(t,g,ar=0.):
    """g 0..1 grip (veins flatten), ar 0..1 artery closes too"""
    im=XBG.copy();cx,cy=150,250;R=lp(104,86,g)-3*ar;b=Bz[:H,:W]
    d=R0_-R;k=(d>-2)&(d<26);v=.62-.35*(((X_-cx)+(Y_-cy))/(1.4*R))*np.where(d<12,-1,1)*.8+.10*np.sin(TH*60+d*.5)+.05*XT;im[k]=ramp(np.clip(v,0,.99),PL[3],.8)[k];im[(np.abs(d-26)<1.2)|(np.abs(d+2)<1.2)]=(24,8,14)
    ins=d<-3;im[ins]=ramp(np.clip(.66+.10*XT2+.05*XT-.0016*((X_-cx)+(Y_-cy)),0,.99),YEF.astype(np.uint8),.8)[ins];fc=(np.abs(XT2)<.06)&ins;im[fc]=(110,66,24)
    for sg in(-1,1):
        c=cy+sg*lp(56,50,g);rx,ry=lp(62,66,g),lp(40,33,g);e,a=xs_(cx,c,rx,ry);fold=.60+.10*np.sin(a*9+sg)+.03*np.sin(a*17+t);k=(e<1)&ins;vv=.60-.30*((X_-cx)/rx+(Y_-c)/ry)*np.where(e>.86,1,-.6)+.06*XT;vv=np.where(e>.84,vv+.05,vv-.02);im[k]=ramp(np.clip(vv,0,.99),pal3(g*.35).astype(np.uint8),.8)[k];k=(np.abs(e-.83)<.018)&ins;im[k]=(130,44,54);k=(e<fold)&ins;im[k]=ramp(np.clip(.22+.05*XT2+.10*(Y_-c)/ry,0,.99),PL[5],.8)[k];k=(np.abs(e-fold)<.03)&ins;im[k]=(252,206,186);k=(np.abs(e-1)<.03)&ins;im[k]=(44,8,18)
    # vein: thin wall, flattens
    vx,vy=112,cy;rx,ry=lp(23,30,g),lp(20,3.2,g);e,a=xs_(vx,vy,rx+4,ry+4);k=(e<1.0);im[(e<1.08)]=(10,10,36);im[k]=ramp(np.clip(.62-.3*((X_-vx)+(Y_-vy))/rx+.04*XT,0,.99),PL[8],.8)[k];e2,_=xs_(vx,vy,rx,ry);k=e2<1;im[k]=ramp(np.clip(.30+.05*XT2,0,.99),hx('10082a 1c0e40 2c1858 40266e'),.8)[k]
    if g<.8:
        for j in range(8):
            q=(j/8+t*.12*(1-g))%1;an=j*2.4;r=.72*math.sqrt(((j*37)%8+.5)/8);yy=vy+r*ry*math.sin(an+t*.7);
            if ry>7:cell(im,vx+r*rx*math.cos(an+t*.7),yy,t,j,5,(122,62,150),(40,14,60))
    # artery: thick wall
    ax_,ay=192,cy;ro=lp(20,18,g);ri=lp(11,8.5,g)*(1-.86*ar);ro-=3*ar;e=np.hypot(X_-ax_,Y_-ay);im[e<ro+1.6]=(30,4,10);k=e<ro;an=np.arctan2(Y_-ay,X_-ax_);im[k]=ramp(np.clip(.60-.32*((X_-ax_)+(Y_-ay))/ro+.12*np.sin(e*2.3+np.sin(an*6)),0,.99),PL[9],.8)[k];k=e<ri+1.5;im[k]=(255,206,186);k=e<ri;im[k]=(90,8,18)
    if ri>4:
        for j in range(5):an=j*1.26+t*2.2;r=ri*.55;cell(im,ax_+r*math.cos(an),ay+r*math.sin(an),t,j,4,(236,52,48),(90,6,14))
    return im,(vx,vy),(ax_,ay),R
def arrow(v,x,y,dx,dy,c=(255,214,80),s=1.):
    """chunky arrow pointing along dx,dy"""
    n=math.hypot(dx,dy);ux,uy=dx/n,dy/n;px,py=-uy,ux;L=20*s;q=np.array([(x+ux*L*.6,y+uy*L*.6),(x+px*8*s,y+py*8*s),(x+px*3.4*s,y+py*3.4*s),(x-ux*L*.7+px*3.4*s,y-uy*L*.7+py*3.4*s),(x-ux*L*.7-px*3.4*s,y-uy*L*.7-py*3.4*s),(x-px*3.4*s,y-py*3.4*s),(x-px*8*s,y-py*8*s)]).astype(np.int32);cv2.fillPoly(v,[q+1],(20,8,16));cv2.polylines(v,[q],True,(20,8,16),4);cv2.fillPoly(v,[q],c)
# ------------------------------------------------ beads behind the block
CR=AN['E'][0]
def _lum():
    P=CR['path'];pa=CR['pa'];n=len(P);i=np.arange(n)[(pa<-1.95)&(np.arange(n)>n//2)];return P[i][::-1]       # from far inside to the neck
LUMP_=_lum()
def beads(im,t,t0):
    P=LUMP_;d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];L=d[-1];r=np.random.default_rng(3);m=(CR['pid']==5);cols=[hx('6a4a10 a87a20 dcae48 fae8a4'),hx('3a5a18 5e8a2a 92bc50 d8eca0'),hx('7a3414 b45c28 e08c4c fccc98')];lay=im.copy();sl=5*math.sin(t*5.5)
    T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1)[:,None]+1e-9
    for j in range(46):
        off=r.uniform(-1,1);rr=r.uniform(5.5,8.5);stop=L-4-(j//4)*12-r.uniform(0,5);s=min(stop,-30-j*15+(t-t0+1.05)*430);back=sl*(s>=stop)*(.3+.7*(j/46));s=s-abs(back)
        if s<0:continue
        x,y=[np.interp(s,d,P[:,i]) for i in(0,1)];q=int(np.searchsorted(d,s))-1;q=max(0,min(len(P)-1,q));w=26*min(1,(L-s)/70+.22);x-=T[q,1]*off*w*.62;y+=T[q,0]*off*w*.62;_b(lay,x,y,rr,cols[j%3],(26,10,12))
    im[m]=lay[m]
# ------------------------------------------------ theatre
TE=hx('06181c 0c2a30 144048 1e5a62 2c767c 429496 64b0ac 90cac2 c0e2d8 ecf8f0')
def _theatre():
    im=ramp(np.clip(.50+.30*np.exp(-((X_-150)**2+(Y_-150)**2)/(2*110**2))+.04*noi(H,W,12,4)-.12*(Y_>330),0,.99),TE,.9);s=44;g=((X_%s)<1)|((Y_%s)<1);im[g&(Y_<330)]=TE[4]
    cv2.line(im,(150,0),(150,96),(40,60,66),6);cv2.ellipse(im,(150,122),(74,36),0,0,360,(20,34,40),-1);cv2.ellipse(im,(150,120),(71,33),0,0,360,(206,220,220),-1);cv2.ellipse(im,(150,123),(63,27),0,0,360,(120,146,150),-1)
    for x,y in((150,123),(118,120),(182,120),(134,110),(166,110),(134,136),(166,136)):cv2.ellipse(im,(x,y),(13,8),0,0,360,(255,252,226),-1);cv2.ellipse(im,(x,y),(13,8),0,0,360,(150,170,170),1)
    q=np.clip(1-np.abs(X_-150)/(46+(Y_-140)*.42),0,1)*(Y_>140);m=q*.7>BB[:H,:W];im[m]=np.clim(im[m]) if False else np.clip(im[m]*1.12+22,0,255).astype(np.uint8)
    im[330:344,78:222]=(222,236,232);im[344:350,78:222]=(120,150,150);im[322:332,88:122]=(240,246,244);im[350:420,138:162]=(110,136,142);im[350:420,138:142]=(160,184,186);im[420:430,112:188]=(70,92,100)
    for x in(34,262):im[250:360,x-16:x+16]=(150,176,178);im[250:253,x-16:x+16]=(230,240,238);im[262:290,x-11:x+11]=(16,40,46);im[300:304,x-12:x+12]=(90,116,120)
    return im
TH_=_theatre()
def _wallc():
    im=ramp(np.clip(.52+.05*noi(H,W,16,9)-.0006*(Y_-200)+.16*np.exp(-((X_-150)**2+(Y_-90)**2)/(2*100**2)),0,.99),hx('16121e 28202e 3e3040 584456 76606c 967e84 b69e9c d2beb6'),.9);k=(Y_>250);im[k]=ramp(np.clip(.40+.04*noi(H,W,9,2),0,.99),hx('10161e 1a2630 283a46 3a525e 52707a'),.9)[k];im[247:251]=(230,214,196);return im
CW=_wallc()
def door(im,op,t):
    im[188:520,42:258]=(16,14,22);x0,x1,y0=48,252,194;im[y0:H,x0:x1]=TH_[y0-150:H-150,x0:x1]
    w=102;o=int(w*op);r=np.arange(H-y0)
    for s in(0,1):
        X=np.arange(w);yy,xx=np.mgrid[0:H-y0,0:w];v=.55+.10*(xx<5)-.16*(xx>w-6)+.03*np.sin(yy*.9);d=ramp(np.clip(v,0,.99),hx('3a1608 6a2c10 9c481a c46a2a e08e48 f4b678'),.7);cxp=w-34 if s==0 else 34;e=((xx-cxp)/17)**2+((yy-70)/34)**2;d[e<1.25]=(40,30,34);d[e<1]=TE[7] if op<.02 else TE[8];d[(e<1)&((xx+yy)%23<4)]=TE[9];d[150:154]=(60,30,16);k=(yy>190);d[k]=ramp(np.clip(.55+.2*np.sin(xx*.05),0,.99),STL,.8)[k];hx_=w-12 if s==0 else 8;d[104:146,hx_:hx_+5]=(230,236,236);d[104:146,hx_+4]=(90,90,100);d[:,[0,-1]]=(26,12,10)
        if s==0 and o<w:im[y0:H,x0:x0+w-o]=d[:,o:]
        if s==1 and o<w:im[y0:H,x0+w+o:x1]=d[:,:w-o]
def lamps(im,t,on):
    x,y,w,h=66,36,168,112;im[y+4:y+h+4,x+4:x+w+4]=(10,8,14);im[y-2:y+h+2,x-2:x+w+2]=(14,12,18);im[y:y+h,x:x+w]=(30,28,40);im[y:y+2,x:x+w]=(120,116,136)
    for j,s in enumerate(('STUCK','TENDER','VOMITING')):
        cy=y+20+j*36;k=on[j];c=(255,72,60) if k else (74,32,36);cv2.circle(im,(x+20,cy),12,(8,8,12),-1);cv2.circle(im,(x+20,cy),10,c,-1);cv2.circle(im,(x+17,cy-3),3,(255,220,206) if k else (120,70,70),-1)
        if k:
            q=np.hypot(X_-(x+20),Y_-cy);g=(q>11)&(q<24)&(np.clip(1-(q-11)/13,0,1)*.7>BB[:H,:W]);im[g]=np.clip(im[g]*.6+np.array([150,40,30]),0,255).astype(np.uint8)
        txt(im,(x+42,cy),s,VT(32),(255,238,214) if k else (104,98,116),'lm')
def sign(im,on):
    x,y,w,h=84,154,132,30;im[y-2:y+h+2,x-2:x+w+2]=(14,12,18);im[y:y+h,x:x+w]=(196,30,44) if on else (70,22,32);im[y:y+2,x:x+w]=(255,120,110) if on else (110,50,56);txt(im,(x+w//2,y+h//2),'THEATRE',VT(32),(255,246,232) if on else (150,110,110),'mm')
BLK=ramp(np.clip(.52+.16*np.sin(X_*.10+1.6*np.sin(Y_*.05))+.10*noi(H,W,7,3)-.25*np.abs(X_-150)/150,0,.99),hx('123a4a 1c5a6c 2c7c8c 4aa0aa 78c0c2 b0dedc e6f6f2'),.9)
def trolley(im,y,t):
    """what he sees: blanket, his own covered feet, two rails"""
    y=int(y+1.5*math.sin(t*23))
    top=y+26*(1-np.exp(-((X_-118)/20)**2)-np.exp(-((X_-182)/20)**2)).clip(0,1)+10*((X_-150)/110)**2;k=(Y_>top)&(np.abs(X_-150)<74+(Y_-y)*.42);im[k]=BLK[k];e=(np.abs(Y_-top)<1.3)&(np.abs(X_-150)<74+(Y_-y)*.42);im[e]=(10,26,36);s=k&(np.abs(X_-150)<8)&(Y_<y+70);im[s]=(im[s]*.72).astype(np.uint8)
    for sg in(-1,1):
        a=(int(150+sg*86),y+16);b=(int(150+sg*160),H)
        for th,c in((9,(16,18,26)),(6,(150,166,176)),(2,(244,250,250))):cv2.line(im,a,b,c,th)
# ------------------------------------------------ calendar
def cal(v,x,y,k,t,circ):
    """one planned date"""
    w,h=116,122;im=np.zeros((h,w,3),np.uint8);im[:]=(246,240,224);im[:26]=(24,128,120);im[26:28]=(12,70,70);txt(im,(w//2,13),'REPAIR',VT(32),(255,250,236),'mm')
    for r in range(5):
        for c in range(7):
            if r*7+c<31:yy,xx=38+r*17,9+c*15;im[yy:yy+8,xx:xx+8]=(196,186,170);im[yy+7,xx:xx+8]=(150,140,130)
    im[[0,-1]]=(20,16,22);im[:,[0,-1]]=(20,16,22);im[72:80,69:77]=(30,40,60)
    if circ>0:cv2.ellipse(im,(73,76),(12,11),0,-90,-90+int(360*cl(circ)),(224,48,56),3)
    y0=int(lp(-h-10,y,k));a=max(0,y0)
    if y0+h>0:v[a+4:y0+h+4,x+4:x+w+4]=(v[a+4:y0+h+4,x+4:x+w+4]*.4).astype(np.uint8);v[a:y0+h,x:x+w]=im[a-y0:]
def tick(v,x,y,k,r=17):
    if k<=0:return
    R=int(r*(1+.35*math.sin(math.pi*cl(k))));cv2.circle(v,(x,y),R+2,(10,24,22),-1);cv2.circle(v,(x,y),R,(26,160,126),-1);q=np.array([(x-8,y),(x-2,y+7),(x+9,y-7)]);cv2.polylines(v,[q],False,(250,255,246),4)
def chipy(v,t,s,x=20,y=26,col=GOLD,w=96):
    v[y+3:y+39,x+3:x+w+3]=(8,6,12);v[y-1:y+35,x-1:x+w+1]=(16,12,20);v[y:y+34,x:x+w]=(30,26,40);v[y:y+2,x:x+w]=col;txt(v,(x+w//2,y+18),s,VT(32),(250,240,220),'mm')
def pain(v,t,k,t0,x=20,y=26):
    y=int(lp(-50,y,ss(t,t0,t0+.15)));w,h=230,40
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y:y+h,x:x+w]=(20,12,22);v[y:y+2,x:x+w]=RED;txt(v,(x+8,y+21),'PAIN',VT(32),(255,226,214),'lm');n=int(round(k*16))
    for i in range(16):c=((250,190,60) if i<6 else (250,120,50) if i<11 else (244,50,54)) if i<n else (54,38,48);v[y+10:y+31,x+66+i*10:x+73+i*10]=c
def sweat(v,p,t,n=8):
    r=np.random.default_rng(2)
    for i in range(n):x=r.uniform(-46,46);q=(t*r.uniform(.25,.5)+r.random())%1;X,Y=p(150+x,128-22*r.random()+64*q);v[Y-3:Y+3,X-1:X+2]=(206,232,246);v[Y-1:Y+1,X-1]=(255,255,255)
