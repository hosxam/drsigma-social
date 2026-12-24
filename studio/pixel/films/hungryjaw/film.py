"""Her jaw aches when she eats: a muscle short of blood. The same swollen arteries can blind her, in silence. Steroid today."""
import sys;sys.path[:0]=['/home/claude/px/vid/hungryjaw','/home/claude/px']
from scen import *
C,DUR=cues('hungryjaw',dict(chew=('and chewing',0,-.06),cost=('it could',0,-.10),watch=('watch her',0,-.10),first=('the first',0,-.06),bite=('bite',0,-.05),tenth=('by the',0,-.06),aches=('her jaw',0,-.06),stops=('she stops',0,-.08),fades=('and it',0,-.05),tooth=('a bad',0,-.10),doesnt=('doesnt behave',0,.02),muscle=('a muscle',0,-.08),out=('out of',0,-.02),go=('go into',0,-.08),art=('artery',0,-.12),own=('her own',0,-.06),wall=('into the',1,-.04),swells=('it swells',0,-.05),inward=('and it',1,-.05),pipe=('so the',0,-.08),hungry=('and the',0,-.08),temple=('its in',0,-.10),head=('thats the',0,-.08),same=('and the',1,-.10),tiny=('the tiny',0,-.04),behind=('behind the',0,-.08),feed=('they feed',0,-.05),cant=('but that',0,-.06),noache=('cant ache',0,-.03),dark=('it just',0,-.06),goes=('goes dark',0,-.04),maybe=('maybe for',0,-.05),mins=('minutes',0,-.06),good=('and then',0,-.04),name=('its called',0,-.10),us=('an ultrasound',0,-.10),bx=('or a',0,-.02),prove=('can prove',0,-.04),ster=('but the',0,-.05),proof=('proof',0,-.05),high=('high dose',0,-.10),today=('today',0,-.03),ifs=('and if',0,-.10),doc=('an eye',0,-.10),day=('the same',1,-.05),comp=('her jaw',1,-.10),eyes=('her eyes',0,-.10),listen=('so listen',0,-.10)),1.15)
c=C;GR=(20,150,138);AMB=(236,140,24);LOOP=DUR-.72
IA=lambda t,k:float(np.interp(t,[a for a,_ in k],[b for _,b in k]))
def L_(v,t,a,b,s1,s2='',p=None,acc=RED,y=366):LB(v,t,(c[a] if isinstance(a,str) else a)+.02,(c[b] if isinstance(b,str) else b)-.05,s1,s2,p,acc,y)
FLOW=[(0,1.),(c['behind']+.6,1.),(c['cant'],.80),(c['dark'],.42),(c['goes']+.3,.16),(c['mins']-.1,.16),(c['mins']+.3,.42),(c['good']+.1,.42),(c['good']+.45,.04),(c['name'],.04),(c['name']+.01,.30),(c['high']+.2,.30),(c['ifs']-.1,.86),(c['ifs']+.02,.45),(c['day']+.2,.45),(c['comp']-.01,.62),(c['listen'],.62),(c['listen']+.5,1.),(99,1.)]
fl=lambda t:IA(t,FLOW)
def sh(t,*ts):return tuple(np.sum([shake(t-a,s) for a,s in ts],0))
def inarrows(v,p,t,r1,r0,col=(255,214,90)):
    for i in range(6):
        a=i*math.pi/3+.5;q=(t*1.5+i*.0)%1;r=lp(r1,r0,q);x,y=p(150+r*math.cos(a),232+r*math.sin(a));d=(-math.cos(a),-math.sin(a));n=(-d[1],d[0]);P=np.array([(x+d[0]*11,y+d[1]*11),(x-d[0]*5+n[0]*9,y-d[1]*5+n[1]*9),(x-d[0]*1,y-d[1]*1),(x-d[0]*5-n[0]*9,y-d[1]*5-n[1]*9)],np.int32);cv2.polylines(v,[P],True,(50,14,30),4);cv2.fillPoly(v,[P],col)
def head_near(t,k,**kw):
    j=kw.pop('j',0);im=head(t,'near',j,**kw);return viewL(im,*k)
P2=MP['near']['px'];MASP=tuple(P2['mas'][30]);TEMP_=tuple(P2['stf'][8]);EYEP=MP['near']['pt']['eye'];OPH=tuple(P2['oph'][30])
JAW=lambda t,f=2.6:(0,1,2,1)[int(t*f*4)%4]
B0=c['bite'];TICK=lambda t:1 if t<c['tenth']-.45 else int(min(10,2+(t-(c['tenth']-.45))/(c['aches']-c['tenth']+.35)*8.2))
def frame(t):
    t=float(t)
    if t<c['cost']:                                          # bite, and her hand flies up
        D0=.40;fall=ss(t,D0,D0+.10);q=t-D0;chewj=int(t*13) if t<D0 else 0;loose=None
        x0,y0=150,212
        if q>0:
            yf=334;T_=.44;yy=y0+(yf-y0)*min(1,q/T_)**2;xx=lp(x0,212,min(1,q/T_));k=min(1,q/T_);b=abs(math.sin(min(1,(q-T_)/.22)*math.pi))*7*max(0,1-(q-T_)/.24) if q>T_ else 0;loose=(xx,yy-b,lp(0,-196,k),lp(1.,.62,ss(k,.75,1)))
        w=ss(t,D0-.10,D0+.16);im=lunch(t,chewj,None if t>D0+.5 else lp(0,1.05,ss(t,D0,D0+.45)) if t>D0 else .02*math.sin(t*40),1,None,ss(t,D0-.14,D0+.18),empty=t>D0,body=-3*max(0,1-abs(q-.05)*7),eye=lp(.95,.34,w)+.10*(t>1.2),worry=lp(.0,1.,w),blink=t>1.)
        if t<D0:pass
        elif q<.02:pass
        if loose:
            if q<.5 and t<=D0+.5:pass
            crust(im,*loose)
        crumbs(im,t,.02,150,196,14,3);crumbs(im,t,D0+.44,212,330,14,5)
        v,p=view(im,*(lambda k,s:(k[0]+s[0],k[1]+s[1],k[2]))(keys(t,[(0,(150,238,1.20)),(D0,(150,236,1.24)),(D0+.18,(142,232,1.32)),(1.3,(146,244,1.18)),(c['cost'],(134,226,1.34))]),sh(t,(D0+.02,7),(D0+.44,3))))
        if t>D0+.08:pulse(v,*p(100,196),t,r0=9,n=2,sp=1.5)
        flowbar(v,t,1.);L_(v,t,-.6,c['cost'],'CHEWING','HAS STARTED TO HURT'[:17] if 0 else 'HURTS NOW')
    elif t<c['watch']:                                       # it is about her eyes
        a=c['cost'];im=close(t,.80,.6,(0,-.02));q=ss(t,a+.35,a+1.1);g=(im@np.array([.3,.59,.11]))[...,None]*np.array([.62,.62,.72]);yb=Y<lp(-40,214,q)+5*np.sin(X*.07+t*2);k=yb&(DZ<.55);im[k]=u8(g[k]);v,p=view(im,*keys(t,[(a,(150,214,1.12)),(c['watch'],(148,184,1.62))]));flowbar(v,t,1.);L_(v,t,a,c['watch'],'IT COULD COST','HER HER SIGHT'[4:],None)
    elif t<c['tooth']:                                       # ten bites and an ache
        w=c['watch'];f=B0;n=TICK(t);s_=c['stops'];ac=c['aches']
        if t<f:hd=lp(1.05,0,ss(t,w+.1,f-.05));j=0;bs=0;a_=0
        elif t<s_:
            hd=.36*ss(t,f+.06,f+.25)*(1-ss(t,c['tenth']-.65,c['tenth']-.45)) if t<c['tenth']-.45 else .10*(.5-.5*math.cos((t-c['tenth'])*2*math.pi*4)) if t<ac+.1 else lp(.05,.42,ss(t,ac+.1,ac+.45));j=int(t*11) if t<ac+.15 else int(t*5);bs=min(3,1+(n-1)//4);a_=IA(t,[(f,0),(c['tenth']-.45,.02),(ac,.72),(ac+.5,1.)])
        else:hd=lp(.42,1.05,ss(t,s_,s_+.35));j=0;bs=3;a_=IA(t,[(s_,1.),(c['fades'],.80),(c['tooth']-.15,.0)])
        jh=ss(t,ac,ac+.30)*(1-ss(t,c['fades']+.25,c['tooth']-.05));wo=IA(t,[(f,.05),(c['tenth']-.4,.1),(ac+.2,1.),(c['fades'],1.),(c['tooth']-.1,.2)]);e=IA(t,[(f,.85),(ac-.1,.75),(ac+.2,.34),(c['fades'],.30),(c['tooth']-.1,.85)])
        im=lunch(t,j,hd if hd<1.04 else None,bs,None,jh,eye=e,worry=wo,smile=.3 if t<f+.9 else 0,blink=e>.6);crumbs(im,t,f,150,196,14,6)
        v,p=view(im,*keys(t,[(w,(150,226,1.12)),(f,(150,212,1.20)),(c['tenth']-.45,(150,214,1.14)),(ac,(150,208,1.24)),(ac+.35,(124,194,1.50)),(s_-.02,(124,194,1.54)),(s_+.3,(150,214,1.14)),(c['tooth'],(150,208,1.20))]))
        if ac+.1<t<c['fades']+.3:pulse(v,*p(100,196),t,r0=10,n=2 if t<s_ else 1,sp=1.6)
        flowbar(v,t,1.);achebar(v,t,a_,(0 if t<f else n))
        L_(v,t,'watch','first','WATCH HER EAT','',None,GR);L_(v,t,'first',c['tenth'],'THE FIRST BITE','IS FINE',None,GR);L_(v,t,'tenth','stops','BY THE TENTH','HER JAW ACHES');L_(v,t,'stops','fades','SHE STOPS','',None,GR);L_(v,t,'fades','tooth','AND IT FADES','',None,GR)
    elif t<c['go']:                                          # not a tooth: a muscle out of blood
        a=c['tooth'];m=c['muscle'];h=ss(t,m+.1,c['go']-.3)
        v,p=head_near(t,keys(t,[(a,(452,560,1.5)),(m-.05,(446,566,1.7)),(m+.3,(372,556,1.75)),(c['go'],(366,556,2.0))]),j=JAW(t,1.6),hung=round(h*8)/8*.95,flow=dict(mas=1-.85*h),glow=dict())
        flowbar(v,t,1.);achebar(v,t,.0 if t<m else h)
        if t<m:x=card(v,t-a-.02,"IT'S",'HER TEETH',330);cross(v,t-c['doesnt']-.05,*x)
        else:
            if t>m+.45:pulse(v,*p(376,580),t,r0=14,n=2)
            L_(v,t,'muscle','go','A MUSCLE RUNNING','OUT OF BLOOD',None)
    elif t<c['own']:                                         # down the artery
        a=c['go'];b=c['art']+.10
        if t<b:v,p=head_near(t,keys(t,[(a,(340,520,1.2)),(a+.25,(330,540,1.5)),(b,(MASP[0],MASP[1],6.))]),j=0,hung=.5);cv2.circle(v,p(*MASP),int(16+3*math.sin(t*9)),(60,14,20),4);cv2.circle(v,p(*MASP),int(16+3*math.sin(t*9)),(255,210,90),2)
        else:v,p=view(ring(t,0,0),*keys(t,[(b,(150,232,2.6)),(c['own'],(150,246,1.14))]))
        flowbar(v,t,1.);L_(v,t,'go','own','GO INTO','THE ARTERY',None,GR)
    elif t<c['hungry']:                                      # cells in the wall, the wall grows inward
        a,w,s_,i_,pp=[c[k] for k in('own','wall','swells','inward','pipe')];sw=IA(t,[(s_,0),(s_+.5,.22),(i_,.32),(pp-.1,.92),(pp+.6,1.)]);inv=ss(t,a-.25,w+.5);gi=IA(t,[(w+.1,0),(s_+.5,1)])
        v,p=view(ring(t,inv,sw,gi),*keys(t,[(a,(150,240,1.12)),(w,(178,212,1.42)),(s_+.1,(172,222,1.46)),(i_,(150,246,1.12)),(pp,(150,244,1.16)),(pp+.35,(150,234,1.9)),(c['hungry'],(150,234,2.1))]));flowbar(v,t,1.)
        if i_<t<pp+.15:inarrows(v,p,t,112,66)
        L_(v,t,'own','wall','HER OWN','IMMUNE CELLS',None,(90,80,200));L_(v,t,'wall','swells','MOVE INTO','THE WALL',None,(90,80,200));L_(v,t,'swells','inward','IT SWELLS','',None,AMB);L_(v,t,'inward','pipe','AND IT SWELLS','INWARD',None,AMB);L_(v,t,'pipe','hungry','THE PIPE','GETS NARROW',None)
    elif t<c['head']:                                        # hungry muscle, then the temple
        a=c['hungry'];tm=c['temple'];g=ss(t,tm,tm+.35)
        v,p=head_near(t,keys(t,[(a,(372,560,2.0)),(tm-.08,(368,552,1.6)),(tm+.32,(352,392,1.6)),(c['head'],(352,384,1.8))]),j=JAW(t,.8) if t<tm else 0,hung=.95,flow=dict(mas=.18,tem=1-.8*g),glow=dict(mas=1.,tem=g))
        flowbar(v,t,1.);achebar(v,t,1. if t<tm else 1-.5*g)
        if t<tm:pulse(v,*p(376,580),t,r0=14,n=2)
        elif t>tm+.25:pulse(v,*p(*TEMP_),t,(255,150,40),10,2)
        L_(v,t,'hungry','temple','THE MUSCLE','GOES HUNGRY');L_(v,t,'temple','head',"IT'S IN HER",'TEMPLE TOO',None,AMB)
    elif t<c['same']:
        a=c['head'];v,p=view(close(t,.42,1.),*keys(t,[(a,(130,210,1.14)),(c['same'],(112,186,1.44))]));pulse(v,*p(66,150),t,r0=10,n=3);flowbar(v,t,1.);L_(v,t,'head','same','THE NEW','HEADACHE')
    elif t<c['behind']:                                      # different arteries, one disease
        a=c['same'];x_=c['tiny'];xr=round(ss(t,a+.2,x_-.1)*8)/8
        v,p=head_near(t,keys(t,[(a,(330,500,1.0)),(a+.55,(330,480,1.02)),(x_,(420,450,1.9)),(c['behind'],(438,442,3.6))]),j=0,hung=.95,xr=xr,flow=dict(mas=.18,tem=.2),glow=dict(mas=1.,tem=1.,eye=ss(t,x_-.5,x_+.1)));flowbar(v,t,fl(t))
        L_(v,t,'same','tiny','THE SAME DISEASE','CAN ALSO REACH',None,AMB);L_(v,t,'tiny','feed','THE TINY ARTERIES','BEHIND THE EYE',None,AMB)
    elif t<c['goes']+.04:                                    # they feed the nerve; it has no voice
        a=c['behind'];f,n=c['feed'],c['cant'];h=.35+.65*ss(t,f,n+.6);d=ss(t,c['dark'],c['goes']+.1)
        im=nerve(t,IA(t,[(f+.4,1.),(n,.8),(c['dark'],.3)]),h,1-ss(t,c['noache'],c['dark']+.2),d);v,p=view(im,*keys(t,[(a,(168,262,1.7)),(f,(160,256,1.22)),(n-.05,(140,258,1.32)),(n+.35,(120,270,1.7)),(c['goes'],(120,268,1.5))]));flowbar(v,t,fl(t))
        if t>n:achebar(v,t,0.)
        L_(v,t,'tiny','feed','THE TINY ARTERIES','BEHIND THE EYE',None,AMB);L_(v,t,'feed','cant','THEY FEED','THE NERVE THAT SEES',p(110,274),GOLD) if 0 else L_(v,t,'feed','cant','THEY FEED THE','NERVE THAT SEES',p(110,274) if t>f+.3 else None,GOLD);L_(v,t,'cant','dark',"BUT THAT NERVE","CAN'T ACHE",p(110,276),BLU)
    elif t<c['name']:                                        # through her eyes
        a=c['goes']+.04;m=c['mins'];g=c['good'];ve=IA(t,[(a,.12),(a+.75,.99),(m-.05,1.),(m+.42,.10),(g,.08),(g+.50,1.),(99,1.)]);bl=ss(t,g+.1,g+.6)
        v,p=view(sees(t,ve,bl),*keys(t,[(a,(150,216,1.12)),(m,(150,212,1.15)),(c['name'],(150,206,1.20))]));flowbar(v,t,fl(t));achebar(v,t,0.)
        L_(v,t,'dark','maybe','IT JUST','GOES DARK',None,BLU);L_(v,t,'maybe','good','MAYBE FOR','A FEW MINUTES',None,BLU);L_(v,t,'good','name','AND THEN','FOR GOOD')
    elif t<c['us']:
        a=c['name'];v,p=view(ring(t,1.,1.,1.),*keys(t,[(a,(150,240,1.14)),(a+.5,(192,268,1.7)),(c['us'],(192,268,1.95))]));flowbar(v,t,fl(t));x,y=pt(GA[1],72);L_(v,t,'name','us','GIANT CELL','ARTERITIS',p(x,y) if t>a+.5 else None)
    elif t<c['high']:                                        # proof can queue, steroid goes first
        a,b,s_=c['us'],c['bx'],c['ster'];im=CLN.copy();u=ss(t,a-.05,a+.35);w=ss(t,b,b+.35);k=ss(t,s_+.05,s_+.55);bump=5*max(0,1-abs(t-s_-.42)*9)
        ux,uy=lp(420,196,u)+30*k+bump,lp(372,336,k);bx_,by=lp(-90,92,w),366;bx_=lp(bx_,240,ss(t,s_-.02,s_+.35));by=lp(by,360,ss(t,s_-.02,s_+.35));us_=lp(1.12,.74,k);bs_=lp(1.0,.64,ss(t,s_-.02,s_+.35));ux=lp(ux,186,k)
        prop(im,'us',ux+bump,uy,us_,t);prop(im,'bx',bx_+bump,by,bs_,t)
        if u>.95 and k<.05:tag(im,184,uy-190,'ULTRASOUND')
        if w>.95 and k<.02:tag(im,90,by-150,'BIOPSY')
        if k>0:prop(im,'st',lp(-90,92,k),404,1.42,t)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(s_,(150,264,1.14)),(s_+.5,(150,270,1.14)),(c['high'],(140,272,1.24))]));flowbar(v,t,fl(t))
        if t>c['prove']+.05 and t<s_:
            q=ss(t,c['prove']+.05,c['prove']+.25)
            for x_,y_ in(p(112,338),p(226,318)):
                P=[(x_-12,y_),(x_-3,y_+10),(x_+int(18*q),y_-int(14*q))];cv2.polylines(v,[np.array(P,np.int32)],False,(10,60,50),9);cv2.polylines(v,[np.array(P,np.int32)],False,(70,230,160),5)
        L_(v,t,'us','ster','THESE CAN','PROVE IT',None,BLU);L_(v,t,'ster','high',"STEROID DOESN'T",'WAIT FOR PROOF',None,GR,300 if 0 else 366)
    elif t<c['ifs']:                                         # the wall calms, blood comes back
        a=c['high'];q=ss(t,a,c['ifs']-.05);v,p=view(ring(t,1.,lp(1,.22,ss(q,.12,1)),1.,ss(q,.1,1.),.15+q),*keys(t,[(a,(150,236,1.5)),(c['ifs'],(150,246,1.14))]));flowbar(v,t,fl(t));stamp(v,t-c['today']-.02,'TODAY',176,318);L_(v,t,'high','ifs','HIGH DOSE','',None,GR)
    elif t<c['doc']:
        a=c['ifs'];v,p=view(sees(t,.50+.035*math.sin(t*5)),*keys(t,[(a,(150,232,1.12)),(c['doc'],(150,222,1.24))]));flowbar(v,t,fl(t));L_(v,t,'ifs','doc','HAS HER SIGHT','CHANGED?',None,AMB)
    elif t<c['comp']:
        a=c['doc'];q=ss(t,a-.05,a+.7);v,p=view(doctor(t,q),*keys(t,[(a,(150,262,1.12)),(c['day'],(140,236,1.24)),(c['comp'],(136,222,1.4))]));flowbar(v,t,fl(t));L_(v,t,'doc','comp','AN EYE DOCTOR','THE SAME DAY',None,GR)
    elif t<c['listen']:                                      # one of them can speak
        a,e=c['comp'],c['eyes'];x_=round(ss(t,e-.05,e+.3)*8)/8;v,p=head_near(t,keys(t,[(a,(374,560,1.5)),(e-.08,(376,560,1.8)),(e+.32,(438,444,2.1)),(c['listen'],(440,444,2.5))]),j=JAW(t,1.8) if t<e else 0,hung=.8,xr=x_,flow=dict(mas=.18,eye=.3,tem=.2),glow=dict(mas=1.,eye=.9*x_));flowbar(v,t,fl(t));achebar(v,t,1. if t<e else 0.)
        if t<e:pulse(v,*p(376,580),t,r0=16,n=3,sp=1.8)
        L_(v,t,'comp','eyes','HER JAW','COULD COMPLAIN');L_(v,t,'eyes','listen',"HER EYES WON'T",'',None,BLU)
    else:                                                    # she lifts the bread again
        a=c['listen'];up=ss(t,LOOP,DUR-.04);jh=1-ss(t,LOOP-.25,LOOP+.1);im=lunch(t,0 if t<DUR-.05 else 1,lp(1.05,0,up) if up>0 else None,1,None,jh,eye=IA(t,[(a,.45),(LOOP,.7),(DUR,.95)]),worry=IA(t,[(a,.9),(LOOP,.4),(DUR,.0)]),blink=False);v,p=view(im,*keys(t,[(a,(118,224,1.56)),(LOOP,(136,232,1.32)),(DUR,(150,238,1.20))]))
        if t<LOOP-.1:pulse(v,*p(100,196),t,(90,220,190),10,2,1.)
        flowbar(v,t,fl(t));L_(v,t,'listen',DUR-.12,'SO LISTEN','TO THE JAW',None,GR)
    return cuts(v,t,C,['cost','watch','tooth','go','hungry','head','same','behind','name','us','high','ifs','doc','comp','listen'])
if __name__=='__main__':main('hungryjaw',frame,DUR,sys.argv)
