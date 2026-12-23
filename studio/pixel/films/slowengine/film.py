"""The slow engine: a nine-year-old striker, the small gland that sets her speed, and the shout from her brain."""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/slowengine')
from scen import *
import kit
C,DUR=cues('slowengine',dict(score=('and she just',0,-.05),why=('so why',0,-.08),gl=('because of',0,-.08),front=('in the front',0,-.05),thy=('the thyroid',0,-.08),sets=('it sets',0,-.08),whole=('for the whole',0,-.02),eng=('like the',0,-.10),ppl=('and in people',0,-.08),likely=('its more',0,-.05),slow=('slow down',0,-.10),bang=('it doesnt',0,-.08),dry=('her skin',0,-.08),hair=('her hair',0,-.08),con=('shes constipated',0,-.08),all=('and everyone',0,-.08),ans=('thats just',0,-.05),trap=('thats the trap',0,-.05),signs=('the signs',0,-.02),like=('look like',0,-.04),nob=('so nobody',0,-.08),brain=('but her brain',0,-.08),when=('when the',0,-.08),shout=('the brain shouts',0,-.06),meas=('that shout',0,-.08),tsh=('tsh',0,-.05),birth=('at birth',0,-.10),m6=('at 6',0,-.08),y1=('at 1',0,-.08),ev=('then every',0,-.08),even=('even when',0,-.05),low=('and if',0,-.08),tab=('a daily',0,-.06),rep=('replaces',0,-.04),same=('same girl',0,-.08),smile=('same smile',0,-.03),full=('full speed',0,-.05),who=('now whos',0,-.08)),tail=1.0)
c=C;OK=(20,150,138);BAD=(214,40,60);AM=(230,150,30);BL=(50,110,230)
KICK,JOY,STAND,BUST,BOY,BENCH,NECK,BRAIN,THIN,GUT,AGES,SIDEG=[ld(n) for n in('kick','joy','stand','bust','boy','bench','neck','brain','thin','gut','ages','side')];PIT=ld('pit')
PITF=dict(im=PIT['im'][:,::-1],m=PIT['m'][:,::-1])
# ---- one curve for her speed and one for the shout; wheels turn by its integral
_T=np.arange(0,DUR+1,1/60.)
def _kf(K):x,y=zip(*K);return np.interp(_T,x,y)
SPD=_kf([(0,1),(c['slow'],1),(c['bang'],.72),(c['dry'],.55),(c['all'],.30),(c['when'],.24),(c['shout'],.16),(c['tab'],.14),(c['rep']+.1,.18),(c['same']-.1,.92),(c['full'],1),(DUR+1,1)])
SHO=_kf([(0,.28),(c['brain']+.6,.30),(c['when'],.36),(c['shout'],.55),(c['shout']+.75,1),(c['rep']+.2,1),(c['same']-.05,.34),(DUR+1,.28)])
PHI=np.cumsum(SPD**1.15)/60.
at=lambda A,t:float(np.interp(t,_T,A))
def cb(t,i=0):return (2 if (t*.41+i*.3)%1>.94 else (0,1,0,1)[int(t*1.7+i)%4])
kv=lambda t,K,s=(0,0):[a+b for a,b in zip(keys(t,K),(s[0],s[1],0))]
gsc=lambda y,h=268:1.73*(y-HZN)/h            # size of a child standing at ground line y
TK=DUR-.26                                   # the kick; ball needs .56 s to the net (.30 in the next loop)
def goalview(u,t):
    """u: time around the loop point (negative = end of the film, positive = beginning)"""
    im=FRONT.copy();motes(im,t,20);yb=292.;k0=-.26;hit=.30
    # girl
    if u<k0+.16:
        a=cl((u-(k0-1.25))/1.05);y=lp(238,yb,a);f=int((u+9)*13)%12
        if u<k0-.22:q=JOY[int((u+9)*11)%10];sc=gsc(y);im_=q;shd(im,150,y,34*sc,6*sc);pst(im,q,150,y,sc)
        else:i=0 if u<k0-.10 else 1 if u<k0-.02 else 2;sc=gsc(yb);shd(im,150,yb,36*sc,6*sc);pst(im,KICK[i],150,yb,sc)
    else:
        q=u-k0
        if u<.62:sc=gsc(yb);shd(im,150,yb,36*sc,6*sc);pst(im,KICK[3 if q<.45 else 2],150,yb,sc)
        else:
            a=ss(u,.62,2.75);y=lp(yb,376,a**1.4);sc=gsc(y);x=150+10*math.sin(u*2.2);shd(im,x,y,60*sc,9*sc);pst(im,JOY[int(u*11)%10],x,y-3*sc*abs(math.sin(u*17)),sc)
    # ball
    if u<k0:
        a=cl((u-(k0-1.25))/1.05);y=lp(240,yb+3,a);r=max(4,36*gsc(y)*.62);bx=150+22*gsc(y)*2;shd(im,bx,y,r*1.2,r*.4);fball(im,bx,y-r,r,u*9)
    elif u<hit:
        a=(u-k0)/(hit-k0);z=lp(1,.135,a**.9);x=150+22+48*a;y=lp(yb-10,214,a)-60*math.sin(a*math.pi)*.75;r=11*z**-.6;fball(im,x,y,min(36,r),u*16,u*7)
    # keeper dives the other way
    if u<k0+.03:
        i=(0,1,2,1)[int(t*4.2)%4];x=54+12*math.sin(t*3.1);shd(im,x,474,52,8);pst(im,BOY[i],x,476,.74)
    elif u<.75:
        q=(u-k0-.03);a=1-math.exp(-q*4.2);x=54-120*a;y=476-60*math.sin(min(1,q/.62)*math.pi)*.8+18*a;pst(im,BOY[0],x,y,.74,72*a,anchor=(BOY[0]['m'].shape[1]/2,BOY[0]['m'].shape[0]*.62)) if q<.62 else None
    if u>=hit:
        q=u-hit
        if q<.45:x,y=lp(220,214,q/.45),lp(214,226,ss(q,.1,.45))
        else:b=q-.45;y=226+520*b*b;x=214-30*b
        if y>470:y=470-abs(math.sin((q-1.15)*7))*26*math.exp(-(q-1.15)*2.4);x=lp(188,150,ss(q,1.1,2.2))
        fball(im,x,y,36 if q<.9 else 32,3+q*3,2)
    posts(im);net(im,t,[(hit,222,214,34)] if u>=hit else [(-3.,150,250,1)]);return im
def bust(t,i,bg=None,dy=0,s=0):
    im=side(330+t*6+s) if bg is None else bg;im=im.copy() if bg is not None else im;q=BUST[i];onim(im,q,0,dy+.8*math.sin(t*3));motes(im,t,16);return im
PITX,PITY=150,300
def _tall():
    """brain above, neck far below, one deep background"""
    h=1120;y,x=np.mgrid[0:h,0:W].astype(float);v=.24+.08*noise(h,W,24,31)+.05*noise(h,W,1.1,3)+.30*np.exp(-((x-150)/110)**2-((y-300)/150)**2)+.30*np.exp(-((x-150)/90)**2-((y-880)/170)**2);im=ramp(np.clip(v,0,.99),hx('0a0a22 14123a 221c56 3a2a72 5a3c8c 8458a4'),.95).astype(np.uint8)
    q=BRAIN['near'];z=cv2.resize(q['im'],None,fx=1.9,fy=1.9,interpolation=0);m=cv2.resize(q['m'].astype(np.uint8),None,fx=1.9,fy=1.9,interpolation=0)>0;px,py=(BRAIN['pt2'][0]-q['o'][0])*1.9,(BRAIN['pt2'][1]-q['o'][1])*1.9;X0,Y0=int(150-px),int(178-py)
    ya,xa=max(0,-Y0),max(0,-X0);a=z[ya:,xa:][:h,:W-max(0,X0)];b=m[ya:,xa:][:h,:W-max(0,X0)];y0,x0=max(0,Y0),max(0,X0);sh=(np.array([.70,.60,.92])*a).astype(np.uint8);yy=np.arange(a.shape[0])[:,None]+y0;d=b&(BT[:a.shape[0],:a.shape[1]]<np.clip((330-yy)/60,0,1));im[y0:y0+a.shape[0],x0:x0+a.shape[1]][d]=sh[d]
    a=NK;return im
TALL=cache('tall',_tall);PST=(PITX,250)        # pituitary centre on the tall canvas
_VP=bez([(120,300),(80,420),(210,560),(150,700),(150,790)],40)
def viewT(im,cx,cy,z):
    h_,w_=im.shape[:2];w,h=VW/z,VH/z;cx=cl(cx,w/2,w_-w/2);cy=cl(cy,h/2,h_-h/2);A=np.array([[1/z,0,cx-w/2],[0,1/z,cy-h/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+w/2)*z),int((y-cy+h/2)*z)))
def tall(t,sh,sp):
    """pituitary sends messengers down to the gland; sh 0..1 how loud"""
    im=TALL.copy();k=1+(.05*sh)*max(0,math.sin(t*21));q=t-c['shout'];loud=q>0
    # vessel between them
    P=_VP.astype(np.int32)
    for w,cc in((30,(30,10,36)),(26,(110,26,50)),(20,(62,12,36))):cv2.polylines(im,[P],False,cc,w)
    # neck below: gland pasted at its own size
    s=np.where((THM&(FN>(sp*1.12-.06)))[...,None],NK['c']['im'],NK['w']['im']);blit(im,s,NKM,150,880)
    if loud:
        for i in range(4):
            u=(q*1.5+i/4)%1
            if q*1.5<i/4:continue
            R=30+210*u;a=np.arange(20,161,4);p=np.array([(PST[0]+R*math.cos(math.radians(b)),PST[1]+30+R*.95*math.sin(math.radians(b))) for b in a]).astype(np.int32);cv2.polylines(im,[p],False,(20,30,110),7);cv2.polylines(im,[p],False,(132,190,255) if u<.6 else (80,120,220),4)
    r=np.random.default_rng(12);n=70;D=np.interp(t,[c['when'],c['shout'],c['shout']+.35],[.10,.18,1.])
    for i in range(n):
        a,b,e=r.uniform(size=3)
        if i/n>=D:continue
        u=(t*(.42+.25*b)+a)%1;x,y=_VP[int(u*39)];x+=(b-.5)*15+(e-.5)*(60 if loud else 0)*math.sin(u*3.14);
        if u>.80:w=(u-.8)/.2;x=lp(x,150+(e-.5)*150,w);y=lp(y,900+(b-.5)*70,w)
        ball(im,x,y,6 if loud else 5,BLM,(6,14,60))
    pst(im,PITF,PST[0],PST[1],.95*k,anchor=(150,130),shade=9);return im
def brainhead(t,k):
    im=ramp(np.clip(.28+.08*n5+.05*n1+.30*np.exp(-((X_-130)/110)**2-((Y_-210)/130)**2),0,.99),hx('0a0a22 14123a 221c56 3a2a72 5a3c8c 8458a4'),.95).astype(np.uint8);motes(im,t,20,(150,190,255));g,b=BRAIN['g'],BRAIN['b'];r=BRAIN['real'];onim(im,g)
    if k<1:q=dict(r,m=r['m']&(BT[:r['m'].shape[0],:r['m'].shape[1]]>k));onim(im,q)
    else:
        onim(im,b);x,y=BRAIN['pt'];x,y=int(x),int(y+5);ball(im,x,y,5,BLM,(6,14,60));u=(t*1.8)%1;cv2.circle(im,(x,y),int(7+26*u),(150,205,255) if u<.6 else (70,110,220),2)
    return im
BGB=cache('bench',lambda:np.clip(side(560).astype(float)*np.array([.92,.88,1.0]),0,255).astype(np.uint8))
def bench(t,who,dim=0.):
    im=BGB.copy();q=BENCH['grp'][int(t*1.6)%2] if who else BENCH['solo'][3 if (t*.5)%1>.9 else (0,1,0,2)[int(t*1.6)%4]];x,y=q['o'];h,w=q['m'].shape;shd(im,150,(y+h-8),150,18,.55);onim(im,q);motes(im,t,18)
    if dim:im=np.clip(im*(1-dim*np.array([.62,.55,.28])),0,255).astype(np.uint8)
    return im
GP_=np.array([(112,275),(104,240),(104,205),(110,165),(114,145),(128,136),(140,158),(156,160),(180,142),(204,124),(211,150),(210,185),(209,222),(206,256),(190,284),(172,272),(158,286),(150,300)],float)
def _snap():
    q=GUT['c'];m=np.zeros((H,W),np.uint8);x,y=q['o'];h,w=q['m'].shape;m[y:y+h,x:x+w]=q['m'];d=cv2.distanceTransform(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((5,5))),cv2.DIST_L2,5);o=[]
    for a in np.linspace(0,len(GP_)-1.001,60):
        i=int(a);p=GP_[i]+(GP_[i+1]-GP_[i])*(a-i);r=np.hypot(X_-p[0],Y_-p[1]);s=np.where(r<24,d-.12*r,-9);j=np.unravel_index(s.argmax(),s.shape);o.append((j[1],j[0],d[j]))
    from scipy.ndimage import gaussian_filter1d;return gaussian_filter1d(np.array(o,float),1.3,axis=0)
GS=_snap()
def gut(t,k):
    im=ramp(np.clip(.30+.08*n5+.05*n1+.25*np.exp(-((X_-150)/110)**2-((Y_-240)/170)**2),0,.99),hx('1a0a26 2c1238 481c4a 70305c a04c68 cc7a74'),.95).astype(np.uint8);onim(im,GUT['g']);q=GUT['c'];g=TL<.55*np.exp(-np.hypot(X_-158,Y_-215)/70.);im[g]=np.clip(im[g]*.5+np.array([255,160,110])*.45,0,255);onim(im,q)
    n=15
    for i in range(n):
        if i/n>k:continue
        u=.995-i*.043+.004*math.sin(t*2+i);p=GS[int(cl(u)*59)];kit._b(im,p[0],p[1],min(6.6,max(4,p[2]*.72))+.5*math.sin(i*2),hx('3a1c0c 6a3a18 9a6028 c88c40 e8bc74'),(40,16,10))
    return im
def hair(t,k):
    im=side(620);q=THIN[min(3,int(k*3.99))];onim(im,q);r=np.random.default_rng(8)
    for i in range(26):
        if i/26>k*1.2:continue
        a=(t*r.uniform(.35,.6)+r.uniform())%1;x=196+r.uniform(-16,18)+16*math.sin(a*5+i);y=170+330*a;L=r.uniform(16,34);p=bez([(x,y),(x+10*math.sin(i+a*4),y+L*.4),(x-9*math.cos(i+a*3),y+L*.7),(x+6*math.sin(i*2),y+L)],8).astype(np.int32);cv2.polylines(im,[p],False,(20,8,12),2);cv2.polylines(im,[p],False,(150,92,66),1)
    motes(im,t,16);return im
def disc(v,x,y,r,src,sx,sy,z):
    n=2*r;A=np.float32([[z,0,r-sx*z],[0,z,r-sy*z]]);a=cv2.warpAffine(src,A,(n,n),flags=cv2.INTER_AREA);Yy,Xx=np.mgrid[0:n,0:n]-r+.5;m=np.hypot(Xx,Yy)<r-2;blit(v,np.zeros((n+6,n+6,3),np.uint8)+np.uint8([20,12,30]),np.hypot(*(np.mgrid[0:n+6,0:n+6]-r-2.5))<r+1,x,y);blit(v,a,m,x,y)
_IC=None
def icons():
    global _IC
    if _IC is None:_IC=[(skin(1.,.95),150,300,.55),(hair(2.,1.),180,215,.62),(gut(2.,1.),156,215,.44)]
    return _IC
NMS=('DRY SKIN','THIN HAIR','CONSTIPATED')
def sheetc(v,x,y,head,col,al=1.):
    w,h=226,262;x,y=int(x),int(y);x0,x1,y0,y1=max(0,x),min(VW,x+w),max(0,y),min(VH,y+h)
    if x1<=x0:return
    v[y0+4:min(VH,y1+4),min(VW,x0+4):min(VW,x1+4)]=(v[y0+4:min(VH,y1+4),min(VW,x0+4):min(VW,x1+4)]*.5).astype(np.uint8);v[max(0,y0-2):y1+2,max(0,x0-2):min(VW,x1+2)]=(18,14,28);v[y0:y1,x0:x1]=CREAM[y0:y1,x0:x1];v[y0:y0+34,x0:x1]=col
    txt(v,(x+w//2,y+18),head,VT(32),(255,250,238),'mm')
    for i,(s,a,b,z) in enumerate(icons()):disc(v,x+36,y+72+i*72,29,s,a,b,z);txt(v,(x+70,y+72+i*72),NMS[i],VT(32),(32,22,40),'lm')
def compare(t):
    a=c['signs'];q=ss(t,c['like']-.05,c['like']+1.0);im=bench(t,0,.55);v,_=view(im,150,260,1.2);e=ss(t,a,a+.25)
    x1=lp(lp(-240,-76,e),22,q);x2=lp(lp(290,120,e),22,q);y1=lp(44,64,q);y2=lp(84,64,q);sheetc(v,x2,y2,'EXPECTED',(214,96,60));k=q>.97
    if k and int((t-c['like']-1.0)*5)%2 and t<c['like']+1.7:sheetc(v,x1,y1,'EXPECTED',(214,96,60))
    else:sheetc(v,x1,y1,'SLOW THYROID',(24,120,128))
    return v
# ---- calendar strip
CARDW=236
def _strip():
    L=CARDW*4+80;im=np.zeros((H,L,3),np.uint8);y,x=np.mgrid[0:H,0:L].astype(float);v=.42+.06*noise(H,L,20,5)+.05*noise(H,L,1.1,6)+.05*(np.floor((x+y)/26)%2);im[:]=ramp(np.clip(v,0,.99),hx('0c3a44 125260 1c6c78 2e8a90 50a8a4 86c8b8'),.8);C_=[((255,226,170),(196,70,92)),((190,232,214),(20,130,120)),((214,196,246),(110,70,170)),((250,190,120),(224,120,24))]
    for i in range(4):
        x0=40+i*CARDW+12;w=CARDW-24;y0,h=96,286;im[y0+7:y0+h+7,x0+6:x0+w+6]=(im[y0+7:y0+h+7,x0+6:x0+w+6]*.5).astype(np.uint8);im[y0-3:y0+h+3,x0-3:x0+w+3]=(18,14,28);im[y0:y0+h,x0:x0+w]=CREAM[0:h,0:w];im[y0:y0+50,x0:x0+w]=C_[i][1];im[y0+44:y0+50,x0:x0+w]=(np.array(C_[i][1])*.7).astype(int)
        for a in(40,w-40):im[y0-12:y0+12,x0+a-3:x0+a+3]=(40,34,52);im[y0-11:y0+11,x0+a-1:x0+a+1]=(190,190,204)
        a0,b0=y0+58,x0+8;ph=im[a0:y0+h-8,b0:x0+w-8];hh,ww=ph.shape[:2];yy,xx=np.mgrid[0:hh,0:ww];ph[:]=ramp(np.clip(.35+.3*(1-yy/hh)+.2*np.exp(-((xx-ww/2)**2+(yy-90)**2)/5000.),0,.99),np.stack([np.array(C_[i][0])*k for k in(.45,.6,.75,.88,1.)]).astype(np.uint8),.9);q=AGES[i];cv=np.zeros((H,W,3),np.uint8);mm=np.zeros((H,W),bool);ox,oy=q['o'];hq,wq=q['m'].shape;cv[oy:oy+hq,ox:ox+wq]=q['im'];mm[oy:oy+hq,ox:ox+wq]=q['m'];z=(1.12,1.12,1.12,1.02)[i];A=np.float32([[z,0,ww/2-150*z],[0,z,96-(226 if i<3 else 216)*z]]);a=cv2.warpAffine(cv,A,(ww,hh),flags=0);b=cv2.warpAffine(mm.astype(np.uint8),A,(ww,hh),flags=0)>0;ph[b]=a[b]
    return im
STRIP=cache('strip',_strip)
SMT=tube(118,38,.7,0,0.,None)
def calendar(t):
    im=STRIP.copy();ts=[c['birth'],c['m6'],c['y1'],c['ev']];nm=('BIRTH','6 MONTHS','1 YEAR','EVERY YEAR')
    for i in range(4):
        x0=40+i*CARDW+CARDW//2;q=t-ts[i];txt(im,(x0,96+24),nm[i],VT(48) if i<3 else VT(48),(255,250,238),'mm')
        if q>.12:
            y=lp(60,372,ss(q,.12,.30));pst(im,SMT,x0+78,y,1.,8*math.exp(-max(0,q-.3)*5)*math.sin(q*30),shade=4)
            if q>.34:
                P=[(x0-86,352),(x0-76,364),(x0-54,336)]
                for th,co in((11,(6,40,30)),(6,(50,214,130))):cv2.polylines(im,[np.array(P)],False,co,th)
    if t>c['ev']+.1:          # pages keep turning on the last card
        x0=40+3*CARDW+12;w=CARDW-24;u=((t-c['ev'])*2.6)%1;h=int(48*(1-u));k=max(2,h);im[98:98+k,x0:x0+w]=(np.clip(np.array([250,170,80])*(1-.3*u),0,255)).astype(int);im[98+k:98+k+2,x0:x0+w]=(120,50,10)
        if u<.5:txt(im,(x0+w//2,120-int(10*u)),nm[3],VT(48),(255,250,238),'mm')
    cx=float(np.interp(t,[ts[0],ts[1]-.08,ts[1]+.20,ts[2]-.08,ts[2]+.20,ts[3]-.08,ts[3]+.20,99],[40+CARDW*.5+k*CARDW for k in(0,0,1,1,2,2,3,3)]));return viewT(im,cx,246+3*math.sin(t*2),1.12)
PILL=None
def pill(R=40):
    global PILL
    if PILL is None:
        n=2*R+12;Y,X=np.mgrid[0:n,0:n].astype(float);x,y=(X-n/2),(Y-n/2)/.62;d=np.hypot(x,y+0)/R;y2=(Y-n/2-13)/.62;m=(d<1)|((np.hypot(x,y2)/R)<1)|((np.abs(x)<R)&(Y>n/2)&(Y<n/2+13));v=np.where(d<1,.80-.003*(x+y)+.14*(np.abs(d-.86)<.07)-.10*(np.abs(d-.76)<.05)-.22*(np.abs(x)<1.6)*(d<.8),.46-.004*x);im=ramp(np.clip(v,0,.99),hx('6a5a78 9a8aa4 c4b8c8 e4dce0 f8f4ee ffffff'),.6).astype(np.uint8);e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(30,18,44);PILL=dict(im=im,m=m)
    return PILL
def runner(t,ball_=True,sp=1.,z=1.05):
    s=t*210*sp;im=side(s+200);y=388;shd(im,146,y,64,9);f=int(t*15*sp)%12;pst(im,SIDEG[f],146,y,z,anchor=(150-SIDEG[f]['o'][0],SIDEG[f]['m'].shape[0]))
    if ball_:b=218+13*math.sin(t*5.2);u=abs(math.sin(t*7.8));shd(im,b,y+4,18,5);fball(im,b,y-14-7*u,17,-t*11)
    r=np.random.default_rng(2)
    for i in range(9):
        x=int((r.uniform(0,340)-t*330)%340-30);yy=int(r.uniform(300,470));im[yy:yy+2,max(0,x):max(0,x+int(r.uniform(12,34)))]=(250,240,190)
    for i in range(7):u=(t*2.4+i/7)%1;x,yy=100-60*u,y-3-14*u*(1-u)*2;m=np.hypot(X_-x,Y_-yy)<2+3*u;im[m&(TL<.6)]=(150,200,110)
    motes(im,t,16);return im
def frame(t):
    t=float(t);e=c;sp=at(SPD,t);sh=at(SHO,t);ph=at(PHI,t)
    if t<e['why']:
        im=goalview(t,t);v,p=view(im,*kv(t,[(0,(150,246,1.12)),(.55,(152,244,1.14)),(e['score']-.2,(150,262,1.14)),(e['why'],(150,244,1.17))],shake(t-.30,9)));LB(v,t,.35,e['score']-.04,"SHE'S NINE",'',None,OK);LB(v,t,e['score'],e['why']-.04,'SHE JUST SCORED','A GOAL',None,OK)
    elif t<e['gl']:
        a=e['why'];q=t-a;i=(3,4,3,5)[int(q*2.3)%4] if q<.95 else cb(t);im=bust(t,i);k=1-math.exp(-max(0,q-.62)*7);T=tube(300,80,.70,0,t,None);pst(im,T,lp(380,228,k),440,1.,-9+4*math.sin(t*3),shade=8) if q>.62 else 0
        v,p=view(im,*kv(t,[(a,(150,236,1.34)),(a+.9,(154,238,1.40)),(e['gl'],(162,250,1.20))]));LB(v,t,a+.02,a+1.12,'SO WHY DOES SHE','NEED',None,BAD,30);LB(v,t,a+1.14,e['gl']-.04,'A BLOOD TEST','EVERY YEAR?',None,BAD,30)
    elif t<e['thy']:
        a=e['gl'];f=e['front'];im=side(330+t*6);r=NECK['real'];k=ss(t,a+.45,a+.95)
        if k>0:onim(im,NECK['g'])
        if k<1:onim(im,dict(r,m=r['m']&(BT[:r['m'].shape[0],:r['m'].shape[1]]>k)))
        gx,gy=150,296
        if k>.3:
            w=TL<.75*np.exp(-np.hypot(X_-gx,Y_-gy)/40.)*(.7+.3*math.sin(t*9));im[w]=np.clip(im[w]*.5+np.array([255,170,70])*.5,0,255);q=SM['w'];m=q['m']&(BT[:H,:W]<(k-.3)/.7);m&=np.hypot(X_-150,Y_-SM['pt']['I'][1]+8)<54;s=.72;pst(im,dict(im=q['im'],m=m),gx,gy,s,anchor=SM['pt']['I']);u=(t*1.5)%1;cv2.circle(im,(gx,gy-6),int(42+26*u),(255,226,130) if u<.6 else (200,120,60),2)
        v,p=view(im,*kv(t,[(a,(150,214,1.14)),(f,(150,250,1.45)),(e['thy'],(150,286,1.95))]));LB(v,t,a+.05,f-.03,'A SMALL GLAND','',None,AM);LB(v,t,f,e['thy']-.03,'IN THE FRONT','OF HER NECK',None,AM)
    elif t<e['sets']:
        a=e['thy'];im=gland(t,ph,1.,1.);v,p=view(im,*kv(t,[(a,(150,290,1.9)),(e['sets'],(150,262,1.3))]));LB(v,t,a+.02,e['sets']-.03,'THE THYROID','',p(150,296),AM)
    elif t<e['eng']:
        a=e['sets'];w_=e['whole'];im=wheels(t,ph,1.,1.);v,p=view(im,*kv(t,[(a,(150,130,1.7)),(w_,(150,210,1.5)),(e['eng'],(150,262,1.12))]));hud(v,t,a+.05,99,sp);LB(v,t,a+.02,w_-.03,'IT SETS','THE SPEED',None,AM);LB(v,t,w_,e['eng']-.03,'OF THE WHOLE','BODY',None,AM)
    elif t<e['ppl']:
        a=e['eng'];im=engine(t,ph,1.);v,p=view(im,*kv(t,[(a,(150,300,1.45)),(e['ppl'],(150,284,1.16))],(0,.8*math.sin(t*40))));hud(v,t,0,99,sp);LB(v,t,a+.02,e['ppl']-.03,'LIKE AN ENGINE','TICKING OVER',None,AM)
    elif t<e['bang']:
        a=e['ppl'];l=e['likely']
        if t<l:
            im=bust(t,cb(t,1));k=TL<.8*np.exp(-np.hypot(X_-150,Y_-226)/17.)*(.7+.3*math.sin(t*9));im[k]=np.clip(im[k]*.5+np.array([255,170,60])*.5,0,255);v,p=view(im,*kv(t,[(a,(150,236,1.25)),(l,(150,230,1.42))]))
            LB(v,t,a+.02,l-.03,'WITH','DOWN SYNDROME',None,AM)
        else:im=gland(t,ph,sp if t>e['slow'] else 1.,float(np.interp(t,[l,e['bang']],[1.,.55])));v,p=view(im,*kv(t,[(l,(150,270,1.2)),(e['bang'],(150,284,1.5))]));LB(v,t,l+.02,e['bang']-.03,'MORE LIKELY','TO SLOW DOWN',p(105,300),BL)
        hud(v,t,0,99,sp)
    elif t<e['dry']:
        a=e['bang'];im=engine(t,ph,sp*.8);v,p=view(im,*kv(t,[(a,(150,284,1.16)),(e['dry'],(140,300,1.40))]));hud(v,t,0,99,sp);LB(v,t,a+.02,e['dry']-.03,'IT HAPPENS','WITH NO BANG',None,BL)
    elif t<e['hair']:
        a=e['dry'];im=skin(t,ss(t,a-.1,e['hair']-.15));v,p=view(im,*kv(t,[(a,(150,230,1.12)),(e['hair'],(150,290,1.42))]));hud(v,t,0,99,sp);LB(v,t,a+.02,e['hair']-.03,'DRY SKIN','',None,BL)
    elif t<e['con']:
        a=e['hair'];im=hair(t,ss(t,a+.05,e['con']-.2));v,p=view(im,*kv(t,[(a,(150,220,1.16)),(e['con'],(176,222,1.55))]));hud(v,t,0,99,sp);LB(v,t,a+.02,e['con']-.03,'THIN HAIR','',None,BL)
    elif t<e['all']:
        a=e['con'];im=gut(t,.25+.75*ss(t,a,e['all']-.2));v,p=view(im,*kv(t,[(a,(150,230,1.14)),(e['all'],(156,226,1.62))]));hud(v,t,0,99,sp);LB(v,t,a+.02,e['all']-.03,'CONSTIPATED','',None,BL)
    elif t<e['signs']:
        a=e['all'];b=e['ans'];x=e['trap'];im=bench(t,1);v,p=view(im,*kv(t,[(a,(150,240,1.17)),(b,(150,232,1.11)),(e['signs'],(150,246,1.16))],shake(t-x-.1,4)))
        LB(v,t,a+.02,b-.03,'EVERYONE SAYS','THE SAME',None,AM)
        if t>b:B=card(v,t-b,"IT'S JUST PART OF",'DOWN SYNDROME',330);cross(v,t-x-.05,*B)
        LB(v,t,x+.05,e['signs']-.03,"THAT'S THE TRAP",'',None,BAD,26)
        if t>x and int(t*6)%2:edge(v,(214,40,60))
    elif t<e['nob']:
        v=compare(t);LB(v,t,e['signs']+.02,e['like']-.03,'THE SIGNS','',None,BAD);LB(v,t,e['like'],e['nob']-.03,'LOOK LIKE WHAT','PEOPLE EXPECT',None,BAD)
    elif t<e['brain']:
        a=e['nob'];im=bench(t,0,lp(.15,.5,ss(t,a,e['brain'])));v,p=view(im,*kv(t,[(a,(150,270,1.14)),(e['brain'],(146,250,1.5))]));LB(v,t,a+.02,e['brain']-.03,'SO NOBODY ASKS','',None,BAD)
    elif t<e['when']:
        a=e['brain'];im=brainhead(t,ss(t,a+.02,a+.35)*1.01);x,y=BRAIN['pt'];v,p=view(im,*kv(t,[(a,(150,230,1.14)),(a+.45,(145,226,1.3)),(e['when'],(x,y+4,2.6))]));LB(v,t,a+.02,e['when']-.03,'HER BRAIN','HAS NOTICED',p(x,y+5) if t<a+.95 else None,BL)
    elif t<e['meas']:
        a=e['when'];s=e['shout'];im=tall(t,ss(t,s,s+.2),sp);K=[(a,(150,880,1.28)),(a+.75,(150,880,1.40)),(s-.02,(150,262,1.30)),(s+.38,(150,290,1.34)),(e['meas'],(150,905,1.24))];v,p=viewT(im,*[q+d for q,d in zip(keys(t,K),(*shake((t-s)%.22 if s<t<s+.7 else -1,3),0))]);hud(v,t,a+.05,99,sp,sh,'SHOUT');LB(v,t,a+.02,s-.03,"GLAND CAN'T",'KEEP UP',None,BL);LB(v,t,s,e['meas']-.03,'THE BRAIN','SHOUTS AT IT',None,BAD)
    elif t<e['birth']:
        a=e['meas'];b=e['tsh'];im=ramp(np.clip(.30+.08*n5+.05*n1+.32*np.exp(-((X_-150)/80)**2-((Y_-250)/150)**2),0,.99),hx('0a0a22 14123a 221c56 3a2a72 5a3c8c 8458a4'),.95).astype(np.uint8);motes(im,t,18,(150,190,255));r=np.random.default_rng(5);f=ss(t,a,a+1.3)
        T=tube(330,112,lp(.45,.74,f),lp(4,30,f),t,'TSH' if t>b else '?');pst(im,T,150,452,1.,1.6*math.sin(t*2.4),shade=9)
        for i in range(16):
            u=(t*1.25+r.uniform())%1;x=150+r.uniform(-34,34)
            if u<.8 and t<e['birth']-.2:ball(im,x,lp(-20,120,u),6,BLM,(6,14,60))
        im[104:140][T['m'][2:38].repeat(1,0)[:, :].shape[0]*0:]=im[104:140]
        v,p=view(im,*kv(t,[(a,(150,240,1.13)),(b-.05,(150,250,1.18)),(b+.16,(150,300,1.55)),(e['birth'],(150,300,1.60))]));hud(v,t,0,99,sp,sh,'SHOUT' if t<b else 'TSH')
        LB(v,t,a+.02,b-.03,'THAT SHOUT IS','WHAT WE MEASURE',None,BL);LB(v,t,b+.02,e['birth']-.03,'TSH','',None,BL)
    elif t<e['even']:
        v,p=calendar(t);LB(v,t,e['birth'],e['ev']-.03,'TEST HER TSH','',None,OK,28);LB(v,t,e['ev'],e['even']-.03,'THEN EVERY YEAR','',None,OK,28)
    elif t<e['low']:
        a=e['even'];im=runner(t);v,p=view(im,*kv(t,[(a,(150,290,1.13)),(e['low'],(150,286,1.18))]));LB(v,t,a+.02,e['low']-.03,'EVEN WHEN','SHE LOOKS WELL',None,OK)
    elif t<e['same']:
        a=e['low'];b=e['tab'];r_=e['rep'];im=wheels(t,ph,sp,float(np.interp(t,[a,b+.5,r_,r_+.6],[.10,.10,.2,1.])));q=t-b
        if q>-.02 and t<r_+.55:
            y=lp(-60,88,ss(q,0,.24));k=ss(t,b+.45,r_+.5);pst(im,pill(),120,y+4*math.sin(t*4),1.25*(1-.75*k),12*math.sin(t*2),anchor=(46,46),shade=7)
            r=np.random.default_rng(3)
            for i in range(int(46*k)):u=((t-b-.45)*1.1+i/46.)%1;th=r.uniform(-.5,.5);ball(im,120+240*u,78+th*50*min(1,u*3)+4*math.sin(u*9+i),5,GLD,(70,28,4))
        v,p=view(im,*kv(t,[(a,(150,250,1.14)),(b-.1,(150,240,1.2)),(b+.25,(140,150,1.62)),(r_,(150,160,1.5)),(e['same'],(150,262,1.14))],shake(q-.2,4)));hud(v,t,a+.05,99,sp,sh);LB(v,t,a+.02,b-.03,"IF IT'S SLOW",'',None,BL);LB(v,t,b,r_-.02,'A DAILY TABLET','',None,OK);LB(v,t,r_,e['same']-.03,'REPLACES',"WHAT'S MISSING",None,OK)
    elif t<e['full']:
        a=e['same'];s=e['smile'];im=bust(t,3 if t>s and (t*2.2)%2<1 else 4 if t>s else cb(t,2));v,p=view(im,*kv(t,[(a,(150,236,1.25)),(s,(150,220,1.5)),(e['full'],(150,218,1.72))]));hud(v,t,0,99,sp,sh);LB(v,t,a+.02,s-.03,'SAME GIRL','',None,OK);LB(v,t,s,e['full']-.03,'SAME SMILE','',None,OK)
    elif t<e['who']:
        a=e['full'];im=runner(t,True,1.35,.86);v,p=view(im,*kv(t,[(a,(150,286,1.20)),(e['who'],(156,288,1.12))]));hud(v,t,0,99,sp,sh);LB(v,t,a+.02,e['who']-.02,'FULL SPEED','',None,OK)
    else:
        a=e['who'];im=goalview(t-DUR,t);v,p=view(im,*kv(t,[(a,(118,300,1.24)),(DUR-.35,(150,250,1.13)),(DUR,(150,246,1.12))]));LB(v,t,a+.02,DUR-.24,"NOW, WHO'S",'IN GOAL?',None,OK,30)
    return cuts(v,t,C,['why','gl','thy','sets','eng','ppl','likely','bang','dry','hair','con','all','signs','nob','brain','when','meas','birth','even','low','same','full','who'])
if __name__=='__main__':main('slowengine',frame,DUR,sys.argv)
