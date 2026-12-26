"""Not a drop on the sheet, and her pressure is falling: the placenta has come loose like a tile and the blood is trapped behind it."""
import sys;sys.path[:0]=['/home/claude/px/vid/loosetile','/home/claude/px']
from scen import *
C,DUR=cues('loosetile',dict(why=('so why',0,-.05),she=('shes 34',0,-.05),hour=('an hour',0,-.05),hurt=('her belly',0,-.05),let=('it hasnt',0,-.05),go=('go to',0,-.06),plac=('the placenta',0,-.05),like=('like a',0,-.05),now=('now one',0,-.05),ves=('a vessel',0,-.05),tears=('tears',0,0.),push=('blood pushes',0,-.05),lifts=('that lifts',0,-.04),so=('so it',0,-.04),edges=('but the',0,-.05),noway=('the blood',0,-.05),hand=('put a',0,-.05),soft=('the womb should',0,-.04),wood=('this one',0,-.04),lw=('wood',0,0.),baby=('and the',0,-.05),every=('every piece',0,-.04),lose=('is a piece',0,-.05),scan=('the scan',0,-.05),miss=('it can',0,-.04),call=('its called',0,-.05),treat=('so treat',0,-.05),drips=('drips',0,-.10),blood=('blood the',0,-.05),team=('the whole',0,-.05),iff=('if she',0,-.05),cs=('a caesarean',0,-.10),now2=('now a',0,-.02),hard=('a hard',0,-.05),means=('means',0,-.05),away=('straight',0,-.03),even=('even when',0,-.06),clean=('sheet is',0,0.)),tail=1.0)
c=C;LOOP=DUR-.30
def kf(K):
    T_=[a for a,_ in K];V_=[b for _,b in K]
    def f(t):
        i=int(np.clip(np.searchsorted(T_,t)-1,0,len(K)-2));u=cl((t-T_[i])/max(T_[i+1]-T_[i],1e-3));u=u*u*(3-2*u);return float(lp(V_[i],V_[i+1],u))
    return f
# ------------------------------------------------ the score
PST=[(-9,8),(.62,7),(1.02,6),(1.42,5),(c['why']+.55,4),(c['why']+1.15,3),(c['hour'],8),(c['push']+.7,7),(c['lifts']+.6,6),(c['so']+.35,5),(c['so']+.9,4),(c['noway']+.7,3),(c['wood']+.9,2),(c['blood']+.35,3),(c['team']+.3,4),(c['iff']+.35,3),(c['iff']+.75,2),(c['even']-.2,8)]
HST=[(-9,0),(c['push']+.15,1),(c['push']+.65,2),(c['push']+1.1,3),(c['lifts']+.5,4),(c['so']+.4,5),(c['so']+.95,6),(c['noway']+.6,7),(c['wood']+.9,8)]
BST=[(-9,8),(c['every']+.18,7),(c['every']+.55,6),(c['every']+.92,5),(c['every']+1.2,4),(c['lose']+.35,3),(c['iff']+.55,2)]
stp=lambda S,t:[b for a,b in S if a<=t][-1]
loss=lambda S:[(b,a) for (_,p),(a,b) in zip(S,S[1:]) if b<p]
PL_,BL_=loss(PST),loss(BST)
def hud(v,t,right=None):
    n=stp(PST,t);plate(v,HX,HY,'PRESSURE',n,'g' if n>5 else 'a' if n>3 else 'r')
    if right=='h':plate(v,VW-132,HY,'HIDDEN',stp(HST,t),'b')
    if right=='b':plate(v,VW-132,HY,"BABY'S O2" if 0 else 'BABY',stp(BST,t),'o');fallers(v,t,BL_,VW-132,HY,'o')
    fallers(v,t,PL_,HX,HY,'a' if n>3 else 'r')
Lk=kf([(-9,0),(c['now']+.25,0),(c['now']+1.05,13),(c['push'],15),(c['push']+1.6,32),(c['lifts'],32),(c['lifts']+.9,42),(c['so'],42),(c['so']+1.1,52),(c['edges'],52),(c['noway'],55),(c['baby'],56),(c['every'],30),(c['lose']+.6,64),(99,64)])
# ------------------------------------------------ people
def hookf(k):
    i=int(round(cl(k)*(len(HOOK)-1)));return HOOK[i]
def hook(t):
    k=ss(t,.10,1.05);im=hookf(k)['im'].copy();z=ss(t,.0,1.7);v,p=view(im,lp(150,146,z),lp(262,236,z),lp(1.12,1.24,z));hud(v,t)
    LB(v,t,-.12,c['why']-.02,'NOT ONE DROP','OF BLOOD',None,BLU);return v
def _fbg():
    a=cv2.resize(_c0:=HOOK[0]['im'][0:150,150:300],(38,66),interpolation=cv2.INTER_AREA);a=cv2.resize(a,(W,H),interpolation=0);return u8(TL(70,.42+.2*np.exp(-(((X-60)/110)**2+((Y-80)/140)**2)),10,30)*np.array([.80,.84,.98]))
FBG=_fbg()
def bust(i,x,y,s=1.,rot=0.):im=FBG.copy();put(im,FACE['L'][i],FACE['m'],x,y,s,rot);return im
def why(t):
    q=t-c['why'];i=2 if .72<q<.84 else (0 if q<.6 else 1);im=bust(i,152+1.5*math.sin(t*2.3),304+1.5*math.sin(t*2));v,p=view(im,150,lp(266,258,ss(q,0,1.8)),1.12+.10*ss(q,0,1.9));hud(v,t);LB(v,t,c['why']+.03,c['she']-.02,'SO WHY IS HER','PRESSURE FALLING?',None,RED,378);return v
def standim(t,i,wood=0.,ring_=0.):
    im=KIT.copy();o=STA[i];b=1.2*math.sin(t*1.8);e=(((X-138)/64)**2+((Y-494)/9)**2<1)&(BB<.6);im[e]=u8(im[e]*.5);a=o['im']
    if wood>0:a=a.copy();k=o['wr']<wood;a[k]=o['wd'][k]
    put(im,a,o['m'],140,266+b);return im
def she(t):
    q=t-c['she'];im=standim(t,1 if .62<q<.74 else 0);clock(im,262,128,9,0);z=ss(q,0,1.5);v,p=view(im,lp(146,132,z),lp(264,232,z),lp(1.12,1.36,z));LB(v,t,c['she']+.03,c['hour']-.02,'34 WEEKS','PREGNANT',None,GRN);return v
def hour(t):
    q=t-c['hour'];g=ss(t,c['hurt'],c['hurt']+.35);i=0 if t<c['hurt']+.10 else (2 if t<c['hurt']+.62 else 3);im=standim(t,i);m=lp(60,0,ss(q,.05,.75));clock(im,int(lp(232,262,g)),int(lp(150,128,g)),8 if m<60 else 9,m%60,int(lp(40,26,g)))
    if t>c['hurt']+.1:
        x,y=STA[i]['pt'][0];x+=-10;y+=6
        for j in range(3):
            u=(t*1.3+j/3.)%1;r=16+52*u;z=(np.abs(np.hypot(X-x,(Y-y))-r)<2.2)&(BB<.95*(1-u));im[z]=(255,190,70)
    v,p=view(im,lp(lp(170,150,g),134,g),lp(230,250,g),lp(1.30,1.36,g));LB(v,t,c['hour']+.03,c['hurt']-.02,'AN HOUR AGO','',None,GO);LB(v,t,c['hurt']+.02,c['let']-.02,'HER BELLY','BEGAN TO HURT',None,RED);return v
def letgo(t):
    q=t-c['let'];sq=.5+.5*math.sin(t*9);im=standim(t,4 if (t*1.4)%1<.5 else 3);clock(im,262,128,9,0);x,y=STA[4]['pt'][0];z=ss(q,0,.9);g=np.hypot(X-x+8,Y-y-4);k=(g<46+6*sq)&(BB<.42*(1-g/52));im[k]=u8(im[k]*.5+np.array([255,120,70])*.5);v,p=view(im,lp(134,124,z),lp(250,214,z),lp(1.4,2.05,z));LB(v,t,c['let']+.03,c['go']-.02,"IT HASN'T",'LET GO SINCE',None,RED);return v
# ------------------------------------------------ inside
def gow(t):
    q=t-c['go'];z=ss(q,.15,1.35);im=wide(t,0);v,p=view(im,lp(150,96,z),lp(262,166,z),lp(1.12,2.0,z));hud(v,t,'h' if 0 else None)
    r=ss(q,.0,.36)
    if r<1:                                                # through her gown: a round window opens
        a=standim(t,3);w,_=view(a,124,lp(214,206,r),2.05+.5*r);d=np.hypot(X[:VH,:VW]-135,Y[:VH,:VW]-230);k=d>300*r;v[k]=w[k];e=np.abs(d-300*r)<3;v[e]=(255,226,150);hud(v,t)
    LB(v,t,c['go']+.05,c['plac']-.02,'GO TO THE WALL','OF THE WOMB',None,GO);return v
WTX=ramp(np.clip(.44+.12*np.sin(Y/5.2+2.2*np.sin(X/41.)+nz(18,7)*1.5)+.07*np.sin(Y/2.1+X/25.)+.05*nz(1.4,5)-.0007*(X+Y-400),0,.99),MU,.85).astype(np.uint8)
def plac(t):
    q=t-c['plac'];im=WTX.copy();a,m=PLAC[0];s=1.0+.012*math.sin(t*2.4);z=np.roll(cv2.warpAffine(m.astype(np.uint8),np.float32([[1,0,0],[0,1,84]]),(W,H),flags=0)>0,(9,7),(0,1));im[z]=u8(im[z]*.45);put(im,a,m,150,254,s)
    for i in range(20):an=i/20*6.2832+.1;x,y=150+137*math.cos(an),252+139*math.sin(an);cv2.line(im,(int(x-8*math.cos(an)),int(y-8*math.sin(an))),(int(x+7*math.cos(an)),int(y+7*math.sin(an))),(70,10,28),5);cv2.line(im,(int(x-8*math.cos(an)),int(y-8*math.sin(an))),(int(x+7*math.cos(an)),int(y+7*math.sin(an))),(252,214,190),2)
    v,p=view(im,150,lp(262,256,ss(q,0,1.4)),lp(1.30,1.12,ss(q,0,.8)));hud(v,t);LB(v,t,c['plac']+.03,c['like']-.02,'THE PLACENTA','IS FIXED TO IT',None,GO,378);return v
_tb=TL(190,.42+.14*np.exp(-(((X-90)/110)**2+((Y-140)/150)**2))-.0002*(Y-200),-150+95+190*3,190*3-255-95+190);_dk=u8(TL(190,.20,-150+95+190*3,190*3-255-95+190))
def liket(t):
    q=t-c['like'];im=_dk.copy();s=ss(q,.0,.16);x0,x1,y0,y1=55,245,160,350;b=int(round(5*(1-s)+1));z=(X>x0+6)&(X<x1+10)&(Y>y0+8)&(Y<y1+12);im[z]=u8(im[z]*.45);k=(X>=x0+1)&(X<x1-1)&(Y>=y0+1)&(Y<y1-1);im[k]=u8(_tb[k]*1.06+8);e=k&((X<x0+5)|(Y<y0+5));im[e]=(255,255,250);e=k&((X>x1-6)|(Y>y1-6));im[e]=u8(im[e]*.6)
    if q>.12:                                              # press fit: grout squeezes at the rim
        for i in range(24):
            u=i/24*4;j=int(u);w=u-j;x,y=[(lp(x0,x1,w),y0),(x1,lp(y0,y1,w)),(lp(x1,x0,w),y1),(x0,lp(y1,y0,w))][j];r=2.6*ss(q,.12,.3)+.6*math.sin(i*2.7);cv2.circle(im,(int(x),int(y)),max(1,int(r+1)),(90,84,104),-1);cv2.circle(im,(int(x),int(y)),max(1,int(r)),(222,214,204),-1)
    g=(np.abs((X+Y*.6)-lp(100,560,cl(q/.8)))<9)&k&(BB<.6);im[g]=(255,255,255);v,p=view(im,150,256,1.12+.08*(1-s));hud(v,t);LB(v,t,c['like']+.02,c['now']-.02,'LIKE A TILE','',None,BLU,378);return v
VTX=kf([(-9,0),(c['tears']-.02,0),(c['tears']+.14,1),(99,1)]);FLW=kf([(-9,0),(c['tears'],0),(c['tears']+.2,1),(c['lifts'],.6),(c['so'],.6),(c['so']+.3,1),(c['edges'],.6),(99,.5)])
_T=np.arange(0,DUR+1,1/30);_f=np.cumsum([lp(.5,1.35,FLW(x)) for x in _T])/30;FT=lambda t:float(np.interp(t,_T,_f))
sec_=lambda t,oxy=1.,L=None:section(t,Lk(t) if L is None else L,VTX(t),FLW(t),oxy,ft=FT(t))
def now(t):
    q=t-c['now'];im=sec_(t);sh=shake(t-c['now']-.32,3);z=ss(q,.2,1.6);v,p=view(im,lp(140,132,z)+sh[0]*.4,lp(262,254,z)+sh[1]*.4,lp(1.14,1.42,z));hud(v,t)
    if q>.35:a=p(xw0[YV]+Lk(t)+60,YV+72);b=4*math.sin(t*10);arr(v,a[0]+22+b,a[1],1,0,1.4,GO)
    LB(v,t,c['now']+.03,c['ves']-.02,'NOW ONE PART','COMES LOOSE',None,GO,378);return v
def ves(t):
    q=t-c['ves'];im=sec_(t);o=ss(t,c['push']+.3,c['push']+1.2);sh=shake(t-c['tears'],5);v,p=view(im,lp(96,122,o)+sh[0]*.4,lp(252,254,o)+sh[1]*.4,lp(2.2,1.42,o));hud(v,t,'h' if t>c['push']-.05 else None)
    if q<.55:ring(v,p(xw0[YV]-2,YV),24,t,GO)
    LB(v,t,c['ves']+.03,c['push']-.02,'A VESSEL TEARS','',None,RED,378);LB(v,t,c['push']+.02,c['lifts']-.02,'BLOOD PUSHES IN','BEHIND THE TILE',None,RED,378);return v
def lifts(t):
    q=t-c['lifts'];im=sec_(t);v,p=view(im,lp(122,146,ss(q,0,2.4)),lp(254,262,ss(q,0,2.4)),lp(1.42,1.18,ss(q,0,2.6)));hud(v,t,'h');b=4*math.sin(t*10)
    if t<c['so']:
        for dy in(-60,70):a=p(xw0[YV]+Lk(t)+64,YV+dy);arr(v,a[0]+20+b,a[1],1,0,1.35,GO)
    LB(v,t,c['lifts']+.03,c['so']-.02,'THAT LIFTS IT','A LITTLE MORE',None,GO,378);LB(v,t,c['so']+.02,c['edges']-.02,'SO IT BLEEDS','A LITTLE MORE',None,RED,378);return v
def edges(t):
    q=t-c['edges'];im=sec_(t);v,p=view(im,140,267,1.13);hud(v,t,'h')
    for s,d in((-1,.12),(1,.42)):
        if q>d:y=Y0+s*YA*.83;a=p(xw0[int(y)]+8,y);ring(v,(a[0],a[1]),lp(44,19,ss(q,d,d+.22)),t,MINT)
    LB(v,t,c['edges']+.03,c['noway']-.02,'BUT THE EDGES','STILL HOLD',None,GRN,378);return v
def noway(t):
    q=t-c['noway'];im=wide(t,.92);z=ss(q,.10,.85);v,p=view(im,lp(96,168,z),lp(166,372,z),lp(1.9,1.75,z));hud(v,t,'h')
    if z>.75:ring(v,p(CRV[0]+2,CRV[1]),40,t,MINT)
    LB(v,t,c['noway']+.03,c['hand']-.02,'THE BLOOD','HAS NO WAY OUT',None,RED,378);return v
# ------------------------------------------------ the hand
def knock(v,x,y,q):
    if not 0<=q<.26:return
    for i in range(9):
        a=-2.9+i*.34;r0=30+130*q;r1=r0+16*(1-q/.26)+5
        for th,cc in((6,(30,12,6)),(3,(255,226,140) if i%2 else (255,250,230))):cv2.line(v,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a)*.8)),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a)*.8)),cc,th)
KN=(c['lw']-.02,c['lw']+.26)
def belly(t):
    if t<c['soft']:k=ss(t,c['hand']+.05,c['hand']+.60);i=0 if k<.34 else 1
    elif t<c['wood']:u=.5-.5*math.cos((t-c['soft'])*2*math.pi/.62);i=1 if u<.28 else 2 if u<.72 else 3
    else:i=4
    o=BEL[i];im=o['im'].copy();x,y=BEL[1]['pt'][0]
    if i==4:
        g=lp(0,.30,ss(t,c['wood']+.05,c['wood']+.75));k=o['wr']<g*(1+.10*(BB-.5));im[k]=o['wd'][k];e=(np.abs(o['wr']-g)<.005)&(g<.295)&(g>.02);im[e]=(255,226,150)
    q=t-c['hand'];z=ss(t,c['wood'],c['wood']+.9);kq=min([abs(t-a) for a in KN]);dy=3*math.exp(-kq*18) if i==4 else 0
    v,p=view(im,lp(150,150,z),lp(256,250,z)+dy,lp(1.12,1.26,z));hud(v,t,'h')
    for a in KN:knock(v,*p(x,y),t-a)
    LB(v,t,c['hand']+.03,c['soft']-.02,'PUT A HAND','ON HER BELLY',None,GRN,384);LB(v,t,c['soft']+.02,c['wood']-.02,'IT SHOULD','FEEL SOFT',None,GRN,384);LB(v,t,c['wood']+.02,c['baby']-.02,'THIS ONE FEELS','LIKE WOOD',None,RED,384);return v
# ------------------------------------------------ the baby's side
DIM=kf([(-9,0),(c['every'],.0),(c['lose'],.30),(c['lose']+.5,.62),(99,.66)])
def baby(t):
    q=t-c['baby'];im=wide(t,.42);z=ss(q,.2,1.7);v,p=view(im,lp(112,142,z),lp(178,240,z),lp(1.85,1.38,z));hud(v,t,'b');LB(v,t,c['baby']+.03,c['every']-.02,'BABY GETS OXYGEN','THROUGH THAT TILE',None,BLU,384);return v
def every(t):
    q=t-c['every'];im=sec_(t);v,p=view(im,lp(150,142,ss(q,0,1.4)),260,lp(1.13,1.24,ss(q,0,1.4)));hud(v,t,'b');LB(v,t,c['every']+.03,c['lose']-.02,'EVERY PIECE','THAT LIFTS',None,GO,384);return v
def lose(t):
    q=t-c['lose'];im=wide(t,.95,dim=DIM(t));z=ss(q,0,.9);v,p=view(im,lp(140,150,z),lp(238,250,z),lp(1.38,1.5,z));hud(v,t,'b');LB(v,t,c['lose']+.02,c['scan']-.02,'IS A PIECE','HE LOSES',None,RED,384);return v
def scan(t):
    q=t-c['scan'];im=SCAN.copy();r=np.random.default_rng(int(t*8));n=np.roll(nz(1.2,77),(int(r.integers(H)),int(r.integers(W))),(0,1));k=FAN;im[k]=u8(im[k]*(1+.10*n[k][:,None]))
    a=-36+72*((t*.45)%1);d=np.degrees(np.arctan2(X-150,Y+70))-a;k=FAN&(np.abs(d)<.5)&(BB<.5);im[k]=u8(im[k]+40);w=ss(t,c['miss']+.02,c['miss']+.62);b=im
    if w>0:
        tr_=wide(t,1.,dim=.6);b=im.copy();e=lp(-10,310,w);k=X<e;b[k]=tr_[k];k=np.abs(X-e)<2;b[k]=(255,226,150)
    v,p=view(b,150,lp(262,240,ss(q,0,1.6)),1.13+.10*ss(q,0,1.7));bezel(v)
    if t<c['call']:
        B=card(v,q-.12,'SCAN NORMAL','ALL CLEAR',268) if q>.12 else None
        if t>c['miss']+.12 and B:cross(v,t-c['miss']-.12,*B)
    if w>.45 and t<c['call']:a=p(PCX-10,PCY);ring(v,a,34,t,HOT,58)
    LB(v,t,c['miss']+.05,c['call']-.02,'IT CAN MISS THIS','',None,RED,384);return v
def call(t):
    q=t-c['call'];im=wide(t,1.,dim=.6);v,p=view(im,lp(140,106,ss(q,0,1.1)),lp(240,190,ss(q,0,1.1)),lp(1.24,1.75,ss(q,0,1.1)));hud(v,t,'h');u=ss(q,.10,.26);w,h=236,74;x=(VW-w)//2;y=334;hh=max(2,int(h*u))
    if u>0:
        y0=y+(h-hh)//2;v[y0+4:y0+hh+4,x+4:x+w+4]=(6,6,16);v[y0-2:y0+hh+2,x-2:x+w+2]=(236,226,204);v[y0:y0+hh,x:x+w]=(20,32,96)
        if u>.95:
            txt(v,(VW//2,y+20),'PLACENTAL',VT(32),(255,226,150),'mm');txt(v,(VW//2,y+50),'ABRUPTION',VT(48),(255,255,250),'mm')
    return v
# ------------------------------------------------ help
def treat(t):
    q=t-c['treat'];im=TEAM[int(t*1.1)%len(TEAM)]['im'];z=ss(q,0,1.3);v,p=view(im,lp(150,138,z),lp(262,206,z),lp(1.12,1.75,z));hud(v,t,'h');LB(v,t,c['treat']+.03,c['drips']-.02,'TREAT HER FIRST','',None,GRN,384);return v
def bagsf(t):
    a=ss(t,c['drips']+.0,c['drips']+.2);b=ss(t,c['blood']-.02,c['blood']+.15);im=bags(t,a*.9*(t-c['drips'])/1.2,b);x=lp(96,150,ss(t,c['drips']+.25,c['blood']+.12));v,p=view(im,x,232,lp(1.45,1.12,ss(t,c['drips']+.2,c['blood']+.2)));hud(v,t,'h');LB(v,t,c['drips']+.05,c['blood']-.02,'DRIPS','',None,BLU,384);LB(v,t,c['blood']+.02,c['team']-.02,'DRIPS, BLOOD','',None,RED,384);return v
def teamf(t):
    q=t-c['team'];im=TEAM[int(t*1.1)%len(TEAM)]['im'];z=ss(q,0,.7);v,p=view(im,lp(144,150,z),lp(214,262,z),lp(1.7,1.12,z));hud(v,t,'h');LB(v,t,c['team']+.03,c['iff']-.02,'THE WHOLE TEAM','',None,GRN,384);return v
def iff(t):
    q=t-c['iff'];a=bust(2 if .55<q<.66 else 1,152+1.5*math.sin(t*2.6),304);v1,_=view(a,150,312,1.18);b=wide(t,1.,dim=lp(.62,.80,.5+.5*math.sin(t*3)));v2,_=view(b,162,208,1.62);v=v1.copy();s=ss(q,.0,.25);m=214;h=VH-m;yo=int((1-s)*h);v[m+yo:]=v2[120:120+h-yo];
    if m+yo<VH-4:v[m+yo-2:m+yo+3]=INK;v[m+yo-1:m+yo+2]=(236,226,204)
    v[:m+yo-2]=np.roll(v1,-12,0)[:m+yo-2];hud(v,t,'b');LB(v,t,c['iff']+.03,c['cs']-.02,'IF SHE OR BABY','IS UNSTABLE',None,RED,384);return v
DOOR=c['cs']+.52
def cs(t):
    if t<DOOR:
        q=t-c['cs'];im=corridor(t*2.6);o=RUSH[(0,1,0,2)[int(t*7)%4]];s=lp(.78,1.10,ss(q,-.05,.62));e=(((X-150)/(74*s))**2+((Y-(262+172*s))/(15*s))**2<1)&(BB<.7);im[e]=u8(im[e]*.45);put(im,o['im'],o['m'],150+1.5*math.sin(t*19),lp(258,270,ss(q,0,.6))+1.5*math.sin(t*23),s);v,p=view(im,150,262,1.12)
    else:
        q=t-DOOR;im=theatre(t,ss(q,.02,.45));
        for j in range(3):
            u=(q*1.1-.10-j*.24);
            if 0<u<1:r=30+170*u;k=(np.abs(np.hypot(X-150,(Y-222))-r)<2.4)&(BB<1.05*(1-u));im[k]=(255,236,160)
        v,p=view(im,150,lp(262,250,ss(q,0,.6)),1.12+.08*ss(q,0,.7))
    LB(v,t,c['cs']+.03,c['hard']-.02,'A CAESAREAN','NOW',None,RED,384);return v
def hard(t):
    q=t-c['hard'];i=(3,4)[int(t*1.4)%2];g=lp(0,.215,ss(q,.05,.60));im=standim(t,i,wood=g);clock(im,262,128,9,0);x,y=STA[4]['pt'][0];z=ss(q,0,1.7);v,p=view(im,lp(130,128,z),lp(216,236,z),lp(1.9,1.42,z))
    for a in(c['hard']+.42,c['hard']+.95):knock(v,*p(x-26,y),t-a)
    LB(v,t,c['hard']+.03,c['means']-.02,'HARD, PAINFUL','PREGNANT BELLY',None,RED,384);return v
def ride(t):
    q=t-c['means'];x=int((q*250+90)%600);im=np.zeros((H,W,3),np.uint8);idx=(np.arange(W)+x)%900;im[:]=STRIP[:,idx];o=RIDE[int(t*9)%len(RIDE)];b=1.2*math.sin(t*20);k=(((X-160)/120)**2+((Y-392)/7.)**2<1)&(BB<.6);im[k]=u8(im[k]*.5);put(im,o['im'],o['m'],150,260+b);v,p=view(im,152,lp(262,266,ss(q,0,1)),1.13+.06*ss(q,0,1.4));LB(v,t,c['means']+.03,c['away']-.02,'MEANS HOSPITAL','',None,GRN,384);LB(v,t,c['away']+.02,c['even']-.02,'STRAIGHT AWAY','',None,RED,384);return v
def even(t):
    q=t-c['even'];k=1-ss(t,c['clean']+.62,LOOP-.03);im=hookf(k)['im'].copy();z=ss(q,0,1.7);v,p=view(im,lp(146,150,z),lp(236,262,z),lp(1.24,1.12,z));u=t-c['clean']-.62
    if u<.1:
        B=card(v,q-.02,'NO BLEEDING','NO PROBLEM',28)
        if t>c['clean']:cross(v,t-c['clean'],*B)
    else:hud(v,0. if 1 else t)
    LB(v,t,c['even']+.05,LOOP-.05,'EVEN WHEN THE','SHEET IS CLEAN',None,RED,384);return v
SC=[('0',hook),('why',why),('she',she),('hour',hour),('let',letgo),('go',gow),('plac',plac),('like',liket),('now',now),('ves',ves),('lifts',lifts),('edges',edges),('noway',noway),('hand',belly),('baby',baby),('every',every),('lose',lose),('scan',scan),('call',call),('treat',treat),('drips',bagsf),('team',teamf),('iff',iff),('cs',cs),('hard',hard),('means',ride),('even',even)]
CT=[c[n] for n,_ in SC[1:] if n not in('go','lifts','call','hour','like')]+[DOOR]
def cuts2(v,t):
    for k in CT:
        d=t-k
        if -.08<d<.11:
            q=1-abs(d)/(.08 if d<0 else .11);b=10 if q>.5 else 5
            if q>.1:v=cv2.resize(cv2.resize(v,(VW//b,VH//b),interpolation=cv2.INTER_AREA),(VW,VH),interpolation=0)
    return v
def frame(t):
    if t>=LOOP:v=hook(0.)
    else:v=[g for n,g in SC if n=='0' or t>=c[n]][-1](t)
    return cuts2(v,t)
if __name__=='__main__':main('loosetile',frame,DUR,sys.argv)
