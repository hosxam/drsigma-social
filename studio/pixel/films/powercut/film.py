"""Small body, normal head: his city is in a power cut, and the placenta is the power station."""
import sys;sys.path[:0]=['/home/claude/px/vid/powercut','/home/claude/px']
from scen import *
import scen
C,DUR=cues('powercut',dict(scan=('on the',0,0),head=('his head',0,-.05),belly=('his belly',0,-.10),small=('too small',0,-.04),who=('who is',0,-.06),every=('everything he',0,-.10),cable=('through one',0,-.04),plac=('from the',0,-.04),hers=('and hers',0,-.08),low=('running low',0,-.05),so=('so his',0,-.10),city=('like a',0,-.05),keeps=('it keeps',0,-.05),hosp=('hospital',0,-.05),off=('and switches',0,.05),subs=('suburbs',0,-.05),art=('the arteries',0,-.10),open=('open wide',0,-.05),gets=('the belly',0,-.10),less=('gets less',0,-.02),why=('thats why',0,-.10),kept=('kept growing',0,-.05),resc=('its a',0,-.06),just=('just small',0,-.08),some=('some babies',0,-.08),healthy=('healthy',0,-.06),allover=('and small',0,-.02),but=('but a',0,-.08),thin=('on a',0,-.04),points=('points at',0,-.06),listen=('so listen',0,-.10),blood=('blood should',0,-.04),fwd=('moving forward',0,-.04),between=('even between',0,-.06),fails=('when the',0,-.10),weak=('it gets',0,-.08),stops=('then it',0,-.06),late=('late on',0,-.08),back=('it runs',0,-.05),bed=('bed rest',0,-.10),wont=('wont feed',0,-.05),tab=('no tablet',0,-.10),will=('will',0,-.06),check=('so check',0,-.10),week=('every week',0,-.05),let=('and let',0,-.06),good=('good flow',0,-.08),stay=('he can',0,-.05),near=('till near',0,-.05),poor=('poor flow',0,-.08),out=('he comes',0,-.05),cut=('and when',0,-.08),bring=('bring him',0,-.12),food=('to the food',0,-.05)),1.15)
c=C;LOOP=DUR-.42
def kk(ks):
    def f(t):
        for (a,p),(b,q) in zip(ks,ks[1:]):
            if t<=b:return lp(p,q,cl((t-a)/max(b-a,1e-3)))
        return ks[-1][1]
    return f
_e=.001
Sf=kk([(0,0),(c['hers'],0),(c['low']+.4,1),(c['just'],1),(c['some']-_e,1),(c['some'],0),(c['but']-_e,0),(c['but'],1),(c['listen']-_e,1),(c['listen'],0),(c['fails'],0),(c['weak']+.35,1),(c['stops'],1),(c['stops']+.35,2),(c['back']-.35,2),(c['back']+.1,3),(c['check']-_e,3),(c['check'],0),(c['poor']-.02,0),(c['poor']+.25,2),(c['cut'],2),(c['cut']+.3,3),(99,3)])
SEGS=[0,c['some'],c['but'],c['listen'],c['check']]
seg=lambda t:max(s for s in SEGS if s<=t)
bar=lambda v,t,a=0.:strip(v,t,Sf,1.,seg(t))
# distance the blood has run in the artery
_T=np.arange(0,DUR+1,1/60);_V=np.array([float(wave(np.array((x*BEAT)%1),Sf(x))) for x in _T]);_D=np.cumsum(_V)*210/60;DI=lambda t:float(np.interp(t,_T,_D));VE=lambda t:float(np.interp(t,_T,_V))
TOP=30
def L_(v,t,a,b,s1,s2='',acc=RED,y=TOP,ptr=None):LB(v,t,c[a]+.02 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-.03,s1,s2,ptr,acc,y)
# ------------------------------------------------ the scan
def plus(v,p,col,s=6):
    x,y=p;cv2.line(v,(x-s,y),(x+s,y),INK,5);cv2.line(v,(x,y-s),(x,y+s),INK,5);cv2.line(v,(x-s,y),(x+s,y),col,2);cv2.line(v,(x,y-s),(x,y+s),col,2)
def dots(v,a,b,col,n=7):
    d=math.hypot(b[0]-a[0],b[1]-a[1]);m=max(1,int(d/n))
    for i in range(1,m):
        x,y=int(lp(a[0],b[0],i/m)),int(lp(a[1],b[1],i/m))
        if 2<x<VW-3 and 2<y<VH-3:v[y-1:y+2,x-1:x+2]=INK;v[y-1:y+1,x-1:x+1]=col
def snapk(q):return 1+.9*math.exp(-q*16)*math.cos(q*30) if q>=0 else 1.9
def scan(t,loop=False):
    im=SC['scan'][int(t*8)%4].copy()
    # soft sweep of the beam
    y=(t*150)%640-60;k=(np.abs(Y-y)<16)&(BB<.30*(1-np.abs(Y-y)/16));im[k]=u8(im[k]*1.25+18)
    z=ss(t,c['belly']-.02,c['belly']+.42);o=ss(t,c['who']-.05,c['who']+.45);sh=shake(t-.30,2.4) if not loop else (0,0)
    v,p=view(im,150+sh[0],lp(lp(178,386,z),272,o)+sh[1],lp(lp(1.42,1.62,z)+.03*math.sin(t),1.12,o));CY_=(110,232,255)
    q=t-.24;k=snapk(q)*1.0;w=80
    a,b=p(150-w*k,168),p(150+w*k,168)
    if q>-.24:
        dots(v,a,b,MINT);plus(v,a,MINT);plus(v,b,MINT)
    if 0<q<.5:
        for s in(a,b):cv2.circle(v,s,int(6+60*q),MINT,2 if q<.25 else 1)
    if t>c['head']+.7 and t<c['belly']+.3 or t>c['who']+.3:x,y=p(150,168-98);tick(v,x-8,y-2,cl((t-c['head']-.7)/.2) if t<c['belly']+.3 else 1.,MINT,1.2)
    q=t-c['belly']-.40
    if t>c['belly']+.05:
        k=snapk(q);a,b=p(150-52*k,392),p(150+52*k,392);dots(v,a,b,REDC);plus(v,a,REDC);plus(v,b,REDC)
        if 0<q<.5:
            for s in(a,b):cv2.circle(v,s,int(6+60*q),REDC,2 if q<.25 else 1)
    g=ss(t,c['small'],c['small']+.35)
    if g>0:                                                          # the size he should be
        cx,cy=p(150,392);r=int((p(150+72,392)[0]-cx)*lp(.72,1,g))
        for i in range(0,360,12):cv2.ellipse(v,(cx,cy),(r,r),t*12,i,i+6,(255,232,180),2)
        for i in range(4):an=i*1.571+.785;r1=r-3+2*math.sin(t*9);arr(v,cx+math.cos(an)*(r*.76),cy+math.sin(an)*(r*.76),-math.cos(an),-math.sin(an),.8,REDC)
    if loop:return v
    L_(v,t,-.12,'head','ON THE SCAN','',GRN,366);L_(v,t,'head','belly','HIS HEAD','IS THE RIGHT SIZE',GRN,366);L_(v,t,'belly','who','HIS BELLY','IS TOO SMALL',RED,366);L_(v,t,'who','every','WHO IS','STARVING HIM?',RED,212);return v
# ------------------------------------------------ one cable
def inside(t):
    s=lp(1.,.40,ss(t,c['low']-.1,c['low']+.9));im=womb(t,s,1.,lp(1.,.86,ss(t,c['low'],c['so'])))
    v,p=view(im,*keys(t,[(c['every'],(150,286,1.13)),(c['cable'],(146,298,1.16)),(c['plac']-.1,(130,306,1.24)),(c['plac']+.6,(124,308,1.19)),(c['hers'],(124,308,1.19)),(c['so'],(122,312,1.25))]));strip(v,t,Sf,ss(t,c['every'],c['every']+.3),0)
    L_(v,t,'every','cable','EVERYTHING','HE GETS',GRN);L_(v,t,'cable','plac','ONE CABLE','',GO:=(230,160,30));L_(v,t,'plac','hers','FROM THE','PLACENTA',GO);L_(v,t,'hers','so','HERS IS','RUNNING LOW',RED);return v
def town(t):
    """slow dim, street after street"""
    pw=lp(1.,0.,cl((t-c['off']+.35)/(c['art']-c['off']+.25)));im=city(t,pw)
    v,p=view(im,*keys(t,[(c['so'],(150,330,1.12)),(c['city']+.3,(150,250,1.12)),(c['keeps'],(150,240,1.2)),(c['hosp'],(150,176,1.5)),(c['off'],(150,180,1.5)),(c['off']+.6,(150,262,1.14)),(c['art'],(150,240,1.12))]));bar(v,t)
    L_(v,t,'so','keeps','A CITY IN','A POWER CUT',(230,160,30),300);L_(v,t,'keeps','off','HOSPITAL','STAYS LIT',GRN,300);L_(v,t,'off','art','SUBURBS','SWITCHED OFF',RED,300);return v
# ------------------------------------------------ brain first
BG=FET['big'];BGB=ramp(np.clip(.20+.06*nz_a+.22*np.exp(-(((X-190)/120)**2+((Y-120)/130)**2)),0,.99),hx('050720 0a0f34 121a4c 1e2a68 304088 4c5ea6'),.95).astype(np.uint8) if 0 else None
def vessels(t):
    im=bgv.copy();wd=ss(t,c['open']-.1,c['open']+.5);nr=ss(t,c['gets']+.1,c['less']+.5);F=BG;m=F['m'];baby(im,F,.30+.25*wd,lp(.30,0.,nr))
    gl=np.exp(-(((X-182)/80)**2+((Y-112)/66)**2))*(.35+.5*wd);k=m&(BB<gl);im[k]=u8(im[k]*.62+np.array([255,176,96])*.38)
    # liver and bowel, then the brain
    b=ORG['belly'];p=lp(.9,.10,nr);g=(b['im']@np.array([.3,.59,.11]))/255.;off=np.stack([g*92+10,g*104+14,g*190+40],-1);bi=lit(b['im'],off,np.full(b['m'].shape,p));put(im,bi,b['m'],168,330,.40,-8)
    d=ORG['brain'];put(im,d['im'],d['m'],186,111,.62,-10)
    pal=ART;aw=lp(3.2,6.6,wd);hb=1+.10*max(0,math.sin(t*2*math.pi*BEAT*1.6));aw*=hb;hx0,hy0=F['chest'][0]-8,F['chest'][1]-4;nx,ny=F['neck']
    pb=ART if nr<.5 else DIM;bw=lp(4.,1.5,nr)
    tube(im,spline([(hx0,hy0),(hx0+10,hy0+26),(196,318),(190,360)],8),bw,bw*.8,pb,t,lp(.55,.12,nr),int(lp(9,3,nr)))
    for e in([(200,300),(176,302),(152,298)],[(197,322),(178,330),(160,344)],[(193,344),(180,356),(172,372)]):tube(im,spline(e,8),bw*.62,bw*.42,pb,t,lp(.8,.2,nr),int(lp(4,1,nr)))
    tube(im,spline([(hx0,hy0),(hx0+3,hy0-24),(nx+6,ny+2),(nx-2,ny-26),(178,150),(170,134)],8),aw,aw*.9,pal,t,lp(.35,.75,wd),int(lp(5,13,wd)))
    for i,e in enumerate(([(170,134),(150,124),(130,112),(116,98)],[(168,132),(156,108),(146,84),(150,68)],[(170,132),(180,108),(188,84),(196,66)],[(172,134),(200,116),(222,102),(238,90)],[(174,136),(204,134),(228,126),(246,118)])):tube(im,spline(e,8),aw*.62,aw*.30,pal,t+i*.1,lp(.5,1.0,wd),int(lp(3,8,wd)))
    r=9*hb;kq=(X-hx0)**2+(Y-hy0)**2;im[kq<(r+2)**2]=(16,4,20);im[kq<r*r]=(214,50,60);im[(X-hx0+3)**2+(Y-hy0+3)**2<9]=(255,180,160)
    v,p_=view(im,*keys(t,[(c['art'],(172,190,1.36)),(c['open'],(176,170,1.58)),(c['gets'],(176,172,1.62)),(c['less'],(172,316,1.62)),(c['why'],(172,316,1.70))]));bar(v,t)
    if wd>0 and t<c['gets']+.15:
        for sx in(-1,1):x,y=p_(nx+4+sx*(22+3*math.sin(t*10)),ny-4);arr(v,x+sx*12,y,sx,0,1.1,MINT)
    if nr>.2:
        for sx in(-1,1):x,y=p_(196+sx*(20+3*math.sin(t*10)),312);arr(v,x,y,-sx,0,1.1,REDC)
    L_(v,t,'art','open','ARTERIES','TO HIS BRAIN',RED);L_(v,t,'open','gets','OPEN WIDE','',GRN);L_(v,t,'gets','why','THE BELLY','GETS LESS',RED);return v
_n=noise(H,W,24,7);bgv=ramp(np.clip(.22+.07*_n+.20*np.exp(-(((X-190)/130)**2+((Y-120)/150)**2)),0,.99),hx('050720 0a0f34 121a4c 1e2a68 304088 4c5ea6'),.95).astype(np.uint8)
def tape(v,cx,cy,rx,ry,col,t,front=True,rot=0):
    c0=(int(cx),int(cy));ax=(int(rx),int(ry));cv2.ellipse(v,c0,ax,rot,4,176,INK,8);cv2.ellipse(v,c0,ax,rot,5,175,col,5)
    for n,i in enumerate(range(12,172,8)):
        x=cx+rx*math.cos(math.radians(i));y=cy+ry*math.sin(math.radians(i));v[int(y)-2:int(y)+(2 if n%3==0 else 0),int(x)]=INK
def grow(t):
    u=ss(t,c['why']+.05,c['resc']-.1);i=int(round(u*9));F=FET['grow'][i];im=bgv.copy();k=np.exp(-(((X-F['rim'][0])/86)**2+((Y-F['rim'][1])/74)**2))*(.45+.15*math.sin(t*3));im[BB<k*.7]=u8(im[BB<k*.7]*.6+np.array([255,170,90])*.4)
    baby(im,F,1.,.12,town=.5,t=t);x,y=F['rim'];r=F['he']*F['SC'];tape(im,x,y-r*.24,r*.88,r*.30,(255,206,90),t);bx,by=F['belly'];tape(im,bx+8,by+4,24,9,(255,120,110),t)
    if u<.98:
        for an in(-2.6,-1.57,-.5):q=r*1.0+12+5*math.sin(t*9);arr(im,x+math.cos(an)*(q+12),y+math.sin(an)*(q+6),math.cos(an),math.sin(an),1.,MINT)
    v,p=view(im,160,lp(262,252,u),lp(1.34,1.24,u));bar(v,t)
    L_(v,t,'why','resc','SO HIS HEAD','KEPT GROWING',GRN);L_(v,t,'resc','just','A RESCUE PLAN','',(230,160,30));return v
# ------------------------------------------------ two babies
def two(t):
    im=bgv.copy();UP=_small()
    for cx,cy,rx,ry in((76,268,66,132),(224,268,68,132)):
        e=np.sqrt(((X-cx)/rx)**2+((Y-cy)/ry)**2);k=(e<1.10)&(e>1);im[k]=ramp(np.clip(.60+.16*np.sin(e*90)-.2*((X-cx)/rx)*.5,0,.99),hx('2e0c30 4e1844 742a56 9c4468 c0667a dc9092 f2beb0'),.8)[k];k=e<1;im[k]=WB[k];im[np.abs(e-1)<.012]=(240,190,190);im[np.abs(e-1.10)<.012]=(20,8,34)
    sup=(1.,lp(.55,.12,ss(t,c['but'],c['points'])))
    for j,(cx,key) in enumerate(((76,'A'),(224,'B'))):
        F=FET[key][int(t*1.2+j)%2];d=UP;put(im,lit(d['on'],d['off'],_pp_(d,sup[j])),d['m'],cx,378,1.);n=F['navel'];P=spline([n,(n[0]-18,n[1]+8),(cx-40,n[1]+52),(cx-18,n[1]+84),(cx+4.6,354)],14);rope(im,P,3.2,0,dusk=0. if j==0 else 1.)
        for i in range(6):
            u_=1-((i/6+t*(.24 if j==0 else .07))%1)
            if j==0 or i%3==0:x,y=P[int(u_*(len(P)-1))];q=(X-x)**2+(Y-y)**2;im[q<5]=(255,240,180)
        baby(im,F,1.,1. if j==0 else .16,town=0. if j==0 else .5,t=t)
    v,p=view(im,*keys(t,[(c['just'],(150,232,1.12)),(c['some'],(150,232,1.12)),(c['some']+.4,(113,238,1.21)),(c['but']-.05,(113,240,1.26)),(c['but']+.35,(186,238,1.21)),(c['points'],(186,240,1.25)),(c['points']+.4,(204,312,1.5)),(c['listen'],(204,316,1.56))]));bar(v,t)
    if c['just']<t<c['some']:card(v,t-c['just'],"HE'S JUST",'SMALL?',34)
    if c['healthy']<t<c['but']+.1:
        x,y=p(76+52,176);tick(v,x-6,y,cl((t-c['healthy'])/.2),MINT,1.5)
    L_(v,t,'some','healthy','SOME BABIES ARE','',GRN);L_(v,t,'healthy','but','HEALTHY AND','SMALL ALL OVER',GRN)
    if c['but']+.02<t<c['points']:
        B=card(v,t-c['but'],"HE'S JUST",'SMALL',34);cross(v,t-c['but']-.42,*B);F=FET['B'][0]
        a,b=p(F['rim'][0]-38,F['rim'][1]-4),p(F['rim'][0]+38,F['rim'][1]-4);k=ss(t,c['but']+.35,c['but']+.6)
        if k>0:dots(v,a,b,MINT,6);plus(v,a,MINT,5);plus(v,b,MINT,5)
        if t>c['thin']+.1:a,b=p(F['belly'][0]-14,F['belly'][1]+8),p(F['belly'][0]+28,F['belly'][1]+8);dots(v,a,b,REDC,6);plus(v,a,REDC,5);plus(v,b,REDC,5)
    if t>c['points']:x,y=p(224,372);q=t-c['points'];cv2.ellipse(v,(x,y),(int(86+3*math.sin(t*10)),int(40+2*math.sin(t*10))),0,0,360*cl(q/.35),INK,6);cv2.ellipse(v,(x,y),(int(86+3*math.sin(t*10)),int(40+2*math.sin(t*10))),0,0,360*cl(q/.35),AMB,3)
    L_(v,t,'points','listen','POINTS AT','THE PLACENTA',(230,160,30));return v
_pp_=scen._pp
_UP={}
def _small():
    if not _UP:
        d=ORG['up'];_pp_(d,1.);z=lambda a:cv2.resize(a.astype(np.uint8) if a.dtype==bool else a,None,fx=.48,fy=.48,interpolation=0);y=lambda a:cv2.resize(a,None,fx=.48,fy=.48,interpolation=cv2.INTER_AREA);_UP.update(on=y(d['on']),off=y(d['off']),m=z(d['m'])>0,rr=z(d['rr'].astype(np.float32)))
    return _UP
# ------------------------------------------------ listen to the cord
def plate(im,x,y,s,col):
    w=len(s)*13+10;im[y-15:y+15,x-w//2-2:x+w//2+2]=INK;im[y-13:y+13,x-w//2:x+w//2]=col;txt(im,(x,y),s,VT(32),(255,250,236),'mm')
def flow(t):
    D,V=DI(t),VE(t);im=artery(t,D,V,Sf(t));flowarrows(im,t,D,V)
    if t<c['fwd']+.6:                                                # sound waves of the probe
        for i in range(5):r=((t*70+i*44)%220);a=1-r/220;m=(np.abs(np.hypot(X-150,(Y-96))-r)<1.8)&(np.abs(X-150)<(Y-88)*.62)&(BB<a);im[m]=(190,240,255)
    im[329:331,100:150]=(250,240,230);plate(im,76,330,'BABY',(150,74,60));plate(im,196,330,'PLACENTA',(96,52,128))
    z=ss(t,c['between']-.1,c['between']+.4) if t<c['fails'] else ss(t,c['weak'],c['back'])
    v,p=view(im,150,lp(286,282,z),lp(1.12,1.20,z));bar(v,t)
    L_(v,t,'listen','blood','LISTEN TO','THE CORD',(60,130,230));L_(v,t,'blood','between','BLOOD SHOULD','MOVE FORWARD',GRN);L_(v,t,'between','fails','EVEN BETWEEN','HEARTBEATS',GRN)
    L_(v,t,'weak','stops','IT GETS WEAKER','',(230,160,30));L_(v,t,'stops','late','THEN IT STOPS','',(230,110,50));L_(v,t,'late','bed','LATE ON, IT','RUNS BACKWARDS',RED);return v
def failing(t):
    q=t-c['fails'];im=bgv.copy();d=ORG['face'];s=lp(1.02,.34,ss(q,.05,1.15));g=np.exp(-(((X-150)/130)**2+((Y-240)/130)**2))*s;im[BB<g*.5]=u8(im[BB<g*.5]*.6+np.array([255,150,80])*.4);put(im,lit(d['on'],d['off'],scen._pp(d,s)),d['m'],150,262,.86)
    v,p=view(im,150,lp(280,268,ss(q,0,1.2)),lp(1.12,1.24,ss(q,0,1.2)));bar(v,t);L_(v,t,'fails','weak','WHEN THE','PLACENTA FAILS',RED);return v
# ------------------------------------------------ what does not help
def bedrest(t):
    q=t-c['bed'];im=bedroom(t);v,p=view(im,lp(150,132,ss(q,0,1.4)),lp(290,282,ss(q,0,1.4)),lp(1.12,1.24,ss(q,0,1.4)));bar(v,t);B=card(v,q,'BED REST','',34)if 0 else card(v,q,'BED REST','TO FEED HIM?',34);cross(v,t-c['wont'],*B);return v
def tablet(t):
    q=t-c['tab'];im=tabbg.copy();d=FET['tab'];y=250-60*(1-ss(q,0,.18))+2*math.sin(t*3);k=((X-156)/92)**2+((Y-312)/24)**2<1;im[k]=u8(im[k]*.5);put(im,d['im'],d['m'],150,y,1.25,-6+4*math.sin(t*2));v,p=view(im,150,270,1.12+.06*q);bar(v,t);B=card(v,q,'A TABLET','TO FEED HIM?',34);cross(v,t-c['will']+.12,*B);return v
_b=.40+.06*noise(H,W,3,3)+.10*np.sin(Y/3.2+2.2*noise(H,W,30,5)+X/90)*.8+.34*np.exp(-(((X-90)/130)**2+((Y-190)/150)**2));tabbg=ramp(np.clip(_b,0,.99),hx('160a24 2c1434 4a2244 6e3650 94505a bc7468 dc9c7c f4c89c'),.85).astype(np.uint8);_g=(Y.astype(int)%64)<2;tabbg[_g]=(24,10,34)
# ------------------------------------------------ the calendar
CX0,CY0,CW,CH_=24,142,36,34
_bm=BABY[0]['bab'];_ys,_xs=np.nonzero(_bm);_z=(slice(_ys.min()-2,_ys.max()+3),slice(_xs.min()-2,_xs.max()+3));MB,MM=BABY[0]['im'][_z].copy(),_bm[_z];_h=cv2.morphologyEx(np.pad(MM.astype(np.uint8),20),cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(25,25)))[20:-20,20:-20]>0;_f=_h&~MM;MB=cv2.inpaint(MB,cv2.dilate(_f.astype(np.uint8),np.ones((7,7))),5,cv2.INPAINT_TELEA);MM=_h
def cell(r,q):return CX0+q*CW+CW//2,CY0+r*CH_+CH_//2-2
def wavei(im,x,y,k,col=(24,130,124)):
    P=[(-13,7),(-10,7),(-7,-9),(-4,1),(0,3),(3,-9),(6,1),(10,3),(13,3)];P=[(int(x+a),int(y+b)) for a,b in P][:max(2,int(len(P)*k))];cv2.polylines(im,[np.array(P,np.int32)],False,col,2)
def cal(t):
    im=SC['cal'].copy();
    for i,r in enumerate((0,1,3,4)):                                  # a check every week or two
        a=c['week']-.15+i*.20;k=ss(t,a,a+.2)*(1 if r<3 else 1-ss(t,c['poor']+.15,c['poor']+.5))
        if k>0:
            x,y=cell(r,1);s=1+.5*(1-k);bad=r==1 and t>c['poor']+.12;cl_=(214,60,72) if bad else (24,130,124);cv2.circle(im,(x,y),int(15*s),(250,246,232),-1);cv2.circle(im,(x,y),int(15*s),cl_,2);wavei(im,x,y,k,cl_)
            if i:x0,y0=cell((0,1,3,4)[i-1],1);cv2.line(im,(x,y0+16),(x,int(lp(y0+16,max(y0+16,y-16),k))),(24,130,124),2)
    g=ss(t,c['good'],c['good']+.3);pr=ss(t,c['poor']+.15,c['out']+.35);z=ss(t,c['let'],c['let']+.3)
    if z>0:
        rr=lp(2.5+1.8*math.sin((t-c['let'])*4.5),5,g);rr=lp(rr,2,pr);x,y=cell(rr,4);y=int(y);col=(255,206,90) if g<.5 else ((60,190,140) if pr<.3 else (232,84,84));cv2.rectangle(im,(CX0+2,y-16),(CX0+7*CW-3,y+16),col,3);w=MM.shape[1];put(im,MB,MM,x+14,y,.37*z)
        if pr>0:arr(im,CX0+CW*6+18,int(cell(5,0)[1]-10-(cell(5,0)[1]-y)*.4),0,-1,1.3*pr,(232,84,84))
    # him, in a round window: lit or dim
    b=ss(t,c['let'],c['let']+.25)
    v,p=view(im,150,240,1.12+.02*ss(t,c['let'],c['cut']));bar(v,t)
    L_(v,t,'check','week','CHECK THAT FLOW','',(60,130,230));L_(v,t,'week','let','EVERY WEEK','OR TWO',(60,130,230));L_(v,t,'let','good','LET IT CHOOSE','THE DAY',(230,160,30));L_(v,t,'good','poor','GOOD FLOW: STAY','TILL NEAR TERM',GRN);L_(v,t,'poor','cut','POOR FLOW:','OUT SOONER',RED);return v
# ------------------------------------------------ out to the food
def lastdim(t):
    q=t-c['cut'];s=lp(.42,.02,ss(q,0,1.0));im=womb(t*.6,s,lp(1.,.62,ss(q,.2,1.1)),.0,town=.4);v,p=view(im,150,lp(304,300,ss(q,0,1.2)),lp(1.12,1.22,ss(q,0,1.2)));bar(v,t);L_(v,t,'cut','bring','WHEN THE','CABLE FAILS',RED);return v
def home(t):
    im,d=nursery(t);q=t-c['bring'];z=ss(q,0,1.5);bx,by=119,322
    g=np.exp(-(((X-bx)/70)**2+((Y-by)/46)**2))*(.30+.12*math.sin(t*3));k=(BB<g)&d['her'];im[k]=u8(im[k]*.75+np.array([255,214,130])*.25)
    for i in range(12):                                               # warmth and food, from her to him
        u=(i/12+t*.42)%1;x=lp(170,104,u)+8*math.sin(i*2.3+u*4);y=lp(212,296,u)-10*math.sin(u*3.14)+6*math.sin(i*1.7);r=2.6;e=(X-x)**2+(Y-y)**2;im[(e<30)&(BB<.35*(1-u*.6))]=(255,214,120);im[e<r*r]=(255,248,214)
    v,p=view(im,lp(150,132,z),lp(262,290,z),lp(1.14,1.5,z));L_(v,t,'bring',LOOP,'BRING HIM OUT','TO THE FOOD',GRN,366);return v
def frame(t):
    if t<c['every']:v=scan(t)
    elif t<c['so']:v=inside(t)
    elif t<c['art']:v=town(t)
    elif t<c['why']:v=vessels(t)
    elif t<c['just']:v=grow(t)
    elif t<c['listen']:v=two(t)
    elif t<c['fails']:v=flow(t)
    elif t<c['weak']:v=failing(t)
    elif t<c['bed']:v=flow(t)
    elif t<c['tab']:v=bedrest(t)
    elif t<c['check']:v=tablet(t)
    elif t<c['cut']:v=cal(t)
    elif t<c['bring']:v=lastdim(t)
    elif t<LOOP:v=home(t)
    else:v=scan(max(0,t-DUR)*1.+0.0,True)
    return cuts(v,t,C,CUTL)
CUTL=['every','so','art','why','just','listen','fails','weak','bed','tab','check','cut','bring',LOOP]
if __name__=='__main__':main('powercut',frame,DUR,sys.argv)
