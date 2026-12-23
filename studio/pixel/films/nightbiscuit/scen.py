"""night kitchen, bed from above, glass man, cut-open duodenum, props"""
import sys;sys.path[:0]=['/home/claude/px/vid/nightbiscuit','/home/claude/px/vid/eyebrow','/home/claude/px']
from germ import *
import functools,facea as FA
A_='/home/claude/px/vid/nightbiscuit/a/';T_='/home/claude/px/vid/nightbiscuit/t/'
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'));X,Y=X_,Y_
BB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
BM=BB(H,W);dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0;er=lambda m,n=3:cv2.erode(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
def tile(im,m,v,pal,d=.8):im[m]=ramp(np.clip(v,0,.99),hx(pal),d)[m]
edge_=lambda m:dil(m)&~m
def poly(p,h=H,w=W):k=np.zeros((h,w),np.uint8);cv2.fillPoly(k,[np.round(np.array(p)).astype(np.int32)],1);return k>0
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def paste(im,a,m,x,y):
    h,w=m.shape;x0,y0=int(round(x-w/2)),int(round(y-h/2));a0,b0=max(0,-x0),max(0,-y0);c,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if c<=a0 or d<=b0:return
    k=m[b0:d,a0:c];im[y0+b0:y0+d,x0+a0:x0+c][k]=a[b0:d,a0:c][k]
BIS=hx('3a1a08 5e2e0e 864818 a86426 c48038 d89a4e e6b46a f0ca88 f8dea8 fcecc8 fff8e4')
# ------------------------------------------------ the man
FA.LA=A_
FA.PAL['N']=dict(SK=hx('2a100e 4c1e18 743826 985036 b66a48 cc845a dea074 eebc96 f8d6b6 feeacc'),LIP=hx('341014 64282a 8c4440 aa5e54 c47a6c dc9a88 efbeac'),IR=hx('120804 28140a 442410 623818 805024 a07038 c49a5c'),BR=hx('08060a 120e14 1e181e 2e262c 443a40'))
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'N');s.K={};X,Y=s.X,s.Y;b=BB(s.h,s.w);ax=np.abs(X);im=s.im
        hr=np.sin(X*2.3+np.sign(X)*(745-Y)*.4+1.2*np.sin(Y*.6+X*.14));n_=noise(s.h,s.w,.8,8);top=np.interp(ax,[0,10,22,29,38,48,58,66,74],[749,747,741.5,729,722,732,748,768,790]);low=690+17*np.clip(ax/60,0,1.4)**2.6
        mo=(ax/28.)**2+((Y-729)/9.)**2<1;q=np.clip(np.minimum((top-Y)/6.,(Y-low)/3.),0,1);s.beard=s.m&~mo&(q>.03)&(q*1.7+.24*n_+.14*hr>b);s.bc=ramp(np.clip(.36+.14*hr+.10*n_-.0045*np.maximum(0,ax-30)-.0016*np.clip(X,0,70),0,.99),hx('0a070b 141016 201a20 322a30 4a4046 6a5c60'),.75).astype(np.uint8)
        # pyjama stripes and buttons on the shirt only (below the collar line)
        col=655+1150*(ax/1000)**1.35-30*np.exp(-(X/30)**2);c=s.m&(Y<col-14);st=c&(np.abs(((X+2.2*np.sin(Y*.06))%15)-7.5)<1.5);im[st]=(im[st]*np.array([.42,.44,.66])).astype(np.uint8)
        k=c&(np.abs(X-1.2)<.7);im[k]=(im[k]*.5).astype(np.uint8)
        for y in(600,555,510,465):d=np.hypot(X-6,Y-y);im[s.m&(d<5)]=(40,24,14);im[s.m&(d<4)]=(236,226,200);im[s.m&(np.abs(np.abs(X-6)-1.3)<.6)&(np.abs(Y-y)<.7)]=(90,60,40)
    def draw(s,chew=0.,side=0.,**k):
        key=(round(chew*6),round(side*3),tuple(sorted((a,str(np.round(b,2))) for a,b in k.items())))
        if key in s.K:return s.K[key]
        im=super().face(**k).copy();im[s.beard]=s.bc[s.beard]
        if chew or side:
            X,Y=s.X,s.Y;w=1/(1+np.exp((Y-724)/2.6))*np.clip((Y-672)/22,0,1)*np.clip(1.25-np.abs(X)/85,0,1);p=s.s/1000;dy=5.5*chew*w*p;ck=np.exp(-(((X-40*np.sign(side or 1))/15)**2+((Y-742)/14)**2));dx=(3.*side*w+3.2*abs(side)*ck*np.sign(side or 1))*p
            q=cv2.remap(im,(s.xx-dx).astype(np.float32),(s.yy-dy).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);q[~s.m]=im[~s.m];im=q
        if len(s.K)>60:s.K.clear()
        s.K[key]=im;return im
BUST=Man('bust');blink=lambda t:0. if (t*.37+.31)%1>.96 else 1.
def chew(t):p=t*1.7;return max(0,math.sin(2*math.pi*p))**.8,math.sin(math.pi*p)*.9
def lit(k,warm=(1.10,.96,.80),cold=(.42,.48,.82),x0=60,x1=215,w=W,h=H):
    x=np.arange(w)[None]+0*np.arange(h)[:,None];u=np.clip((x-x0)/(x1-x0),0,1);q=np.floor(u*5+BB(h,w))/5;return np.array(warm)*(1-q[...,None])+np.array(cold)*q[...,None]
KL_=lit(0);
def person(im,t,y0=0,L=KL_,dx=0,**k):
    a=BUST.draw(**k);m=BUST.m;h,w=m.shape;br=int(round(1.4*math.sin(t*2.1)));x0=(w-W)//2-int(dx);q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);sy=max(0,-(y0+br));dy=max(0,y0+br);n=min(h-sy,H-dy);q[dy:dy+n]=m[sy:sy+n,x0:x0+W];p[dy:dy+n]=a[sy:sy+n,x0:x0+W]
    s=np.roll(np.roll(q,9,1),7,0)&~q;im[s]=(im[s]*.55).astype(np.uint8);im[dil(q)]=(8,6,14);im[q]=np.clip(p*L,0,255).astype(np.uint8)[q];rim=q&~np.roll(q,-2,1)&(BM<.8);im[rim]=np.clip(im[rim]*.5+np.array([70,96,170])*.7,0,255).astype(np.uint8);return im
# hand with biscuit
_h=pk('hand');HS=.80
def _hand():
    im,m,bm=_h['im'].copy(),_h['m'].copy(),_h['bm'];h,w=m.shape;s=(int(w*HS),int(h*HS));R=lambda a:cv2.resize(a.astype(np.uint8),s,interpolation=0);im,m,bm=R(im),R(m)>0,R(bm)>0;cx,cy=_h['cc'][0]*HS,_h['cc'][1]*HS;ys,xs=np.nonzero(bm);r=(xs.max()-xs.min())/2;yy,xx=np.mgrid[0:s[1],0:s[0]];o=[(im,m)]
    L=[(-.80,-.62,.50),(-.38,-.98,.40),(-1.05,-.18,.36)]
    for n in(1,2):
        J=L if n==1 else L+[(-.30,-.55,.42),(-.72,-.10,.40),(.10,-.85,.36)];d=np.min([np.hypot(xx-cx-a*r,yy-cy-b*r)-c_*r for a,b,c_ in J],0)+1.1*noise(s[1],s[0],1.2,4);cut=bm&(d<0);i2,m2=im.copy(),m&~cut;e=bm&~cut&(d<4.5);i2[e]=ramp(np.clip(.62+.16*noise(s[1],s[0],1.,3)-.05*d,0,.99),BIS,.8)[e];e=bm&~cut&(d>=4.5)&(d<5.7);i2[e]=(110,58,22);o.append((i2,m2))
    return o,(cx,cy,r)
HND,(HCX,HCY,HR)=_hand()
def hand(im,n,x,y,L=KL_):
    """biscuit centre at x,y"""
    a,m=HND[n];h,w=m.shape;t=np.zeros((H,W,3),np.uint8);q=np.zeros((H,W),bool);x0,y0=int(round(x-HCX)),int(round(y-HCY));a0,b0=max(0,-x0),max(0,-y0);c_,d=min(w,W-x0),min(h,H-y0)
    if c_<=a0 or d<=b0:return
    t[y0+b0:y0+d,x0+a0:x0+c_]=a[b0:d,a0:c_];q[y0+b0:y0+d,x0+a0:x0+c_]=m[b0:d,a0:c_]
    s=np.roll(np.roll(q,10,0),7,1)&~q;im[s]=(im[s]*.6).astype(np.uint8);im[dil(q)]=(10,6,12);im[q]=np.clip(t*np.minimum(L*1.12,1.15),0,255).astype(np.uint8)[q]
# crumbs: little faceted pieces of biscuit
def _crumbs():
    o=[]
    for i in range(12):
        s=34;yy,xx=np.mgrid[0:s,0:s]-s/2+.5;r=np.random.default_rng(i);an=np.arctan2(yy,xx);R=11*(1+.16*np.sin(3*an+r.uniform(0,6))+.12*np.sin(5*an+r.uniform(0,6))+.06*np.sin(9*an+i));d=np.hypot(xx,yy)/R;m=d<1;n=noise(s,s,2.2,i+4);v=.58-.022*(xx+1.3*yy)+.12*n+.06*noise(s,s,.8,i)-.30*np.clip(d-.75,0,1);a=ramp(np.clip(v,0,.99),BIS,.7).astype(np.uint8);k=(n>1.25)&m;a[k]=BIS[2];a[m&~er(m)]=BIS[1];o.append(np.dstack([a,(m*255).astype(np.uint8)]))
    return o
CRU=_crumbs()
@functools.lru_cache(400)
def _cr(i,s):return cv2.resize(CRU[i%12],(s,s),interpolation=0)
def crumb(im,i,x,y,s,tint=0.):
    a=_cr(int(i),max(3,int(s)))
    if tint>0:a=a.copy();a[...,:3]=np.clip(a[...,:3]*(1-.45*tint)+np.array([150,190,40])*.45*tint,0,255).astype(np.uint8)
    sp(im,a,x,y)
def burst(im,x,y,q,n=24,seed=1,v=120):
    if not 0<=q<.9:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-3.0,.3);u=v*r.uniform(.3,1.);xx=x+math.cos(a)*u*q;yy=y+math.sin(a)*u*q+300*q*q;crumb(im,i+int(q*20),xx,yy,r.uniform(4,11))
# ------------------------------------------------ night kitchen
def clockface(im,x,y,r,h,sec=None,rim=((14,14,24),(60,70,110),(120,134,180)),face=(214,220,232)):
    for q,c in((r+5,rim[0]),(r+4,rim[1]),(r+1,rim[2]),(r-1,(18,18,32)),(r-2,face)):cv2.circle(im,(x,y),int(q),c,-1)
    for i in range(12):
        a=i*math.pi/6;p=(int(round(x+(r-6)*math.sin(a))),int(round(y-(r-6)*math.cos(a))));cv2.circle(im,p,2 if i%3==0 else 1,(30,28,48),-1)
    for L,a,w in((r*.50,h/12,4),(r*.76,h,2)):a*=2*math.pi;cv2.line(im,(x,y),(int(round(x+L*math.sin(a))),int(round(y-L*math.cos(a)))),(20,18,34),w)
    if sec is not None:a=sec*2*math.pi;cv2.line(im,(x,y),(int(round(x+r*.8*math.sin(a))),int(round(y-r*.8*math.cos(a)))),(224,60,70),1)
    cv2.circle(im,(x,y),3,(224,60,70),-1)
def _kitchen():
    n=noise(H,W,2,3);nb=noise(H,W,24,8);im=np.zeros((H,W,3),np.uint8);gl=np.exp(-((X-20)**2+(Y-190)**2)/(2*95**2))
    tx,ty=(X%26),((Y+6)%26);id_=np.floor(X/26)*7+np.floor((Y+6)/26)*13;v=.26+.05*np.sin(id_*3.7)+.02*n+.05*(tx<3)+.04*(ty<3)-.05*((tx>23)|(ty>23));tile(im,Y>=0,v,'060a1c 0c1430 142048 1e3062 2c4680 4464a4 6c8cc8',.8);im[(tx<1)|(ty<1)]=(6,8,22)
    k=(BM<gl*1.15)&(gl>.05);w=ramp(np.clip(.30+.5*gl+.05*np.sin(id_*3.7)+.02*n,0,.99),hx('20141c 48282a 7c4a34 b07a44 dcae68 f6dca0'),.8);im[k]=w[k];im[((tx<1)|(ty<1))&(gl>.12)]=(60,34,30)
    # window with moon and city
    x0,x1,y0,y1=196,292,14,150;k=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);tile(im,k,.20+.0036*(Y-y0)+.03*nb,'04061a 0a1034 141e54 243274 3c5098',.9);d=np.hypot(X-258,Y-48);h_=k&(d<34)&(BM<.5*(1-d/34));im[h_]=(110,130,190);im[k&(d<13)]=(244,240,214);im[k&(np.hypot(X-263,Y-45)<4)]=(214,208,180);im[k&(np.hypot(X-253,Y-53)<2.5)]=(214,208,180)
    r=np.random.default_rng(4);x=x0
    while x<x1:
        w_=int(r.integers(12,22));t=int(r.integers(92,126));b=k&(X>x)&(X<x+w_)&(Y>t);im[b]=(8,10,28)
        for yy in range(t+5,y1,7):
            for xx in range(int(x)+3,int(x)+w_-2,5):
                if r.random()<.35 and xx<x1-2 and xx>x0:im[yy:yy+3,xx:xx+2]=(250,206,110) if r.random()<.7 else (150,190,240)
        x+=w_
    f=(X>x0-7)&(X<x1+7)&(Y>y0-7)&(Y<y1+7)&~k|(k&((np.abs(X-244)<2.5)|(np.abs(Y-84)<2.5)));tile(im,f,.55-.03*(X-244)*(np.abs(X-244)<3)+.03*n,'10142c 222a4c 3a4670 5c6c9c 8a9cc8',.7);im[edge_(f|k)]=(4,4,14)
    # wall cupboards, left, with a lamp under them
    k=(X<176)&(Y<26);tile(im,k,.40+.04*np.sin(Y*.6+nb)+.02*n,'0c0a1c 1c1834 2e2850 46406e 645c8c',.8);im[k&(np.abs(X%88)<1.5)]=(6,6,16);im[(np.abs(Y-26)<1.5)&(X<176)]=(6,6,16)
    # worktop, kettle, jars
    k=Y>338;tile(im,k,.42+.05*nb+.03*n+.4*np.exp(-((X-20)/90)**2)-.001*(Y-338),'140c18 2c1a24 4c3030 744c3c a07050 cc9c70 ecc898',.8);im[(Y>336)&(Y<=339)]=(8,6,14)
    for (cx,w_,t,p) in((18,17,268,'3a1610 7a2c1c b8502c e88850 fcc490'),(268,19,276,'0a1430 14285a 24468c 4470bc 84a8e0')):
        k=(np.abs(X-cx)<w_)&(Y>t)&(Y<340);tile(im,k,.74-.028*(X-cx+w_*.5)+.03*n,p,.8);im[edge_(k)]=(8,6,14);k=(np.abs(X-cx)<w_+2)&(Y>t-9)&(Y<=t);tile(im,k,.7-.03*(X-cx),'2a1a1a 5a3a2c 946444 cc9c6c',.8);im[edge_(k)&(Y<t+1)]=(8,6,14)
    return im
KIT=_kitchen()
def kitchen(t,h=2.0):
    im=KIT.copy();clockface(im,42,72,29,h,(t%60)/60*1.0+.5);
    for i in range(12):
        x=(30+i*23+6*math.sin(t+i))%W;y=(60+i*47-t*7)%330
        if KIT[int(y),int(x)].sum()>240:im[int(y),int(x)]=(255,240,200)
    return im
# ------------------------------------------------ bed and bedside table from above (460 wide)
BW=460;XB,YB=np.meshgrid(np.arange(BW).astype(float),np.arange(H).astype(float));BMB=BB(H,BW)
def rampB(v,p,d=.8):p=hx(p) if isinstance(p,str) else p;return p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+(BMB-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
def biscuit(im,x,y,r,rot=0.):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r-8)),int(min(w,x+r+10)),int(max(0,y-r-8)),int(min(h,y+r+12))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);T=im[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;s=np.hypot(xx-x-4,yy-y-6)/r<1;T[s]=(T[s]*.45).astype(np.uint8);sd=np.hypot(xx-x,yy-y-3)/r<1;T[sd]=BIS[2];an=np.arctan2(yy-y,xx-x)+rot;n=noise(H,W,2,5)[:yy.shape[0],:yy.shape[1]];v=.66-.10*((xx-x)+(yy-y))/r+.05*n-.22*np.clip((d-.80)/.2,0,1)+.07*np.sign(np.sin(an*34))*(d>.90);k=d<1;a=ramp_(np.clip(v,0,.99),BIS,BB(*yy.shape));T[k]=a[k];T[k&(np.abs(d-.85)<.02)]=BIS[3];T[(d>=1)&(d<1.05)]=(30,12,6)
    for i in range(13):
        a_,q=(0,0) if i==0 else ((i*math.pi/2+.78,.36) if i<5 else (i*math.pi/4,.67));xx_,yy_=x+r*q*math.cos(a_+rot),y+r*q*math.sin(a_+rot);h2=np.hypot(xx-xx_,yy-yy_);T[(np.hypot(xx-xx_-1,yy-yy_-1)<max(1.3,r*.075))]=BIS[9];T[h2<max(1.1,r*.06)]=BIS[1]
def _bed():
    n=noise(H,BW,2,3);nb=noise(H,BW,22,8);im=rampB(.30+.05*nb+.03*n,'0c0a1a 1a1630 2a2448 3e3664');im[(YB%64<1.5)|(((XB+np.floor(YB/64)*50)%120)<1.5)]=(8,6,18)
    # mattress and sheet
    m=(XB>168);sh=(XB>156)&(XB<=168);im[sh]=(im[sh]*.4).astype(np.uint8);fo=np.sin(XB*.05+1.8*np.sin(YB*.013))+.7*np.sin(YB*.045+XB*.03);im[m]=rampB(.46+.06*fo+.03*n,'141c40 223060 344884 4e68a8 7494cc a4c0e8')[m];im[np.abs(XB-168)<1.5]=(8,10,28)
    # pillow
    cx,cy=318,150;d=(np.abs((XB-cx)/134)**3.4+np.abs((YB-cy)/106)**3.4)**(1/3.4)+.018*np.sin(np.arctan2(YB-cy,XB-cx)*9);s=np.roll(np.roll(d<1,12,0),-8,1);im[s]=(im[s]*.55).astype(np.uint8);h_=np.sqrt(np.clip(1-d**3,0,1))*46-16*np.exp(-(((XB-cx)/70)**2+((YB-cy-20)/70)**2))+2.4*np.sin((np.arctan2(YB-cy,XB-cx)*11))*np.clip(d*1.6-.6,0,1);gy,gx=np.gradient(h_);k=d<1;im[k]=rampB(.56+.13*-(gx*.8+gy)+.02*n-.10*np.clip(d-.9,0,1)*5,'1a2448 2c3e72 465e9c 6c8ac4 9cb8e4 c8dcf6 eef6ff')[k];im[(d>=1)&(d<1.012)]=(8,10,28)
    return im
BED=_bed()
def _table():
    n=noise(H,BW,2,3);im=BED.copy();k=(XB<146)&(YB>40)&(YB<420);s=(XB<158)&(YB>50)&(YB<434);im[s&~k]=(im[s&~k]*.4).astype(np.uint8);wv=np.sin(YB*.05*1.2+2.4*np.sin(XB*.07+YB*.006)+noise(H,BW,14,2)*.8);im[k]=rampB(.46+.10*wv+.04*n-.0004*(YB-100),'180c14 321a20 542e2a 7c4834 a86c48 d09a68')[k];im[edge_(k)]=(8,4,12)
    # plate
    d=np.hypot(XB-72,YB-235);s=np.hypot(XB-80,YB-247)<66;im[s]=(im[s]*.45).astype(np.uint8);q=d<66;im[q]=rampB(.70-.0028*((XB-72)+(YB-235))-.18*((d>46)&(d<50))+.02*n,'2a3866 4a609a 7490c4 a8c0e4 d4e4f6 f8fcff')[q];im[(d>=66)&(d<67.5)]=(10,10,28);im[(np.abs(d-58)<1.2)]=(60,96,180)
    # glass of water, seen from above
    d=np.hypot(XB-42,YB-345);s=np.hypot(XB-50,YB-355)<21;im[s]=(im[s]*.5).astype(np.uint8);q=d<21;im[q]=rampB(.55-.012*((XB-42)+(YB-345))+.03*n,'1a3c6c 2e6498 5494c4 90c4e4 d4f0fc')[q];im[np.abs(d-20)<1.3]=(200,226,250);im[np.abs(d-15)<.7]=(150,196,232);im[(np.hypot(XB-35,YB-338)<3)]=(255,255,255);im[(d>=21.3)&(d<22.5)]=(8,8,24)
    # digital clock lying back on its foot
    k=(XB>10)&(XB<104)&(YB>84)&(YB<138);s=np.roll(np.roll(k,8,0),7,1);im[s&~k]=(im[s&~k]*.45).astype(np.uint8);im[k]=rampB(.5-.006*(YB-84)+.02*n,'0c0c18 1a1a2c 2c2c44 44445e 66667e')[k];im[edge_(k)]=(4,4,10);k=(XB>16)&(XB<98)&(YB>90)&(YB<130);im[k]=(24,6,12);return im
TBL=_table()
for _x,_y,_r in((52,215,25),(96,219,25),(56,257,25),(98,259,25),(74,237,26)):biscuit(TBL,_x,_y,_r,_x*.7)
BLL=lit(0,(.66,.74,1.06),(.36,.42,.76),70,300,W,H)
def duvet(t,y=338):
    b=1.6*math.sin(t*1.5);yy=y+7*np.sin(XB*.045)+4*np.sin(XB*.11+1)-b;k=(XB>150)&(YB>yy);fo=np.sin(XB*.040+2.2*np.sin(YB*.017))+.8*np.sin(YB*.05-XB*.028+1.4)+.5*np.sin(XB*.11+YB*.05);im=rampB(.44+.10*fo+.03*_DN-.0004*(YB-y)+.02*b,'0a1a30 123050 1c4a70 2e6c92 5096b4 8cc6d4 c8ecec');h_=k&(YB<yy+26);im[h_]=rampB(.62+.08*fo+.03*_DN-.006*(YB-yy),'1a2448 2c3e72 465e9c 6c8ac4 9cb8e4 c8dcf6 eef6ff')[h_];e=k&(np.abs(YB-yy-26)<1.2);im[e]=(10,14,34);return im,k,yy
_DN=noise(H,BW,2,9)
def bed(t,asleep=1.,wake=0.,red=0.):
    im=TBL.copy();I=im[84:140,10:110]
    if int(t*2)%2 or True:txt(im,(57,111),'2:00' if int(t*2)%2==0 else '2 00',VT(48),(255,70,64),'mm')
    o=lp(1,0,asleep);k=dict(open=(o*(1.15 if wake else 1),)*2,worry=.9*wake,brow=(.5*wake,.5*wake),mouth=.22*wake,smile=2.2*asleep,gaze=(0,0)) if o>0 else dict(open=(0,0),smile=2.2)
    a=BUST.draw(**k);m=BUST.m;h,w=m.shape;x0,y0=318-w//2,4;br=int(round(math.sin(t*1.5)));cut=min(h,H-y0);q=np.zeros((H,BW),bool);p=np.zeros((H,BW,3),np.uint8);ws=min(w,BW-x0);q[y0:y0+cut,x0:x0+ws]=m[:cut,:ws];p[y0:y0+cut,x0:x0+ws]=a[:cut,:ws]
    s=np.roll(np.roll(q,10,0),8,1)&~q;im[s]=(im[s]*.55).astype(np.uint8);im[dil(q)]=(6,8,22);u=np.clip((XB-230)/170,0,1);u=(np.floor(u*5+BMB)/5)[...,None];L=np.array([.74,.80,1.06])*(1-u)+np.array([.38,.44,.80])*u;z=np.clip(p*L,0,255).astype(np.uint8)
    if red>0:g=(np.exp(-((XB-318)**2+(YB-330)**2)/(2*70**2))*red)[...,None];z=np.clip(z+g*np.array([90,-10,-20]),0,255).astype(np.uint8)
    im[q]=z[q];d,k,yy=duvet(t);s=np.roll(k,-7,0)&~k&(XB>168);im[s]=(im[s]*.6).astype(np.uint8);im[k]=d[k];im[np.abs(YB-yy)*(XB>150)+999*(XB<=150)<1.2]=(8,10,28)
    # moonlight through the window bars
    mz=((XB*.5+YB*.9+60)%230);k=(mz>16)&(mz<120)&(np.abs(mz-68)>4)&(np.abs((XB*.9-YB*.42+300)%150-75)>4)&(BMB<.26);im[k]=np.minimum(255,im[k].astype(int)+np.array([26,32,40])).astype(np.uint8)
    for i in range(14):x=(i*37+t*5)%BW;y=(i*71-t*6)%H;im[int(y),int(x)]=np.minimum(255,im[int(y),int(x)].astype(int)+60)
    if asleep>.9:
        for i in range(3):
            q_=(t*.45+i/3)%1;tx=(int(250-18*q_+4*math.sin(q_*5+i)),int(78-58*q_));txt(im,tx,'z',VT(48 if i==1 else 32),tuple(int(lp(230,110,q_)) for _ in range(2))+(255,),'mm')
    return im
# ------------------------------------------------ glass man, front
GL=pk('glass')
def glassbg(P,h,w,skin,gl):
    yy,xx=np.mgrid[0:h,0:w].astype(float);bb=BB(h,w);rp=lambda v,p,d=.85:hx(p)[np.clip(np.floor(np.clip(v,0,.99)*len(hx(p))+(bb-.5)*d),0,len(hx(p))-1).astype(int)].astype(np.uint8)
    im=rp(.30+.07*noise(h,w,26,4)+.30*np.exp(-(((xx-gl[0])/170.)**2+((yy-gl[1])/240.)**2)),'030a12 06141e 0a222e 10323e 1a4650')
    if skin is not None:
        m=skin['m'];l=cv2.GaussianBlur(((skin['im']@np.array([.3,.59,.11]))/255).astype(np.float32),(0,0),2.);d=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5);d[:, :3]=99;rim=np.clip(1-d/15,0,1);g=rp(.04+.34*l+.42*rim**1.5+.02*noise(h,w,3,3),'04141e 082430 0e3a48 165666 24808c 50b4b4 9ce8dc');im[m]=g[m];im[m&(d<1.8)]=(150,244,226)
    else:im=rp(.40+.05*noise(h,w,26,4)+.03*noise(h,w,3,3)+.20*np.exp(-(((xx-gl[0])/170.)**2+((yy-gl[1])/200.)**2)),'04141e 082430 0e3a48 165666 24808c')
    for k,a,t in P:
        if k is None:continue
        q=k['m'];im[q]=np.clip(im[q]*.40+k['im'][q]*np.array(t)*a,0,255).astype(np.uint8);e=q&~er(q);im[e]=np.clip(im[e]*.6+np.array([80,140,150])*.4,0,255).astype(np.uint8)
    return im
def _gl():
    w,n=GL['wide'],GL['near'];a=glassbg([(w['lung'],.34,(.7,.85,1.)),(w['jej'],.22,(.7,.9,1.)),(w['colon'],.30,(.7,.9,1.)),(w['panc'],.40,(.9,.9,.8)),(w['liver'],.36,(.8,.8,1.))],900,480,w['skin'],(240,620))
    b=glassbg([(n['colon'],.30,(.7,.9,1.)),(n['panc'],.55,(1.,.95,.8)),(n['liver'],.40,(.8,.8,1.))],520,300,None,(110,250));o=[]
    for im,g,D in((a,w['gut'],w),(b,n['gut'],n)):
        q=g['m'];s=np.roll(np.roll(q,6,0),4,1)&~q;im[s]=(im[s]*.5).astype(np.uint8);im[q]=g['im'][q];o.append(im)
    d=n['gut'];nm=list(d['names']);duo=np.isin(d['pid'],[i for i,z in enumerate(nm) if 'duoden' in z]);d=w['gut'];nm=list(d['names']);dw=np.isin(d['pid'],[i for i,z in enumerate(nm) if 'duoden' in z]);n_,lb_,st_,_c=cv2.connectedComponentsWithStats(duo.astype(np.uint8));duo=lb_==1+int(np.argmax(st_[1:,4]));return o[0],o[1],duo,dw
GW,GN,DUO,DUOW=_gl();RD=GL['wide']['road'];_L=np.r_[0,np.cumsum(np.hypot(*np.diff(RD,axis=0).T))];RN=GL['near']['road']
def road(u):d=cl(u)*_L[-1];return np.interp(d,_L,RD[:,0]),np.interp(d,_L,RD[:,1])
UB=RN[83];UW=RD[83];UBEND=float(_L[85]/_L[-1])         # first bend: first part of the duodenum
def halo(im,x,y,R,col,k=.6):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-R)),int(min(w,x+R)),int(max(0,y-R)),int(min(h,y+R))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/R;q=BB(h,w)[y0:y1,x0:x1]<k*1.3*(1-d);T=im[y0:y1,x0:x1];T[q]=np.clip(T[q]*.45+np.array(col)*.6,0,255).astype(np.uint8)
def sore(im,x,y,t,g,s=1.,calm=0.):
    """the sore spot on a glass view: glow follows acid 0..1"""
    p=.5+.5*math.sin(t*9);halo(im,x,y,(26+22*g+6*p*g)*s,(255,70,40) if calm<.5 else (90,230,160),.25+.65*g if calm<.5 else .5);r=int(6*s)
    cv2.circle(im,(int(x),int(y)),r+2,(50,6,12),-1);cv2.circle(im,(int(x),int(y)),r,(255,int(210-120*g),120) if calm<.5 else (170,250,200),-1);cv2.circle(im,(int(x),int(y)),max(1,r-3),(120,14,20) if calm<.5 else (40,140,100),-1)
# ------------------------------------------------ the cut-open outlet
SE=pk('sec');SLM,SID,SDN=SE['lum'],SE['isd'],SE['din'];UX,UY=SE['u'];PYX,PYY=SE['py']
POOLM=SLM&~SID&(X>200)
FLOORY=np.array([np.nonzero(SLM[:300,x])[0].max() if SLM[:300,x].any() else 0 for x in range(W)],float)
_mn=noise(H,W,3,21);_m2=noise(H,W,1.2,22)
def dpath(q):
    """drop: over the lip of the outlet, along the floor edge, falls in the crater. q 0..1"""
    if q<.45:u=q/.45;return lp(226,196,u),lp(196,192,u)-3*math.sin(u*math.pi)
    u=(q-.45)/.55;return lp(196,UX+2,u**.8),lp(192,UY+13,u**2.0)-7*math.sin(u*math.pi)
def section(t,stage=8,hits=(),food=0.,gone=0.,level=190.,glow=0.,soak=0.,acid=1.):
    j=int(round(cl(stage/8.)*8));im,Lm=SE['st'][j];im=im.copy();op=Lm
    # acid pool in the stomach
    A=AC[int(t*9)%12];s=level+1.5*np.sin(X[0]/9+t*4.2)+1.0*np.sin(X[0]/5-t*5.3);d=Y-s[None];k=POOLM&(d>0);im[k]=(im[k]*.30+A[k]*.70).astype(np.uint8);im[k&(d<2.2)]=(238,255,140);r=np.random.default_rng(12)
    for i in range(14):
        x=r.uniform(226,292);y1=r.uniform(214,270);y=y1-((t*r.uniform(12,30)+r.uniform(0,90))%max(16,y1-level));iy,ix=int(y),int(x)
        if 0<iy<H and POOLM[iy,ix] and SDN[iy,ix]>4 and y>level+3:bl(im,x,y,1.3+(i%3)*.6,BUB,(60,96,10))
    # glow of the sore spot
    if glow>0 and j>0:
        p=.5+.5*math.sin(t*10);d=np.hypot(X-UX,(Y-UY-8)*1.1);R=24+30*glow+5*p*glow;k=(d<R)&(d>8)&(BM<(.18+.75*glow)*(1-d/R)*1.5);im[k]=np.clip(im[k]*.5+np.array([255,84,30])*.62,0,255).astype(np.uint8)
        k=op&~SLM&(BM<.85*glow*(.6+.4*p));im[k]=np.clip(im[k]*.45+np.array([255,150,60])*.55,0,255).astype(np.uint8)
    # food: a soft heap on the floor of the bend
    if food>0:
        g=gone;hx_=(8+30*np.exp(-((X[0]-(UX-6))/46)**2))*food*(1-ss(g,.05,.75));top=UY+2-hx_+1.8*_mn[60];dug=np.where(np.abs(X[0]-UX)<24,1,0);k=op&(X>76)&(X<197)&(Y>top[None])&(Y<UY+24)&((X>96)|(Y<UY+3))&(hx_[None]>2.5)
        v=.60+.10*_mn+.08*_m2-.008*(Y-top[None])+.05*np.sin(X*.2+t);a=ramp(np.clip(v,0,.99),BIS,.8);im[dil(k)&op&~k]=(70,34,14);im[k]=a[k]
        if soak>0:q=k&(BM<.75*soak*np.exp(-((Y-top[None])/15)**2-((X-UX-8)/40)**2));im[q]=np.clip(im[q]*.35+np.array([158,206,40])*.65,0,255).astype(np.uint8)
        r=np.random.default_rng(9)
        for i in range(34):
            a_=r.uniform(0,.75);q=cl((food-a_)/.25);xs,h0=UX-6+r.normal(0,24),r.uniform(0,1);sz=r.uniform(8,17);lv=cl((g-r.uniform(0,.55))/.45)
            if q<=0:continue
            xs=cl(xs,88,186);ys=UY-(8+30*math.exp(-((xs-UX+6)/46)**2))*h0*.95+2
            if q<1:
                if q<.4:u=q/.4;x,y=lp(270,204,u),lp(150,188,u**.7)
                else:u=(q-.4)/.6;x,y=lp(204,xs,u),lp(188,ys,u*u)-10*math.sin(u*math.pi)
            elif lv>0:
                if lv<.35:u=lv/.35;x,y=lp(xs,74,u),lp(ys,200,u)-6*math.sin(u*math.pi)
                else:u=(lv-.35)/.65;x,y=48+9*math.sin(i)+8*u,lp(200,540,u**1.4)
            else:x,y=xs,ys+.8*math.sin(t*3+i)
            if y<H:crumb(im,i+int(8*lv),x,y,sz,soak*(.3+.7*(i%3==0)))
    # drops
    for h in hits:
        q=(t-h)/.62+1;land=UY-30*food*(1-gone) if food*(1-gone)>.3 else None
        if 0<q<1:
            x,y=dpath(q)
            if land is not None:y=min(y,land)
            bl(im,x,y,5.4,ACP,(24,50,4));bl(im,x+3*(1-q)+2,y-6,2.4,ACP,(24,50,4))
        elif 1<=q<1.7:
            u=(q-1)/.7
            if land is None:
                rr=np.random.default_rng(int(h*100))
                for i in range(9):a=rr.uniform(-2.8,-.35);v=rr.uniform(30,64);bl(im,UX+math.cos(a)*v*u,UY+12+math.sin(a)*v*u+46*u*u,2.6*(1-u*.6),ACP,(30,60,4))
                cv2.ellipse(im,(int(UX),int(UY+10)),(int(6+26*u),int(3+10*u)),0,0,360,(255,250,170) if u<.5 else (255,150,60),1)
            else:cv2.ellipse(im,(int(UX+4),int(land)),(int(4+9*(1-u)),3),0,0,360,(200,232,80),-1)
    return im
def acidgauge(v,t,t0,val,y=26):
    y=int(lp(-60,y,ss(t,t0,t0+.18)));x0,x1=14,256
    if y<0:return
    e=val>.6;m=.3<val<=.6;cc=(255,84,66) if e else (255,190,70) if m else (90,224,160);v[y+3:y+53,x0+3:x1+3]=(4,6,10);v[y-1:y+49,x0-1:x1+1]=(130,150,150);v[y:y+48,x0:x1]=(10,24,28) if not(e and int(t*6)%2) else (52,12,18);v[y:y+2,x0:x1]=cc;txt(v,(x0+8,y+1),'ACID ON SORE SPOT',VT(32),(240,240,220))
    for i in range(19):xx=x0+8+i*12;on=i<val*19-.01;v[y+32:y+43,xx:xx+9]=cc if on else (32,48,52);v[y+32:y+35,xx:xx+9]=tuple(min(255,q+44) for q in cc) if on else (24,38,42)
# ------------------------------------------------ props
def flipclock(v,x,y,r,h,t,t0):
    q=ss(t,t0,t0+.15)
    if q<=0:return
    r=int(r*q);clockface(v,x,y,max(8,r),h,None,((8,10,20),(180,130,50),(250,206,110)),(246,241,226))
WOOD=TAB
def boxshot(t,t0,cr=None):
    """a plain generic box of painkillers; tablets tumble out"""
    im=np.clip(WOOD*np.array([.62,.66,.98]),0,255).astype(np.uint8);x0,y0,x1,y1=40,120,262,262;I=Image.fromarray(im);d=ImageDraw.Draw(I);ol=(10,10,20);d.polygon([(x0+10,y0+14),(x1+18,y0+14),(x1+18,y1+18),(x0+10,y1+18)],fill=(16,8,18));d.polygon([(x0,y0),(x1,y0),(x1+11,y0-13),(x0+13,y0-13)],fill=(206,226,236),outline=ol);d.polygon([(x1,y0),(x1+11,y0-13),(x1+11,y1-11),(x1,y1)],fill=(24,96,104),outline=ol);d.rectangle((x0,y0,x1,y1),fill=(240,240,232),outline=ol);im=np.array(I)
    k=(X>x0)&(X<x1)&(Y>y0)&(Y<y1);tile(im,k,.86-.12*(X-x0)/222-.08*(Y-y0)/142+.02*noise(H,W,2,3),'7a8496 a4aebc ccd2d6 ecebe0 fbf8ec');k&=Y>y0+92;tile(im,k,.62-.25*(X-x0)/222,'08383e 10585e 1c8084 44b0aa 90dcd0');im[(X>x0)&(X<x1)&(np.abs(Y-y0-92)<1.5)]=(255,176,70);txt(im,(151,y0+30),'IBUPROFEN',VT(48),(20,64,84),'mm');txt(im,(151,y0+66),'TABLETS',VT(32),(70,76,90),'mm');txt(im,(151,y0+117),'PAINKILLER',VT(32),(240,252,244),'mm')
    for i,(x,y) in enumerate(((66,300),(122,306),(182,298),(238,306),(92,340),(152,344),(214,340))):
        q=(t-t0-.10-i*.05)/.22
        if q>0:tablet(im,x,lp(y-130,y,min(1,q)**1.6)-(6*math.sin(min(1,(q-1)/.6)*math.pi) if 1<q<1.6 else 0),19,.62,hx('5a4a5c 8c7c8e c0b0b8 e8dcd8 fcf4ea ffffff'))
    return im
def breathbag(t,f):
    im=kitchen(t);im=(im*.8).astype(np.uint8);im=person(im,t,6,KL_,0,open=(.8*blink(t),)*2,gaze=(0,-3),mouth=.16,worry=.1);mx,my=150,256;P=bez([(mx,my),(mx+4,my+34),(mx-24,my+44),(mx-22,my+66)],22);d,u=polyd(X,Y,P);k=d<7;im[d<8.6]=(10,12,20);im[k]=ramp(np.clip(.75-d/8*.4+.15*(u*20%1<.3),0,.99),hx('3c7088 6ca4b8 a8d4de e4f8fa'),.7)[k];k=(np.abs(X-mx)<13)&(np.abs(Y-my)<7);im[dil(k)]=(14,14,22);im[k]=(236,240,240)
    bx,by=mx-22,my+126;hw,hh=lp(20,52,f),60;d=(np.abs((X-bx)/hw)**3.2+np.abs((Y-by)/hh)**3.2)**(1/3.2);s=np.roll(np.roll(d<1,9,0),6,1);im[s]=(im[s]*.5).astype(np.uint8);hg=np.sqrt(np.clip(1-d**2.4,0,1))*lp(6,30,f)+(1-f*.75)*3.4*np.sin(X/5+2*np.sin(Y/17))+1.2*noise(H,W,5,5)*(1.2-f);k=d<1;gy,gx=np.gradient(hg);im[k]=ramp(np.clip(.50-.16*(gx*.8+gy)+.02*noise(H,W,1,2),0,.99),hx('28324a 4c5c7c 7c90ae b0c4d8 dcecf4 ffffff'),.7)[k];im[(d>=1)&(d<1.045)]=(12,12,22);k=(np.abs(X-bx)<11)&(np.abs(Y-by+hh)<6);im[dil(k)]=(12,20,40);im[k]=(70,140,220)
    k=(np.abs(X-bx)<min(34,hw-6))&(np.abs(Y-by-2)<14);im[k]=(246,241,226)
    if f>.5:txt(im,(int(bx),int(by+3)),'BREATH',SK,(30,30,50),'mm')
    for i in range(9):q=(t*1.9+i/9)%1;p=P[int(q*21)];bl(im,p[0],p[1],2.4,PAL_,(30,60,80))
    return im
def germs(t,die=None):
    im,mt=wall(t);im=im.copy();colony(im,t,8,None,die,0.,17)
    for i,(x,y,k,a) in enumerate(((150,112,'m',.1),(238,66,'s',-.5),(58,60,'s',.6))):
        x+=5*math.sin(t*1.7+i);y+=5*math.sin(t*2.3+i*2);S=hps(a+.16*math.sin(t*2+i),t,k,12,i*3)
        if die is not None:
            q=cl((t-die-.03*i)/.40)
            if q>=1:continue
            if q>0:S=eaten(S,q,3);fizz(im,x,y,t,die,.4,16,30,34,i)
        else:cloud(im,x,y,62 if k=='m' else 26,t+i,.72,.9,8)
        sp(im,S,x,y)
    return im
def tap(im,t,close):
    """brass acid tap over the stomach: wheel turns, dripping stops"""
    cx,cy=250,92;k=(np.abs(X-cx)<11)&(Y<154)&(Y>-1);im[np.roll(k,6,1)&~k]=(im[np.roll(k,6,1)&~k]*.5).astype(np.uint8);im[dil(k,5)]=(20,10,10);tile(im,k,.66-.05*(X-cx+3)+.04*(np.sin(Y*.5)>.9),'3a2008 74480e b07c20 e0b248 fae498 fffbe0',.7);k=(np.abs(X-cx)<16)&((np.abs(Y-146)<7)|(np.abs(Y-46)<6));im[dil(k,5)]=(20,10,10);tile(im,k,.70-.04*(X-cx+4)-.03*(Y%100-46)*(Y>100),'3a2008 74480e b07c20 e0b248 fae498 fffbe0',.7)
    a0=close*2*math.pi*1.6;R=33
    for w,c in((13,(30,4,10)),(9,(190,30,44)),(3,(255,124,110))):cv2.circle(im,(cx,cy),R,c,w)
    for i in range(4):
        a=a0+i*math.pi/2;e=(int(cx+R*math.cos(a)),int(cy+R*math.sin(a)))
        for w,c in((9,(30,4,10)),(6,(190,30,44)),(2,(255,124,110))):cv2.line(im,(cx,cy),e,c,w)
    cv2.circle(im,(cx,cy),10,(30,4,10),-1);cv2.circle(im,(cx,cy),8,(240,196,90),-1);cv2.circle(im,(cx-2,cy-2),3,(255,250,220),-1)
    g=1-close
    if g>.05:
        k=(np.abs(X-cx-1.2*np.sin(Y*.3-t*20))<6.5*g)&(Y>154)&(Y<192);im[dil(k)]=(40,70,6);tile(im,k,.6-.06*(X-cx)+.15*np.sin(Y*.4-t*26),'5c8c0c 96cc1c d0f450 fbffc8',.6)
def weekchip(v,t,t0,n,x=14,y=92):
    q=ss(t,t0,t0+.15)
    if q<=0:return
    x=int(lp(-100,x,q));
    if x<0:return
    w,h=84,62;v[y+4:y+h+4,x+4:x+w+4]=(6,6,12);v[y-1:y+h+1,x-1:x+w+1]=(14,12,20);v[y:y+h,x:x+w]=(246,241,226);v[y:y+24,x:x+w]=(206,48,52);txt(v,(x+w//2,y+11),'WEEK',VT(32),(255,240,230),'mm');txt(v,(x+w//2,y+43),str(n),VT(48),(30,26,40),'mm')
def _loo():
    n=noise(H,W,2,3);nb=noise(H,W,20,4);im=np.zeros((H,W,3),np.uint8);tx,ty=(X+Y*.0)%34,Y%34;id_=np.floor(X/34)*5+np.floor(Y/34)*11;tile(im,Y>=0,.36+.05*np.sin(id_*2.7)+.02*n+.06*((tx<4)|(ty<4)),'08121e 102434 1c3c50 305c70 548894',.8);im[(tx<1.4)|(ty<1.4)]=(8,16,28);cx,cy=150,232
    k=(np.abs(X-cx)<88)&(Y>28)&(Y<104);s=np.roll(np.roll(k,10,0),9,1);im[s]=(im[s]*.45).astype(np.uint8);P='4a5a78 7c90ac b0c2d4 dce8ee f8fcfc ffffff';tile(im,k,.80-.0016*(X-60)-.004*(Y-28)+.02*n,P);im[edge_(k)]=(10,14,26);k=np.hypot((X-cx)/16,(Y-62)/9)<1;tile(im,k,.6-.03*(X-cx),'3c4658 78889c c0ccd8 f4f8fa');im[edge_(k)]=(20,26,40)
    d=np.hypot((X-cx)/92,(Y-cy-8)/134);s=np.roll(np.roll(d<1,12,0),10,1);im[s]=(im[s]*.45).astype(np.uint8);k=(d<1)&(Y>98);tile(im,k,.78+.28*(np.abs(d-.86)<.10)*0-.0015*(X-60)-.0008*(Y-100)-.35*np.clip((.74-d)/.1,0,1)*.0+.02*n,P);im[(d>=1)&(d<1.015)&(Y>98)]=(10,14,26);im[(np.abs(d-.72)<.012)&(Y>98)]=(80,96,120);e=np.hypot((X-cx)/62,(Y-cy-10)/92);k=e<1;tile(im,k,.72-.55*np.clip(e*0+(Y-cy+70)/-220+.35,0,1)-.25*(1-e)+.02*n-.0012*(X-cx),P);w=np.hypot((X-cx)/46,(Y-cy-24)/60);im[(w<1.05)&(w>=1)]=(50,60,80);return im,w
LOO,LW=_loo()
def loo(t):
    im=LOO.copy();k=LW<1;v=.18+.08*np.sin(X*.10+Y*.06+t*3)+.06*np.sin(Y*.16-X*.05-t*4)+.05*noise(H,W,6,4)+.5*(np.sin(LW*16-t*6)>.97)*.4;im[k]=ramp(np.clip(v,0,.99),hx('050308 0c070c 180e12 2a1a1c 463030'),.8)[k];k=(np.hypot((X-126)/9,(Y-222)/16)<1)&(BM<.5);im[k]=(150,150,176);return im
def _hosp():
    n=noise(H,W,2,3);nb=noise(H,W,26,8);im=np.zeros((H,W,3),np.uint8);tile(im,Y>=0,.18+.0014*Y+.05*nb,'04061a 0a1034 141e54 243274 3c5098',.9);r=np.random.default_rng(3)
    for _ in range(60):im[int(r.integers(0,120)),int(r.integers(0,W))]=(200,210,250)
    k=(X>34)&(X<266)&(Y>96)&(Y<392);tile(im,k,.56-.0012*(X-34)-.0004*(Y-96)+.02*n,'141a38 26305c 3e4c80 6074a6 8ca2cc');im[edge_(k)]=(4,4,14)
    for y in range(172,300,38):
        for x in range(48,250,34):
            w=(X>x)&(X<x+22)&(Y>y)&(Y<y+24);on=r.random()<.7;tile(im,w,.8-.02*(Y-y),'a05c20 e0a040 fcdc88 fff6d0' if on else '0a1030 142050 20306c',.7);im[edge_(w)]=(16,18,40)
    k=(X>84)&(X<216)&(Y>306)&(Y<392);tile(im,k,.86-.0025*np.abs(X-150)*2-.002*(Y-306),'c07830 f0b858 ffe6a0 fffbe6',.7);im[edge_(k)]=(12,12,30);im[k&((np.abs(X-150)<1.5)|(np.abs(X-117)<1)|(np.abs(X-183)<1))]=(110,84,70);k=(X>66)&(X<234)&(Y>292)&(Y<308);tile(im,k,.7-.03*(Y-292),'5a0c18 9c1c2c d83c44 fc7c70');im[edge_(k)]=(12,8,20)
    k=(np.abs(X-150)<90)&(np.abs(Y-128)<24);im[dil(k,5)]=(10,10,28);tile(im,k,.6-.01*(Y-128),'5a0c18 9c1c2c d83c44 fc7c70');txt(im,(151,128),'HOSPITAL',VT(48),(255,250,236),'mm')
    k=Y>392;tile(im,k,.34+.04*nb+.03*n+.4*np.exp(-((X-150)/60)**2-((Y-392)/50)**2),'06081a 10142c 1c2242 30385c 5a5c70 a08c70',.8);im[k&(np.abs(((X-150)/(Y-340)*60)%44-22)<2)&(Y>430)]=(150,150,130);return im
HOS=_hosp()
def hosp(t):
    im=HOS.copy();on=int(t*7)%2
    for x,c_ in((58,(255,60,60)),(242,(80,140,255))):
        if on==(x>100):halo(im,x,86,64,c_,.75)
        cv2.rectangle(im,(x-10,88),(x+10,97),(20,16,30),-1);cv2.rectangle(im,(x-8,80),(x+8,90),c_ if on==(x>100) else tuple(q//3 for q in c_),-1)
    return im
# stomach ulcer on the inner curve, for the wrong answer
def _stoulc():
    im=SI.copy();cy=196;cx=float(np.nonzero(SL[cy])[0][0]);r1=22;yy=Y-cy;h=(np.abs(yy)<r1)&(X>cx-17*np.clip(1-(np.abs(yy)/r1)**2.6,0,1)+.9*np.sin(Y*.9))&(X<cx+6)&~SL;D=cv2.distanceTransform((~h).astype(np.uint8),cv2.DIST_L2,5);so=~(SL|h);k=so&(D<16)&(BM<1.1*(1-D/16))&(X<cx+4);im[k]=np.clip(im[k]*.4+np.array([226,44,36])*.6,0,255).astype(np.uint8);k=so&(D<4);im[k]=ramp(np.clip(.72-.06*D,0,.99),hx('7a5a28 b0924c dcc480 f4e6b0 fffbe0'),.7)[k];im[h]=(70,18,28);return im,(cx-4,cy),h
SUL,SUP,SUH=_stoulc()
def stomfood(t,t0):
    q=t-t0;im=SUL.copy();lv=236-14*ss(q,0,1.4);A=AC[int(t*9)%12];s=surf(t,lv,1.);d=Y-s[None];k=PL&(d>0);im[k]=(im[k]*.22+A[k]*.78).astype(np.uint8);im[k&(d<2.2)]=(238,255,140);g=ss(q,.5,1.5);r=np.random.default_rng(3)
    for i in range(26):
        a=(q-r.uniform(-.1,1.2))/.5;x1=r.uniform(170,240);y1=lv+r.uniform(2,34)
        if a>0:u=min(1,a);crumb(im,i+int(a*9 if a<1 else 9),lp(140,x1,u**.7),lp(34,y1,u*u)+1.6*math.sin(t*3+i)*(a>1),r.uniform(12,22))
    p=.5+.5*math.sin(t*10);d=np.hypot(X-SUP[0],Y-SUP[1]);R=26+44*g+6*p*g;k=(d<R)&(d>6)&(BM<(.25+.8*g)*(1-d/R)*1.5);im[k]=np.clip(im[k]*.5+np.array([255,80,30])*.62,0,255).astype(np.uint8)
    for i in range(12):   # acid splashes up on the sore
        a=((t*(1.1+.09*(i*5%7))+i*.37)%1)
        if g>.05:bl(im,lp(172+(i*13%44),SUP[0]+4,a),lp(lv,SUP[1]+(i%5-2)*7,a)-(14+(i*7%24))*math.sin(a*math.pi),4.2*g,ACP,(24,50,4))
    return im
