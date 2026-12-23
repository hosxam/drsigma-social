import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit,functools
D_='/home/claude/px/vid/movedstart/';sys.path.insert(0,D_)
from people import Man
import people;people.LA=D_+'a/'
import folk
ld=lambda n:pickle.load(open(D_+f'a/{n}.pkl','rb'))
C,DUR=cues('movedstart',dict(fin=('and he died',0,-.10),same0=('very same',0,-.1),how=('how',0,-.05),twice=('lets run',0,-.08),first=('the first time',0,-.08),notest=('theres no',0,-.05),sixty=('at 67',0,-.05),cough=('to cough',0,-.02),find=('they find the',0,-.08),begin=('and somebody',0,-.06),press=('a stopwatch',0,-.02),die1=('he dies',0,-.10),three=('3 years',1,-.05),rew=('now rewind',0,-.04),same=('same man',0,-.10),samec=('same cancer',0,-.05),but=('but this',0,-.08),screened=('hes screened',0,-.05),fine=('he feels',0,-.08),findit=('and they find',0,-.08),start2=('start the',0,-.10),die2=('he dies',1,-.10),ten=('10 years',0,-.05),mir=('it looks',0,-.08),go=('but go',0,-.08),hasnt=('it hasnt',0,-.05),only=('only the',0,-.08),didnt=('he didnt',0,.12),got=('he got',0,-.08),gap=('that gap',0,-.05),lead=('lead time',0,-.05),so=('so when',0,-.08),ask=('ask them',0,-.08),fewer=('did fewer',0,-.05),comp=('compare those',0,-.08),werent=('with those',0,-.05),passes=('some screening',0,-.06),dont=('some doesnt',0,-.05),sw=('a stopwatch',1,-.06),lived=('how long',0,-.05),onlyw=('only when',0,-.06),pressed=('pressed it',0,.0)),tail=1.0)
P1=hx('06102e 10306e 2468ba 58a6e8 b0dafa ffffff');P2=hx('3a0c04 8a2e04 de660e ffa53e ffd998 ffffff');GP=hx('3a2006 7a4a0c b87a18 e8b030 ffdc6a fff6c4')
B1,B2,GO=(70,150,232),(246,134,28),(255,206,84);DK=(12,20,30)
BB=np.tile(B8+.5,(80,80))
def dim(v,k):return (v*k).astype(np.uint8)
def lcl(im,x0,y0,x1,y1):return max(0,int(y0)),max(0,min(im.shape[0],int(y1))),max(0,int(x0)),max(0,min(im.shape[1],int(x1)))
def rect(im,x0,y0,x1,y1,c):a,b,d,e=lcl(im,x0,y0,x1,y1);im[a:b,d:e]=c
def vw(im,cx,cy,z):
    hh,ww=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,ww-w/2);cy=cl(cy,h/2,hh-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
# ------------------------------------------------ sprites
G=ld('grip');CTS=ld('ct');LU=ld('lungs');BU=[]
for d in ld('bust'):
    pickle.dump(d,open(D_+'a/_b.pkl','wb'));BU.append(Man('_b'))
MEN={k:ld(k) for k in('walk1','walk2','stand1','stand2','sit1','sit2','cough')}
@functools.lru_cache(4000)
def spr(k,i,sc,gr=0,al=1.):
    """scaled sprite, cropped, feet at the bottom; returns im, mask, anchor x"""
    d=MEN[k][i];ys,xs=np.nonzero(d['m']);y1=ys.max()+1;a=d['im'][:y1].astype(np.float32);m=d['m'][:y1].astype(np.float32);h,w=m.shape;W2,H2=int(w*sc),int(h*sc)
    if sc<.75:
        am=cv2.resize(m,(W2,H2),interpolation=cv2.INTER_AREA);aa=cv2.resize(a*m[...,None],(W2,H2),interpolation=cv2.INTER_AREA)/np.maximum(am,.01)[...,None];mm=am>.5
        if sc<.4:aa=np.clip((aa-128)*1.12+134,0,255)
        aa=(np.round(aa/14)*14).clip(0,255).astype(np.uint8);o=cv2.dilate(mm.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0;aa[o&~mm]=(16,10,16);mm=o
    else:mm=cv2.resize(m,(W2,H2),interpolation=0)>0;aa=cv2.resize(a.astype(np.uint8),(W2,H2),interpolation=0)
    if gr:aa=grey(aa,gr/10);aa=dim(aa,1-.035*gr)
    return aa,mm,W2//2
def man(im,k,i,x,y,sc,gr=0,al=1.,tint=None,flip=False,sh=True):
    a,m,ax=spr(k,i,round(sc,3),gr);h,w=m.shape;x0,y0=int(round(x))-ax,int(round(y))-h
    if flip:a=a[:,::-1];m=m[:,::-1]
    if sh:
        rx,ry=int(62*sc*2),int(13*sc*2);yy,xx=np.mgrid[-ry:ry+1,-rx:rx+1];e=(xx/rx)**2+(yy/max(1,ry))**2;p0,p1,q0,q1=lcl(im,x-rx,y-ry-2,x+rx+1,y+ry-1)
        if p1>p0 and q1>q0:s=slice(p0-int(y-ry-2),p0-int(y-ry-2)+p1-p0),slice(q0-int(x-rx),q0-int(x-rx)+q1-q0);k_=(e[s]<1-.6*BB[p0:p1,q0:q1]*(al if al<1 else 1));r=im[p0:p1,q0:q1];k_=k_[:r.shape[0],:r.shape[1]];r[k_]=(r[k_]*(.5 if al>=1 else .8)).astype(np.uint8)
    a0,a1,b0,b1=lcl(im,x0,y0,x0+w,y0+h)
    if a1<=a0 or b1<=b0:return
    mm=m[a0-y0:a1-y0,b0-x0:b1-x0];aa=a[a0-y0:a1-y0,b0-x0:b1-x0]
    if al<1:mm=mm&(BB[a0:a1,b0:b1]<al)
    if tint is not None:aa=np.clip(aa*(1-tint[1])+np.array(tint[0])*tint[1],0,255).astype(np.uint8)
    im[a0:a1,b0:b1][mm]=aa[mm]
# ------------------------------------------------ the place: a running track at first light
def tile(h,w,s,seed):r=np.random.default_rng(seed).standard_normal((h,w));g=gaussian_filter(r,s,mode='wrap');return g/g.std()
HZ=250;FY=432                          # horizon, the runner's feet
SKY=ramp(np.clip(np.linspace(.02,.98,HZ+10)[:,None]+.05*tile(HZ+10,W,(3,26),2)*np.linspace(.3,1,HZ+10)[:,None],0,.99),hx('16325e 22507e 3a7494 6a9aa0 a8b89e e6c892 fbc27c ffd89a ffecc4'),.9)
_y,_x=np.mgrid[0:HZ+10,0:W];SUN=np.hypot(_x-226,_y-204);SKY[SUN<30]=ramp(np.clip(.75+(30-SUN)/60,0,.99),hx('ffb45a ffcf78 ffe69c fff6cc fffdf0'),.9)[SUN<30];k=(SUN<60)&(BB[:HZ+10,:W]<(60-SUN)/44);SKY[k]=np.clip(SKY[k].astype(int)+34,0,255)
def far():
    w=600;a=np.zeros((120,w,3),np.uint8);m=np.zeros((120,w),bool);r=np.random.default_rng(8);x=0
    while x<w:
        bw=int(r.integers(14,34));bh=int(r.integers(18,66));col=np.array([(92,120,142),(112,132,146),(78,106,134)][r.integers(3)]);y=120-bh;a[y:,x:x+bw]=col;m[y:,x:x+bw]=True;a[y:,x:x+3]=(236,196,140);a[y:y+2,x:x+bw]=(150,160,160)
        for yy in range(y+5,118,6):a[yy:yy+2,x+5:x+bw-3:5]=(204,190,150) if r.random()<.5 else (64,88,116)
        if r.random()<.3:a[y-12:y,x+bw//2:x+bw//2+2]=col;m[y-12:y,x+bw//2:x+bw//2+2]=True
        x+=bw+int(r.integers(0,18))
    return a,m
FAR=far()
def palms():
    w=900;h=190;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);r=np.random.default_rng(5)
    for x in(60,176,420,520,770):
        t=int(r.integers(18,52));lean=r.integers(-10,11);P=bez([(x,h),(x+lean*.2,h*.6),(x+lean,t)],26);Mx=np.zeros((h,w),np.uint8)
        for i,(p,q) in enumerate(zip(P,P[1:])):cv2.line(a,tuple(map(int,p)),tuple(map(int,q)),(18,14,16),9);cv2.line(Mx,tuple(map(int,p)),tuple(map(int,q)),1,9);cv2.line(a,tuple(map(int,p)),tuple(map(int,q)),(122,84,56) if i%2 else (88,58,44),6);cv2.line(a,(int(p[0])+1,int(p[1])),(int(q[0])+1,int(q[1])),(196,140,86),2)
        cx,cy=P[-1]
        for j,an in enumerate(np.linspace(-.35,np.pi+.35,11)):
            L_=r.uniform(40,54);e=(cx+L_*math.cos(an),cy-L_*.55*math.sin(an)+16);mid=(cx+L_*.55*math.cos(an),cy-L_*.72*math.sin(an)-6);F=bez([(cx,cy),mid,e],16);c=[(26,84,62),(40,112,74),(72,146,84),(130,178,92)][j%4]
            for i,(p,q) in enumerate(zip(F,F[1:])):
                ln=11*math.sin(math.pi*(i+2)/19);
                for s in(-1,1):
                    z=(int(p[0]+s*ln*.35),int(p[1]+ln));cv2.line(a,tuple(map(int,p)),z,(12,34,34),3);cv2.line(Mx,tuple(map(int,p)),z,1,3)
            for i,(p,q) in enumerate(zip(F,F[1:])):
                ln=11*math.sin(math.pi*(i+2)/19)
                for s in(-1,1):cv2.line(a,tuple(map(int,p)),(int(p[0]+s*ln*.35),int(p[1]+ln)),c,1)
                cv2.line(a,tuple(map(int,p)),tuple(map(int,q)),(168,196,110),1)
        m|=Mx>0
    return a,m
PAL=palms()
GRS=ramp(np.clip(.46+.13*tile(64,1024,(.7,1.6),3)+.10*tile(64,1024,(5,30),4),0,.99),hx('0e2c24 184632 246440 38824a 5a9e54 8aba66'),.9)
TRK=ramp(np.clip(.50+.10*tile(280,1024,.8,5)+.07*tile(280,1024,(9,40),6),0,.99),hx('3a1014 5e1a1a 862a20 aa3e28 c45432 da7044 ec9060'),.95)
LN=[(302,3),(338,3),(384,4),(462,6)]
def dep(y):return .42+.58*(y-HZ)/(FY-HZ)          # size of things on the ground row y (1 at the runner)
YR=np.arange(296,H);DEP=dep(YR)[:,None]
YPX=132                                            # pixels in one year at the runner
def place(age):
    im=np.zeros((H,W,3),np.uint8);im[:HZ+10]=SKY;cx=age*YPX
    for (a,m),par,yb in((FAR,.06,HZ+2),(PAL,.22,HZ+16)):
        h,w=m.shape;ix=(np.arange(W)+int(cx*par))%w;r=im[yb-h:yb];mm=m[:,ix];r[mm]=a[:,ix][mm]
    ix=(np.arange(W)+int(cx*.42))%1024;im[HZ+8:296]=GRS[:296-HZ-8,ix]
    # white rail
    for y,c in((HZ+4,(236,232,220)),(HZ+16,(196,196,196))):im[y:y+3]=c;im[y+3]=(40,52,56)
    q=(np.arange(W)+int(cx*.45))%46;k=q<3;im[HZ+4:HZ+34,k]=(226,224,214);im[HZ+4:HZ+34,q==3]=(40,52,56)
    ix=((np.arange(W)-150)[None]/DEP+cx).astype(int)%1024;im[296:]=TRK[(YR-296)[:,None],ix]
    im[296:300]=(236,230,216);im[300]=(60,20,20)
    for y,w in LN[1:]:im[y:y+w]=(238,226,210);im[y+w:y+w+1]=(80,26,24);k=BB[y:y+w,:W]<.12;im[y:y+w][k]=(214,170,150)
    return im
def wx(a,age,y):return 150+(a-age)*YPX*dep(y)
def board(im,x,y,s,col=(24,34,60),big=1.,bg=(244,240,226)):
    """a distance board on two posts, foot at y"""
    f=VT(48);w,h=54,44;x=int(x)
    if x<-60 or x>W+60:return
    for q in(-22,20):rect(im,x+q-1,y-88,x+q+4,y+1,(20,24,34));rect(im,x+q,y-88,x+q+3,y,(150,162,176))
    rect(im,x-w//2-2,y-112,x+w//2+2,y-112+h+4,(14,18,28));rect(im,x-w//2,y-110,x+w//2,y-110+h,bg);rect(im,x-w//2,y-110,x+w//2,y-106,col);txt(im,(x+1,y-86),s,f,(24,28,44),'mm')
def startline(im,x,q,col,ag):
    """start line slams onto the track. x of the line at the runner's feet, q seconds since the hit (<0 falling)"""
    k=cl(1+q/.22) if q<0 else 1.
    if k<=0:return
    dy=int((1-k**2)*-330);r=np.zeros((H,W),bool);y=np.arange(300,H);x0=150+(x-150)*dep(y)
    if q>=0:
        for i,yy in enumerate(y):
            w=13*dep(yy);a,b=int(x0[i]-w),int(x0[i]+w)
            if b>0 and a<W:im[yy,max(0,a):max(0,b)]=(250,248,240);im[yy,max(0,a-2):max(0,a)]=(30,14,20);im[yy,max(0,b):max(0,b+2)]=(30,14,20)
    # banner over the lane, posts behind him
    X=int(150+(x-150)*dep(330));t=334+dy
    for px in(X-48,X+46):rect(im,px-2,t-208,px+6,t,(20,24,34));rect(im,px,t-208,px+4,t,(196,204,214));rect(im,px,t-208,px+1,t,(250,250,250))
    rect(im,X-60,t-216,X+62,t-178,(14,16,24));rect(im,X-58,t-214,X+60,t-180,col);rect(im,X-58,t-214,X+60,t-211,tuple(min(255,c+70) for c in col));rect(im,X-58,t-184,X+60,t-180,tuple(int(c*.6) for c in col));txt(im,(X+1,t-196),'START '+str(ag),VT(32),(255,255,255),'mm',DK)
    if 0<=q<.35:
        rr=np.random.default_rng(3)
        for i in range(26):
            v=rr.uniform(-150,150);u=rr.uniform(40,170);px=int(x+v*q*1.6);py=int(FY+10-u*q*2+520*q*q);rect(im,px,py,px+3,py+3,[(255,250,236),(236,150,104)][i%2])
# ------------------------------------------------ stopwatches
def digits(im,x,y,s,f,c,ol=None):txt(im,(x,y),s,f,c,'mm',ol)
_yy,_xx=np.mgrid[0:H,0:W]
def watch(im,press,yrs,col,t,num=None,unit='YEARS'):
    """hand round the stopwatch; ring fills 0..10 years"""
    g=G[int(round(cl(press)*5))];im[g['m'][:H,:W]]=g['im'][g['m']];cx,cy=g['c'];cx-=.5;cy-=.5;R=g['r'];dx,dy=_xx-cx,_yy-cy;r=np.hypot(dx,dy);an=(np.arctan2(dx,-dy)/(2*np.pi))%1;k=g['dial']&(r<R)
    v=.80-.10*(r/R)+.06*(-dx-dy)/R;im[k]=ramp(np.clip(v,0,.99),hx('8a8878 b0ac98 d2cdb6 ebe5cf f8f3e2 fffdf4'),.8)[k]
    ring=k&(r>R*.74)&(r<R*.95);im[ring]=(38,46,62);im[k&(r>R*.95)]=(24,28,40)
    f=ring&(an<yrs/10.+1e-4);sh=np.clip(.55-.35*(dx+dy)/R*.6,0,.99);im[f]=ramp(sh,col,.9)[f]
    for i in range(10):
        a=2*np.pi*i/10;p=[(int(cx+R*q*math.sin(a)),int(cy-R*q*math.cos(a))) for q in(.70,.95)];cv2.line(im,p[0],p[1],(250,246,232),2)
    for i in range(50):
        a=2*np.pi*i/50;p=(int(cx+R*.70*math.sin(a)),int(cy-R*.70*math.cos(a)));rect(im,p[0],p[1],p[0]+1,p[1]+1,(80,76,72))
    a=2*np.pi*yrs/10;e=(int(cx+R*.92*math.sin(a)),int(cy-R*.92*math.cos(a)));b=(int(cx+R*.60*math.sin(a)),int(cy-R*.60*math.cos(a)));cv2.line(im,b,e,(24,8,12),6);cv2.line(im,b,e,(232,40,56),3)
    s=str(int(yrs+1e-3)) if num is None else num;digits(im,int(cx)+1,int(cy)-12,s,VT(96),(22,26,42));digits(im,int(cx)+1,int(cy)+31,unit,VT(32),(96,64,60))
    # glint sweeping over the glass
    q=(t*.45)%1.6;gl=k&(np.abs(dx+dy*.6-lp(-130,130,q))<9)&(BB[:H,:W]<.34);im[gl]=np.clim(im[gl]+40,0,255) if False else np.clip(im[gl].astype(int)+38,0,255).astype(np.uint8);return int(cx),int(cy)
def panel(v,x,y,n,yrs,col,on=True,glow=0):
    """score: one stopwatch for each run"""
    w,h=120,46;c=col if on else tuple(int(q*.4) for q in col);rect(v,x+3,y+3,x+w+3,y+h+3,(6,6,10));rect(v,x-1,y-1,x+w+1,y+h+1,GO if glow else (22,34,44));rect(v,x,y,x+w,y+h,(12,24,34));rect(v,x,y,x+w,y+3,c)
    cx,cy=x+25,y+25;yy,xx=np.mgrid[-19:20,-19:20];r=np.hypot(xx,yy);an=(np.arctan2(xx,-yy)/(2*np.pi))%1;b=v[cy-19:cy+20,cx-19:cx+20];b[r<19]=(176,190,204);b[(r<19)&(xx+yy>8)]=(112,126,146);b[r<16.5]=(28,38,52);k=(r<16)&(an<yrs/10+1e-4)&(yrs>0);b[k]=c;b[k&(xx+yy<-6)]=tuple(min(255,int(q*1.2+20)) for q in c);b[r<7]=(12,24,34)
    for i in range(10):a=2*np.pi*i/10;v[int(cy-15*math.cos(a)+.5),int(cx+15*math.sin(a)+.5)]=(240,240,230)
    rect(v,cx-2,cy-23,cx+3,cy-19,(224,52,64) if on else (110,40,50));a=2*np.pi*yrs/10;cv2.line(v,(cx,cy),(int(cx+15*math.sin(a)),int(cy-15*math.cos(a))),(255,255,250) if on else (120,124,130),1)
    txt(v,(x+50,y+13),f'RUN {n}',SK,(170,196,206) if on else (84,100,110),'lm');tc=(255,250,236) if on else (110,122,130);txt(v,(x+50,y+30),str(int(yrs+1e-3)),VT(32),tc,'lm');txt(v,(x+(76 if yrs>=10 else 66),y+32),'YEARS' if int(yrs+1e-3)!=1 else 'YEAR',SK,c,'lm')
def hud(v,y1,y2,on1=True,on2=True,g1=0,g2=0):
    if y1 is not None:panel(v,12,28,1,y1,B1,on1,g1)
    if y2 is not None:panel(v,138,28,2,y2,B2,on2,g2)
def agechip(v,a,col,x=199,y=28):
    rect(v,x+3,y+3,x+62,y+49,(6,6,10));rect(v,x-1,y-1,x+60,y+47,(22,34,44));rect(v,x,y,x+59,y+46,(12,24,34));rect(v,x,y,x+59,y+3,col);txt(v,(x+30,y+11),'AGE',SK,(170,196,206),'mm');txt(v,(x+31,y+30),str(int(a+1e-3)),VT(48),(255,250,236),'mm')
# ------------------------------------------------ map: two lanes, one time line. 20 px = 1 year in both lanes
MWD=470;MX=lambda a:int(round(50+(a-60)*20));assert MX(70)-MX(67)==60 and MX(70)-MX(60)==200 and MX(67)-MX(60)==140
LA_,LB_=214,322;MSC=.235
def mapbase():
    im=np.zeros((H,MWD,3),np.uint8);s=np.concatenate([SKY,SKY[:,::-1]],1)[:,:MWD];im[:150]=s[HZ+10-150:HZ+10]
    a,m=FAR;r=im[30:150];mm=m[:,60:60+MWD];r[mm]=a[:,60:60+MWD][mm];a,m=PAL;hh=120;a=a[:hh*1];mm=m[:hh,130:130+MWD];r=im[36:36+hh];r[mm]=a[:,130:130+MWD][mm]
    im[146:H]=np.concatenate([GRS]*6,0)[:H-146,:MWD];im[146:149]=(236,232,220);im[149]=(30,44,46)
    for y in(LA_,LB_):
        t=y-46;b=y+34;im[t:b]=TRK[20:20+b-t,:MWD];
        for q in(t,b-4):im[q:q+4]=(240,230,214);im[q+4]=(70,24,24)
        for a in range(60,79):
            x=MX(a);big=a in(60,67,70);im[y+3:y+(14 if big else 8),x-1:x+1]=(250,240,226)
        for a in(60,67,70):txt(im,(MX(a)+1,y+22),str(a),VT(32),(255,250,238) if a!=70 else GO,'mm',(70,20,20))
    im[398:H]=TRK[60:60+H-398,:MWD]
    for q,w in((398,5),(446,6)):im[q:q+w]=(240,230,214);im[q+w]=(70,24,24)
    return im
MAP=mapbase()
def flag(im,x,y,col,dy=0,s=1):
    y=int(y+dy);x=int(x);rect(im,x-3,y-46,x+3,y+6,(24,14,20));rect(im,x-2,y-46,x+2,y+5,(250,248,240));rect(im,x-1,y-80,x+1,y-44,(230,232,236));c=np.array([(x+1,y-80),(x+26,y-72),(x+1,y-63)]);cv2.fillPoly(im,[c],col);cv2.polylines(im,[c],True,(24,14,20),1)
def goldline(im,t,g=0.):
    x=MX(70);k=.5+.5*math.sin(t*7) if g else .35;a=im[132:LB_+34,x-16:x+17];xx=np.abs(np.arange(-16,17))[None];m=BB[:a.shape[0],:33]<(.62*k*(1-xx/17.))*(1.3 if g else 1);a[m]=np.clip(a[m]*.45+np.array(GO)*.62,0,255).astype(np.uint8);rect(im,x-4,132,x+4,LB_+34,(60,34,8));rect(im,x-3,132,x+3,LB_+34,GO);rect(im,x-3,132,x-1,LB_+34,(255,246,196))
    for i in range(0,LB_+34-132,12):rect(im,x-3,132+i,x+3,136+i,(196,132,30))
def bench(im,x,y,s=1.):
    w=int(30*s);h=int(18*s);a=int(4*s);rect(im,x-w//2-1,y-h-1,x+w//2+1,y-h+a+1,(24,12,10));rect(im,x-w//2,y-h,x+w//2,y-h+a,(188,122,66));rect(im,x-w//2,y-h,x+w//2,y-h+max(1,a//3),(240,186,116))
    for q in(-w//2+int(3*s),w//2-int(6*s)):rect(im,x+q,y-h+a,x+q+max(2,int(3*s)),y,(40,34,44))
def bar(im,a0,a1,y,pal,t,glow=False):
    x0,x1=int(MX(a0)),int(round(MX(a1)))
    if x1<=x0:return
    h=9;r=im[y-h//2+2:y+h//2+3,x0:x1];v=np.linspace(.80,.34,r.shape[0])[:,None]*np.ones((1,x1-x0))+.18*(np.sin((np.arange(x1-x0)-t*50)*.22)>.75)[None];r[:]=ramp(np.clip(v,0,.99),pal,.7);rect(im,x0,y-h//2+1,x1,y-h//2+2,(20,10,14));rect(im,x0,y+h//2+3,x1,y+h//2+4,(20,10,14))
def runner(im,n,age,y,t,mode='walk',gr=0,al=1.,sp=1.,sh=True):
    x=MX(age)
    if mode=='walk':man(im,f'walk{n}',int(t*16*sp)%12,x,y,MSC,gr,al,sh=sh)
    elif mode=='stand':man(im,f'stand{n}',int(t*6)%8,x,y,MSC,gr,al)
    else:
        k=mode;
        if k>.3:bench(im,x-6,y+1,MSC*4.6*.92)
        man(im,f'sit{n}',int(round(8*min(1,k))),x,y,MSC*.98,gr,al)
def mapv(t,a1=None,a2=None,s1=None,s2=None,cam=(150,262,1.1),g=0.,sit1=None,sit2=None,gr1=0,gr2=0,extra=None,k1=None,k2=None,mv1=True,mv2=True,sp=1.):
    """a1,a2 ages of the two runs now; s1,s2 where each start line stands; k1,k2 end of the coloured bar"""
    im=MAP.copy();goldline(im,t,g)
    for n,a,s,y,st,gr,p,k,mv in((1,a1,s1,LA_,sit1,gr1,P1,k1,mv1),(2,a2,s2,LB_,sit2,gr2,P2,k2,mv2)):
        if s is not None:
            e=k if k is not None else a
            if e is not None and e>s:bar(im,s,e,y,p,t)
            flag(im,MX(s),y,B1 if n==1 else B2)
    if extra:extra(im)
    for n,a,y,st,gr,mv in((1,a1,LA_,sit1,gr1,mv1),(2,a2,LB_,sit2,gr2,mv2)):
        if a is not None:runner(im,n,a,y,t,st if st is not None else ('walk' if mv else 'stand'),gr,sp=sp)
    return vw(im,*cam)
# ------------------------------------------------ inside the chest
NV=ramp(np.clip(.34+.12*noise(H,W,22,3)+.34*np.exp(-(((X_-150)/110)**2+((Y_-230)/170)**2)),0,.99),hx('04080f 081422 0e2236 163450 20486a 2e6084'),.9)
def tree():
    im=np.zeros((420,300,3),np.uint8);m=np.zeros((420,300),np.uint8);r=np.random.default_rng(11)
    def go(p,a,L_,w):
        if w<.8 or L_<6:return
        q=(p[0]+L_*math.cos(a),p[1]+L_*math.sin(a));i,j=tuple(map(int,p)),tuple(map(int,q))
        cv2.line(im,i,j,(24,8,16),int(w)+2);cv2.line(m,i,j,1,int(w)+2);S_.append((i,j,w))
        for s in(-1,1):go(q,a+s*r.uniform(.22,.62),L_*r.uniform(.70,.86),w*.74)
    S_=[];
    for p,A_ in(((118,182),(2.6,3.6,2.0,4.1,1.75)),((200,194),(.5,-.55,1.1,-1.0,1.45))):
        for a in A_:go(p,a,34,6.5)
    for i,j,w in S_:cv2.line(im,i,j,(196,92,92),max(1,int(w)));cv2.line(im,(i[0]-1,i[1]-1),(j[0]-1,j[1]-1),(246,166,150),max(1,int(w*.4)))
    return im,m>0
TRE=tree();_L=LU['lung'];_lx=lambda q:apix(_L,q);TP=_lx((-.062,.560,.05))
def lungv(t,sz,cam=None,scan=None):
    """lungs as glass; the same cancer in the same place, sz = its size"""
    im=NV.copy();oy=34;br=1+.012*math.sin(t*2.2)
    a,m=_L['im'],_L['m'];tr_=np.zeros((H,W,3),np.uint8);tm=np.zeros((H,W),bool);tr_[oy:oy+420]=TRE[0];tm[oy:oy+420]=TRE[1]&cv2.erode(m.astype(np.uint8),np.ones((5,5))).astype(bool)
    k=put(im,(a*np.array([.62,.60,.72])).astype(np.uint8),m,150,oy+210,br);im[tm]=(tr_[tm]*.95).astype(np.uint8);put(im,a,m,150,oy+210,br,al=.40);e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);im[e]=(255,196,186);T_=LU['tree'];put(im,T_['im'],T_['m'],150,oy+210)
    x,y=TP[0],TP[1]+oy;R=sz*62;g=np.hypot(X_-x,Y_-y);q=(BB[:H,:W]<.62*np.exp(-(g/(R*1.7+7))**2)*(.8+.2*math.sin(t*6)));im[q]=np.clip(im[q]*.4+np.array([255,150,60])*.62,0,255).astype(np.uint8)
    d=LU['tum'][int(t*5)%8];put(im,d['im'],d['m'],x,y,sz)
    if scan is not None:
        yy=int(lp(70,440,scan));rect(im,0,yy-1,W,yy+2,(140,255,236));k=(np.abs(Y_-yy)<22)&(BB[:H,:W]<.5-np.abs(Y_-yy)/44);im[k]=np.clip(im[k]*.6+np.array([60,220,200])*.45,0,255).astype(np.uint8)
    q=(t*.9)%1;cv2.circle(im,(int(x),int(y)),int(R+8+16*q),(255,226,150),1)
    v,p=vw(im,*(cam or (150,250,1.1)));return v,p,(x,y)
# ------------------------------------------------ finish line, close
def finish(t,k1,k2,x1,x2,g=0.,cam=(150,262,1.1),gr=0,sit=False,pulse=False):
    im=place(70.05).copy();y1,y2=316,430;s1,s2=.42,.56
    lx=lambda y:150+(170-150)*dep(y)
    for y in range(298,H):
        w=8*dep(y);x=lx(y);im[y,int(x-w-1):int(x+w+1)]=(60,34,8);im[y,int(x-w):int(x+w)]=GO if (y//9)%2 else (255,240,176)
    X=int(lx(310));rect(im,X-5,132,X+6,310,(40,24,8));rect(im,X-4,132,X+5,310,GO);rect(im,X-4,132,X-1,310,(255,246,200))
    for i in range(0,176,16):rect(im,X-4,134+i,X+5,140+i,(196,132,30))
    if g:
        q=np.abs(X_-X);k=(BB[:H,:W]<(.55+.25*math.sin(t*8))*g*(1-q/30.))&(Y_<320)&(q<30)&(Y_>110);im[k]=np.clip(im[k]*.5+np.array(GO)*.6,0,255).astype(np.uint8)
    rect(im,X-40,116,X+42,162,(40,24,8));rect(im,X-38,118,X+40,160,GO);rect(im,X-38,118,X+40,122,(255,246,200));rect(im,X-38,155,X+40,160,(196,132,30));txt(im,(X+1,140),'70',VT(48),(60,30,6),'mm')
    for n,y,s,k,x in((1,y1,s1,k1,x1),(2,y2,s2,k2,x2)):
        xx=lx(y)+x
        if k>0:bench(im,int(xx-10*s/.6),y+1,s*4.4) if k>.25 else None;man(im,f'sit{n}',int(round(8*min(1,k))),xx,y,s,gr)
        else:man(im,f'walk{n}',int(t*17+n*5)%12,xx,y,s)
    return vw(im,*cam)
# ------------------------------------------------ two equal crowds
NCR=20;_r=np.random.default_rng(21);LK=[(1,0,0,0,1.),(2,1,3,0,.94),(1,0,6,1,1.),(2,2,6,1,.94),(1,6,0,0,.98),(2,3,1,0,.95),(1,0,0,2,1.),(2,4,2,2,.94),(1,0,7,0,.98),(2,2,4,0,.95)];MIX=[LK[i%10] for i in _r.permutation(NCR)]
_od=list(_r.permutation(NCR));_od2=list(_r.permutation(NCR))
def crowd(im,y0,t,col,lost,off=0,al=1.):
    rect(im,24,y0,276,y0+112,(10,18,28));im[y0+2:y0+110,26:274]=TRK[30:138,off:off+248];rect(im,24,y0,276,y0+3,col);rect(im,24,y0+109,276,y0+112,tuple(int(c*.6) for c in col))
    od=_od if off==0 else _od2
    for i in range(NCR):
        r_,c_=divmod(i,10);x=42+c_*23+(8 if r_ else 0);y=y0+54+r_*48;u=lost>od.index(i);a=folk.person(MIX[i],38,int(t*3+i*1.7)%2,'',0);h,w=a.shape[:2];k=a[...,3]>0;p=a[...,:3]
        if u:p=np.clip(grey(p,1.)*.45+46,0,255).astype(np.uint8)
        s=im[y-h:y,x-w//2:x-w//2+w];s[k]=p[k]
        if u:rect(im,x-6,y+2,x+7,y+5,(224,60,70))
def tag(v,x,y,s,col):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;rect(v,x-1,y-1,x+w+1,y+31,(10,14,22));rect(v,x,y,x+w,y+30,(16,30,42));rect(v,x,y,x+4,y+30,col);txt(v,(x+10,y+15),s,VT(32),(255,250,236),'lm')
def tick(v,x,y,ok,q):
    if q<=0:return
    k=ss(q,0,.16);P=[(x-12,y),(x-3,y+10),(x+14,y-13)] if ok else None
    for th,c in((9,(10,14,22)),(5,(70,226,150) if ok else (232,50,64))):
        if ok:cv2.polylines(v,[np.array(P[:3] if k>.6 else P[:2],np.int32)],False,c,th)
        else:cv2.line(v,(x-11,y-11),(int(x-11+22*k),int(y-11+22*k)),c,th);cv2.line(v,(x+11,y-11),(int(x+11-22*k),int(y-11+22*k)),c,th)
GBG=[None]
def gripbg(t,k=.42):
    if GBG[0] is None:
        a=place(65.3);a=cv2.resize(cv2.resize(a,(W//6,H//6),interpolation=cv2.INTER_AREA),(W,H),interpolation=0);GBG[0]=a
    return dim(GBG[0],k)
def rays(im,t,a):
    an=np.arctan2(Y_-281,X_-123);r=np.hypot(X_-123,Y_-281);k=(np.sin(an*12+t*1.4)>.15)&(BB[:H,:W]<a*(.75-r/620));im[k]=np.clip(im[k]*.45+np.array([255,206,96])*.62,0,255).astype(np.uint8)
# ================================================= the film
def grip(t,q,y0,y1,press_t,col0,col1,bgk=.42,cam=(136,270,1.12),ray=0,flick=.36,num=None):
    """press at press_t; the reading flips y0 -> y1 right after"""
    d=t-press_t;pr=cl(1+d/.20)**1.6 if d<0 else 1. if d<.18 else 1-.75*ss(d,.18,.5);k=cl(d/flick) if d>0 else 0;y=lp(y0,y1,k);im=gripbg(t,bgk)
    if ray:rays(im,t,ray)
    watch(im,pr,y,col1 if d>0 else col0,t,num);dx,dy=shake(d,8);return vw(im,cam[0]+dx+1.2*math.sin(t*1.7),cam[1]+dy+1.5*math.sin(t*2.3),cam[2]),y
def frame(t):
    c=C;HK=.34
    if t<c['fin']:                       # thumb slams, 3 becomes 10
        q=t-HK;(v,p),y=grip(t,0,3,10,HK,P1,P2,.44,(136,270,1.12+.07*ss(t,0,2.8)),ray=.5*ss(t,.45,.9));v=flash(v,q)
        LB(v,t,.62,c['fin']-.05,'HIS SURVIVAL','3 TO 10 YEARS',None,GOLD)
    elif t<c['twice']:                   # both runs end on the same line
        a=c['fin'];u=cl((t-a)/.62);k=ss(t,a+.62,a+1.25);g=int(4*ss(t,a+1.15,a+1.9));x=lp(-92,0,u);v,p=finish(t,k if u>=1 else 0,k if u>=1 else 0,x,x,1. if u>=1 else .3,keys(t,[(a,(150,262,1.12)),(c['how']-.2,(158,262,1.16)),(c['how']+.25,(166,250,1.22))]),g);hud(v,3,10);LB(v,t,a+.12,c['how']-.05,'BOTH TIMES HE DIED','THE SAME DAY'[:12],None,GOLD);LB(v,t,c['how'],c['twice']-.04,'HOW?','',None,RED)
    elif t<c['first']:                   # one man, two runs
        a=c['twice'];q=ss(t,a+.18,a+.62);im=place(60.);d=lp(0,64,q);i=int(t*6)%8
        if q<=.02:man(im,'stand1',i,150,440,.80)
        else:man(im,'stand1',i,150-d,440,lp(.80,.66,q));man(im,'stand2',i,150+d,440,lp(.80,.66,q),al=min(1,.3+q))
        v,p=vw(im,150,270,1.1);LB(v,t,a+.05,c['first']-.05,'ONE MAN','TWO RUNS',None,GOLD)
        if q>.1:hud(v,0,0)
    elif t<c['find']:                    # run 1: nothing is looked for, at 67 he coughs
        a=c['first'];b=c['sixty']+.42;age=lp(64.2,67,cl((t-a)/(b-a)));im=place(age)
        for n in range(60,71):board(im,wx(n,age,322),322,str(n),B1,bg=(255,226,150) if n==67 and t>b else (244,240,226))
        cg=t>=b
        if cg:
            q=t-b;i=int(cl(q/.35)*4) if q<.35 else 4+int(round((.5-.5*math.cos((q-.35)*2*np.pi/.46))*4));man(im,'cough',i,150,FY,.80)
            for j in range(3):
                e=((q-.45)/.46-j*.12)%1
                if q>.5:r=8+26*e;cv2.ellipse(im,(196,182),(int(r*.8),int(r)),0,-50,50,(255,250,236) if e<.7 else (226,206,180),2)
        else:man(im,'walk1',int(t*15)%12,150,FY,.80)
        v,p=vw(im,*keys(t,[(a,(150,268,1.10)),(b,(150,268,1.10)),(b+.5,(160,236,1.34)),(c['find'],(160,232,1.40))]));hud(v,0,None);agechip(v,age,B1);LB(v,t,a+.05,c['sixty']-.05,'RUN 1','NO TEST',None,B1);LB(v,t,c['sixty'],c['find']-.05,'AGE 67','HE COUGHS',None,B1)
    elif t<c['begin']:                   # found late: a big one
        a=c['find'];v,p,T_=lungv(t,lp(.52,.62,ss(t,a,c['begin'])),keys(t,[(a,(150,250,1.10)),(c['begin'],(126,214,1.42))]));hud(v,0,None);agechip(v,67,B1);LB(v,t,a+.02,c['begin']-.04,'THEY FIND','THE CANCER',p(*T_),RED)
    elif t<c['press']-.42:               # start line drops at 67
        a=c['begin'];im=place(67.);[board(im,wx(n,67.,322)+16*(n-67),322,str(n),B1) for n in(66,68)];h=a+.26;startline(im,150,t-h,(44,112,200),67);man(im,'stand1',int(t*6)%8,150,FY,.70);dx,dy=shake(t-h,7);v,p=vw(im,150+dx,262+dy,1.12);hud(v,0,None);agechip(v,67,B1);LB(v,t,a+.05,c['press']-.46,'START LINE','AT 67',None,B1)
    elif t<c['die1']:                    # press
        a=c['press']-.42;(v,p),y=grip(t,0,0,0,c['press']+.10,P1,P1,.40,(134,272,1.14),num='0');q=t-c['press']-.10;LB(v,t,a+.02,c['die1']-.05,'STOPWATCH','STARTS',None,B1)
    elif t<c['rew']:                     # 67 to 70: three years
        a=c['die1'];b=a+.95;age=lp(67,70,cl((t-a-.08)/(b-a-.08)));k=ss(t,b,b+.5) if t>=b else None;v,p=mapv(t,age,None,67,None,keys(t,[(a,(172,240,1.32)),(c['rew'],(166,248,1.24))]),g=1. if t>=b else 0,sit1=k,gr1=int(4*ss(t,b+.4,b+1.)),k1=age,sp=1.5);hud(v,age-67,None,g1=t>=b);agechip(v,age,B1);LB(v,t,a+.06,c['three']-.06,'HE DIES','AT 70',None,B1);LB(v,t,c['three'],c['rew']-.05,'67 TO 70','3 YEARS',None,B1)
    elif t<c['same']:                    # rewind the film
        a=c['rew'];k=ss(t,a+.18,c['same']-.12);age=lp(70,60,k);v,p=mapv(DUR-t,age,None,67 if age>67 else None,None,(152,256,1.12),k1=age,sp=2.);hud(v,max(0,age-67),None);agechip(v,age,B1)
        r=np.random.default_rng(int(t*30))
        for i in range(4):
            y=int((t*420+i*131)%VH);h=int(r.integers(6,20));v[y:y+h]=np.roll(v[y:y+h],int(r.integers(-26,26)),1);v[y:y+2]=np.clip(v[y:y+2].astype(int)+70,0,255)
        v[::3]=dim(v[::3],.72)
        for i in range(3):
            x=int(166-i*34-6*math.sin(t*18));P=np.array([(x,190),(x-28,212),(x,234)]);cv2.fillPoly(v,[P+3],(10,10,18));cv2.fillPoly(v,[P],(255,250,236))
        LB(v,t,a+.04,c['same']-.05,'REWIND','70 TO 60',None,GOLD)
    elif t<c['but']:                     # same man, same cancer: only the shirt changes
        a=c['same'];im=place(60.);i=int(t*6)%8;man(im,'stand1',i,150,446,.95);w=ss(t,a+.18,a+.62);K_=place(60.);man(K_,'stand2',i,150,446,.95);x=int(lp(40,262,w));im[:,:x]=K_[:,:x]
        if 0<w<1:rect(im,x-1,60,x+2,H,(255,244,200))
        cy=446-int(.915*215*.95)-int(.47*215*.95);q=ss(t,c['samec']-.1,c['samec']+.25);d=MEN['stand2'][i];ct=apix(d,(0,.47,.0));
        if q>0:
            X0,Y0=150,205;cyy=int(446-(np.nonzero(d['m'])[0].max()+1-ct[1])*.95);s=.215;a_,m_=_L['im'],_L['m'];rr=np.hypot((X_-X0)/58,(Y_-cyy)/62);k=rr<q;im[k]=(NV[k]*.9).astype(np.uint8);b_=np.zeros_like(im);mk=put(b_,a_,m_,X0,cyy,s*1.32);mk&=k;im[mk]=(b_[mk]*np.array([.7,.66,.8])).astype(np.uint8);e=(rr<q)&(rr>q-.045);im[e]=(140,240,232);tx=X0+(TP[0]-150)*s*1.32;ty=cyy+(TP[1]-210)*s*1.32
            if q>.8:z=3+1.2*math.sin(t*8);g=np.hypot(X_-tx,Y_-ty);im[g<z+3]=(120,30,20);im[g<z+1.5]=(255,150,60);im[g<z-1]=(255,240,190)
        v,p=vw(im,*keys(t,[(a,(150,236,1.12)),(c['samec']-.1,(150,232,1.14)),(c['samec']+.35,(150,200,1.75)),(c['but'],(150,200,1.80))]));LB(v,t,a+.04,c['samec']-.05,'SAME MAN','',None,B2);LB(v,t,c['samec'],c['but']-.05,'SAME CANCER','',p(tx,ty) if q>.8 else None,RED)
    elif t<c['fine']:                    # scanner on the track at 60
        a=c['but'];im=place(60.);board(im,76,322,'60',B2,bg=(255,226,150));k=ss(t,a+.15,c['screened']+.55);d=CTS[int(round(9*k))];x,y=138,300;yy,xx=np.mgrid[0:H,0:W];sh_=(((xx-150)/140)**2+((yy-428)/22)**2<1)&(BB[:H,:W]<.7);im[sh_]=dim(im,.5)[sh_];put(im,d['im'],d['m'],x,y,.86)
        q=t-c['screened']-.35
        if q>0:                           # the beam plane, only on him inside the ring
            A=cv2.getRotationMatrix2D((180,165),0,.86);A[0,2]+=x-180;A[1,2]+=y-165;z=cv2.warpAffine(d['z'],A,(W,H),flags=0,borderValue=9);u=lp(.30,.62,(q*1.3)%1);m=cv2.warpAffine((d['man']).astype(np.uint8),A,(W,H),flags=0)>0;b=m&(np.abs(z-u)<.018);im[b]=(255,70,70);b=m&(np.abs(z-u)<.05)&(BB[:H,:W]<.4);im[b]=(255,150,130)
        v,p=vw(im,*keys(t,[(a,(146,270,1.10)),(c['fine'],(156,280,1.24))]));hud(v,3,0,False,True);LB(v,t,a+.06,c['fine']-.05,'RUN 2','SCREENED AT 60',None,B2)
    elif t<c['findit']:                  # he feels fine
        a=c['fine'];im=place(60.4);im=cv2.resize(cv2.resize(im,(75,130),interpolation=cv2.INTER_AREA),(W,H),interpolation=0);M_=BU[1];bl=0. if .42<t-a<.52 else 1.;f=M_.face(open=(bl,bl),smile=.75*ss(t,a+.05,a+.4),brow=.35,pup=(1.9,1.9));o=int(round(2*math.sin(t*2.4)));put(im,f,M_.m,150,285+o);v,p=vw(im,150,250,1.12+.05*ss(t,a,c['findit']));LB(v,t,a+.02,c['findit']-.04,'HE FEELS','FINE',None,B2)
    elif t<c['start2']:                  # small, silent, already there
        a=c['findit'];v,p,T_=lungv(t,.17,keys(t,[(a,(150,250,1.10)),(a+.25,(150,250,1.10)),(c['start2'],(112,210,1.85))]),scan=cl((t-a)/.5) if t<a+.5 else None);hud(v,3,0,False,True);LB(v,t,a+.02,c['start2']-.04,'THEY FIND IT','ANYWAY',p(*T_),B2)
    elif t<c['die2']:                    # start line drops at 60
        a=c['start2'];im=place(60.);[board(im,wx(n,60.,322)+16*(n-60),322,str(n),B2) for n in(59,61)];h=a+.24;startline(im,150,t-h,(222,104,20),60);man(im,'stand2',int(t*6)%8,150,FY,.70);dx,dy=shake(t-h,7);v,p=vw(im,150+dx,262+dy,1.12);hud(v,3,0,False,True,g2=t>h and int(t*8)%2);LB(v,t,a+.05,c['die2']-.05,'START LINE','NOW AT 60',None,B2)
    elif t<c['mir']:                     # 60 to 70: ten years
        a=c['die2'];b=a+1.0;age=lp(60,70,cl((t-a-.05)/(b-a-.05)));k=ss(t,b,b+.45) if t>=b else None;v,p=mapv(t,70,age,67,60,(152,262,1.12),g=1. if t>=b else 0,sit1=1.,gr1=4,sit2=k,gr2=int(4*ss(t,b+.35,b+.9)),k1=70,k2=age,sp=2.);hud(v,3,age-60,True,True,g2=t>=b);LB(v,t,a+.05,c['ten']-.06,'HE DIES','AT 70',None,B2);LB(v,t,c['ten'],c['mir']-.05,'60 TO 70','10 YEARS',None,B2)
    elif t<c['go']:                      # looks like a miracle
        a=c['mir'];(v,p),y=grip(t,0,10,10,a-5,P2,P2,.62,(136,272,1.12+.07*ss(t,a,c['go'])),ray=.95);LB(v,t,a+.02,c['go']-.05,'10 YEARS','A MIRACLE?',None,GOLD)
    elif t<c['only']:                    # stand at the finish
        a=c['go'];v,p=finish(t,1,1,0,0,1. if t>c['hasnt'] else .5,keys(t,[(a,(150,268,1.10)),(c['hasnt']-.1,(166,240,1.30)),(c['only'],(166,250,1.36))]),4);LB(v,t,a+.04,c['hasnt']-.05,'GO TO THE','FINISH LINE',None,GOLD);LB(v,t,c['hasnt'],c['only']-.05,"IT HASN'T MOVED",'STILL 70',None,GOLD)
    elif t<c['so']:
        a=c['only'];s=lp(67,60,ss(t,a+.25,a+.95));kn=c['got'];gp=c['gap'];ld_=c['lead'];x7=(MX(60),MX(67))
        def ex(im):
            if a+.2<t<c['didnt']:         # the start line that moved
                for z in np.arange(MX(s)+6,MX(67)+1,10):rect(im,z,LB_-34,z+5,LB_-31,(255,250,236))
                flag(im,MX(67),LA_,B1)
            if c['didnt']-.1<=t<kn:       # no life past the line
                q=t-c['didnt'];
                for i,ag in enumerate((71.6,73.4,75.2,77.)):
                    u=ss(q,.12+.14*i,.3+.14*i)
                    if u>0:
                        for y,n in((LB_,2),):runner(im,n,ag,y,t,'walk',10,al=.42*u,sh=False)
                y=LB_-96;u=ss(q,.2,.6);xe=int(lp(MX(70),MX(77),u));rect(im,MX(70)+4,y,xe,y+4,(255,250,236));txt(im,(MX(73.6),y-18),'+7 YEARS',VT(32),(255,250,236),'mm',DK)
                k=q-1.02
                if k>0:cross(im,k,MX(70)+14,y-34,MX(77)-MX(70)-8,118)
            if t>=kn-.1:                  # seven years of knowing
                u=ss(t,kn,kn+.5);xe=int(lp(x7[0],x7[1],u));pl=.5+.5*math.sin(t*7)
                r=im[LB_-44:LB_+30,x7[0]:xe];m=BB[:r.shape[0],:r.shape[1]]<.30+.25*pl;r[m]=np.clip(r[m]*.45+np.array(GO)*.6,0,255).astype(np.uint8)
                bar(im,60,60+7*u,LB_,GP,t)
                for i in range(3):txt(im,(MX(61.6+i*2),LA_-20+int(2*math.sin(t*4+i))),'?',VT(48),(255,240,226),'mm',(60,16,18))
                for i in range(3):
                    if u>(i+1)/3.4:x=MX(61.6+i*2);y=LB_-20;cv2.ellipse(im,(x,y),(13,8),0,0,360,DK,-1);cv2.ellipse(im,(x,y),(11,6),0,0,360,(255,252,240),-1);cv2.circle(im,(x,y),5,(40,110,180),-1);cv2.circle(im,(x,y),2,(10,14,24),-1)
            if t>=gp:                     # bracket: the gap
                u=ss(t,gp,gp+.4);y=LA_+54;xm=(x7[0]+x7[1])//2;h_=int(70*u);rect(im,xm-h_-2,y-3,xm+h_+2,y+5,DK);rect(im,xm-h_,y-1,xm+h_,y+3,GO)
                for x in(xm-h_,xm+h_-3):rect(im,x-2,y-14,x+5,y+16,DK);rect(im,x,y-12,x+3,y+14,GO)
                rect(im,xm-52,y-16,xm+54,y+18,DK);rect(im,xm-50,y-14,xm+52,y+16,GO);txt(im,(xm+1,y+1),'7 YEARS',VT(32),(60,30,6),'mm')
        cam=keys(t,[(a,(152,262,1.12)),(c['didnt']-.15,(152,262,1.12)),(c['didnt']+.35,(322,266,1.14)),(kn-.15,(322,266,1.14)),(kn+.35,(148,264,1.14)),(gp,(146,264,1.16)),(ld_+.2,(132,264,1.27)),(c['so'],(132,264,1.30))])
        v,p=mapv(t,70,70,67,s,cam,g=.6,sit1=1.,sit2=1.,gr1=4,gr2=4,extra=ex,k1=70,k2=70);
        if t<ld_:hud(v,3,70-s if t<c['didnt'] else 10)
        LB(v,t,a+.05,c['didnt']-.06,'ONLY THE START','LINE MOVED',None,GOLD);LB(v,t,c['didnt'],kn-.06,'NOT 7 MORE YEARS','OF LIFE',None,RED);LB(v,t,kn,gp-.05,'7 MORE YEARS','OF KNOWING',None,GOLD);LB(v,t,gp,ld_-.05,'THIS GAP','HAS A NAME',None,GOLD);LB(v,t,ld_,c['so']-.05,'LEAD TIME','7 YEARS EARLIER',None,GOLD)
    elif t<c['ask']:                     # wrong answer
        a=c['so'];v,p=mapv(t,70,70,67,60,(152,262,1.12),sit1=1.,sit2=1.,gr1=4,gr2=4,k1=70,k2=70);v=dim(v,.45);hud(v,3,10,False,True,g2=1);x=card(v,t-a-.12,'BETTER SURVIVAL','= IT WORKS',200);cross(v,t-a-1.12,*x)
    elif t<c['sw']:                      # count deaths in two equal groups
        a=c['ask'];cm=c['comp'];im=place(65.);im=dim(cv2.resize(cv2.resize(im,(75,130),interpolation=cv2.INTER_AREA),(W,H),interpolation=0),.38)
        ps,dn=c['passes'],c['dont'];lost=lambda n,t0:int(n*cl((t-t0)/.55)+1e-6) if t>t0 else 0
        l1=lost(3,ps+.15) if t<dn else 6-3+lost(3,dn+.05);l2=lost(6,ps+.15) if t<dn else 6
        if t<cm:l1=l2=0
        u=ss(t,a,a+.3);y1=int(lp(-120,96,u));y2=int(lp(H,254,u))
        if y1>0:crowd(im,y1,t,(70,226,150),l1)
        if y2+112<H:crowd(im,y2,t,(210,160,232),l2,300)
        v,p=vw(im,150,262,1.1)
        if u>=1:
            f1=t<c['werent'] and t>cm;tag(v,14,*(28,),'OFFERED THE TEST',(70,226,150));tag(v,14,p(0,222)[1]+2,'NOT OFFERED',(210,160,232))
            if t>cm and t<ps:
                z=p(0,y1) if f1 else p(0,y2);b=z[1];cv2.rectangle(v,(10,b-2),(258,b+125),GO,2)
            if t>=ps:tick(v,249,44,t<dn,t-(ps+.75) if t<dn else t-(dn+.45))
        LB(v,t,a+.10,c['fewer']-.05,'ASK ONE THING','',None,GOLD);LB(v,t,c['fewer'],cm-.05,'DID FEWER','PEOPLE DIE?',None,RED);LB(v,t,cm,ps-.05,'COMPARE','THE TWO GROUPS',None,GOLD);LB(v,t,ps,dn-.05,'SOME SCREENING','PASSES THAT',None,GRN);LB(v,t,dn,c['sw']-.04,"SOME DOESN'T",'',None,RED)
    else:                                # back to the thumb on the button
        a=c['sw'];h=c['pressed']+.05;y=10-7*cl((t-h)/.30);d=t-h;pr=.0+.62*ss(t,c['onlyw'],h-.2)
        if t>h-.2:pr=cl(.62+.38*(t-h+.2)/.2)
        if d>.2:pr=1-ss(d,.2,.55)
        im=gripbg(t,.44);watch(im,pr,y,P2 if y>9.9 else P1,t);dx,dy=shake(d,6);z=lp(1.17,1.12,ss(t,h,DUR));v,p=vw(im,136+dx+1.2*math.sin(t*1.7)*(1-ss(t,h,DUR)),270+dy+1.5*math.sin(t*2.3)*(1-ss(t,h,DUR)),z);LB(v,t,a+.02,c['onlyw']-.05,"CAN'T TELL YOU",'HOW LONG HE LIVED',None,RED);LB(v,t,c['onlyw'],DUR-.25,'ONLY WHEN','YOU PRESSED IT',None,GOLD)
    return cuts(v,t,C,['fin','twice','first','find','begin',c['press']-.42,'die1','rew','same','but','fine','findit','start2','die2','mir','go','only','so','ask','sw'])
if __name__=='__main__':main('movedstart',frame,DUR,sys.argv)
