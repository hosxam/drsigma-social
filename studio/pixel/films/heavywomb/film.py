"""Numb legs before a caesarean, and suddenly she feels sick: the spinal let her vessels go, and the womb lies on the big vein."""
import sys;sys.path[:0]=['/home/claude/px/vid/heavywomb','/home/claude/px']
from scen import *
import scen
C,DUR=cues('heavywomb',dict(baby=('her baby',0,-.05),im=('im going',0,-.08),what=('what just',0,-.06),her=('her blood',0,-.05),two=('and two',0,-.03),first=('the first',0,-.05),numbs=('it numbs',0,-.05),but=('but it',0,-.03),sil=('silences',0,-.03),keep=('that keep',0,-.05),so=('so they',0,-.05),blood=('and the blood',0,-.05),sec=('the second',0,-.06),flat=('shes flat',0,-.03),full=('and the full',0,-.05),ly=('lying on',0,-.03),brings=('that brings',0,-.05),less=('so less',0,-.05),heart=('the heart',0,-.05),sick=('she feels',0,-.05),lives=('and the baby',0,-.05),fail=('is the spinal',1,-.03),dose=('does she',0,-.05),no=('no that',0,-.03),open=('would open',0,-.05),shift=('shift the',0,-.05),off=('off the',0,-.05),run=('run in',0,-.05),above=('above all',0,-.05),tight=('that tightens',0,-.05),check=('and keep',0,-.05),soon=('soon',0,-.05),then=('and then',0,-.03),cry=('a cry',0,-.05),that=('that one',0,-.05)),tail=1.0)
c=C;LOOP=DUR-.32;GRN=(80,200,130);RED=(236,84,80);BLU=(110,140,226)
def kf(K):
    T_=np.array([a for a,_ in K]);V_=np.array([b for _,b in K])
    def f(t):
        i=int(np.clip(np.searchsorted(T_,t)-1,0,len(K)-2));u=cl((t-T_[i])/max(T_[i+1]-T_[i],1e-3));u=u*u*(3-2*u);return float(lp(V_[i],V_[i+1],u))
    return f
Z_=c['first']
P=kf([(-9,1.),(.25,.96),(1.3,.44),(c['what'],.40),(c['her']-.1,.24),(c['two']-.34,.24),(c['two']+.02,1.),(c['two']+.30,.98),(c['two']+.60,.62),(c['two']+.85,.62),(c['two']+1.15,.24),(Z_-.03,.24),(Z_,1.),(c['so']+.1,1.),(c['so']+.9,.72),(c['sec'],.60),(c['ly'],.58),(c['brings'],.34),(c['less'],.30),(c['heart']+.6,.22),(c['open'],.20),(c['open']+.8,.10),(c['shift'],.12),(c['off']+.6,.36),(c['above'],.46),(c['tight']+.1,.50),(c['check'],.84),(c['soon'],.94),(LOOP,1.),(99,.90)])
F=kf([(-9,.94),(Z_,.94),(c['less'],.90),(c['lives']-.1,.80),(c['lives']+1.,.38),(c['no'],.36),(c['shift'],.30),(c['off']+.6,.44),(c['tight'],.56),(c['check']+.3,.80),(c['then'],.94),(99,.94)])
_T=np.arange(-6,DUR+1,1/30);PH=lambda t,_p=np.cumsum([lp(1.0,2.35,F(x)) for x in _T])/30:float(np.interp(t,_T,_p));scen.PHB=PH
FL=lambda t,_p=np.cumsum([lp(.22,1.0,P(x)) for x in _T])/30:float(np.interp(t,_T,_p))
H_=lambda v,t:hud(v,t,P,F)
WB=lambda t:(0,1,0,2)[int(t*1.6)%4]
def go(im,t,a,b,q,d=1.2):z=ss(q,0,d);return view(im,*[lp(m,n,z) for m,n in zip(a,b)])
def hook(t):
    i=0 if t<.22 else 1 if t<.42 else (2 if (t*.9)%1<.6 else 3);im=room(i,t,P(t),F,cl(1.2-1.2*P(t)));q=t-c['baby'];v,p=go(im,t,(140,262,1.13),(146,268,1.20),t,1.2) if q<0 else view(im,*[lp(m,n,ss(q,.75,1.75)) for m,n in zip((196,170,1.62),(150,322,1.62))]);H_(v,t)
    LB(v,t,-.14,c['baby']-.03,'HER LEGS','ARE NUMB',None,GRN,380);LB(v,t,c['baby']+.02,c['im']-.04,'HER BABY IS','MINUTES AWAY',None,GO,380);return v
def sick1(t):
    q=t-c['im'];i=0 if q<.22 else 1 if q<.6 else 2;im=bust(FACE['her'],i,150,296+3*math.sin(t*5),1.04,PILW,lp(-12,-20,ss(q,0,.7)));v,p=go(im,t,(152,262,1.12),(150,268,1.24),q,.9);H_(v,t);LB(v,t,c['im']+.03,c['what']-.02,"I'M GOING",'TO BE SICK',None,RED,380);return v
def what(t):
    if t<c['her']:im=big(t,P(t));v,p=go(im,t,(150,262,1.14),(150,280,1.24),t-c['what'],.8);H_(v,t);LB(v,t,c['what']+.02,c['her']-.02,'WHAT JUST','DROPPED?',None,RED,384);return v
    a=lambda d:cl((t-c['two']-d)/.34);im=big(t,P(t),a(.10) if t>c['two']+.10 else 0,a(.66) if t>c['two']+.66 else 0);v,p=go(im,t,(150,256,1.13),(150,264,1.17),t-c['two']);H_(v,t);LB(v,t,c['her']+.02,c['two']-.02,'HER PRESSURE',"WASN'T LOW BEFORE" if 0 else 'FELL',None,RED,384);LB(v,t,c['two']+.02,c['first']-.02,'2 THINGS PULLED','IT DOWN',None,GO,384);return v
def first(t):
    q=t-c['first'];im,(x,y)=spinal(t,0,ss(q,.45,1.4));needle(im,x,y,ss(q,.0,.42),-1 if x>170 and 0 else -1 if SBACK<0 else 1);v,p=go(im,t,(150,262,1.12),(x,y,1.42),q,1.3);H_(v,t);LB(v,t,c['first']+.03,c['numbs']-.02,'1. THE SPINAL','',None,GO,384);return v
SBACK=float(np.mean([a for a,_ in SPN['V']])-np.mean(SPN['mid'][:,0]))*-1
def sw(t):
    a=1-ss(t,c['numbs']+.20,c['numbs']+.36);b=1-ss(t,c['sil']+.02,c['sil']+.20);z=ss(t,c['but'],c['but']+.5);im=switches(t,a,b);v,p=view(im,150,lp(238,266,z),lp(1.14,1.21,z));H_(v,t);LB(v,t,c['numbs']+.02,c['but']-.02,'NUMBS THE NERVES','FOR PAIN',None,GRN,384);LB(v,t,c['but']+.02,c['keep']-.02,'BUT ALSO THE','VESSEL NERVES',None,RED,384);return v
def relax(t):
    k=ss(t,c['so']+.02,c['so']+.72);s=1-ss(t,c['so']-.15,c['so']+.15);im=rvessel(t,k,s,FL(t));v,p=view(im,150,262,lp(1.30,1.13,k)+.02*math.sin(t*3));H_(v,t)
    for sg in(-1,1):
        a=p(150+sg*lp(62,96,k),250);arr(v,a[0]+3*math.sin(t*9),a[1],-sg if k<.3 else sg,0,1.2,(120,232,190) if k<.3 else GO)
    LB(v,t,c['keep']+.02,c['so']-.02,'NERVES KEEP','VESSELS TIGHT',None,GRN,384);LB(v,t,c['so']+.02,c['blood']-.02,'NOW THEY','ALL RELAX',None,RED,384);return v
def leg(t):
    q=t-c['blood'];im=legs(t,ss(q,.05,1.0),FL(t));v,p=go(im,t,(140,262,1.13),(172,262,1.36),q,1.5);H_(v,t);a=p(lp(90,130,(t*1.4)%1),262);arr(v,a[0],a[1],1,0,1.4,GO);LB(v,t,c['blood']+.03,c['sec']-.02,'BLOOD SINKS','INTO HER LEGS',None,RED,384);return v
def win(big_,x):x=int(np.clip(x,0,160));return big_[:,x:x+300]
KW=lambda t:ss(t,c['full']+.25,c['ly']+.35)
def lie(t):
    q=t-c['sec'];z=ss(t,c['flat'],c['full']);y=ss(t,c['full']+.1,c['ly']+.3);im=win(lying(t,KW(t),FL(t),None,WB(t)),140);v,p=view(im,lp(lp(186,156,z),140,y),lp(lp(240,262,z),316,y),lp(lp(1.42,1.13,z),1.75,y));H_(v,t)
    if t>c['ly']-.1:a=p(120,LTOP[260]-60);arr(v,a[0],a[1]-16+5*math.sin(t*9),0,1,1.5,GO)
    LB(v,t,c['sec']+.03,c['flat']-.02,'2. THE BABY','',None,GO,384);LB(v,t,c['flat']+.02,c['full']-.02,"SHE'S FLAT",'ON HER BACK',None,GO,384);LB(v,t,c['full']+.02,c['brings']-.02,'THE FULL WOMB','IS ON THE BIG VEIN',None,BLU,392);return v
def mel(t):
    q=t-c['brings'];im=melon(t,cl(q/.30));s=shake(q-.30,6);v,p=view(im,154+s[0],250+s[1],1.13+.05*ss(q,.3,1.3));H_(v,t);LB(v,t,c['brings']+.03,c['less']-.02,'LIKE A MELON','ON A HOSE',None,GRN,388);return v
def less(t):
    q=t-c['less'];z=ss(q,0,.75);h=ss(t,c['heart'],c['heart']+.5);im=win(lying(t,1.,FL(t),(t*1.7)%1,WB(t)),lp(120,0,z));v,p=view(im,lp(150,82,h),lp(300,300,h),lp(1.4,2.0,h));H_(v,t)
    a=p(lp(250,150,z)-20*((t*1.4)%1),LTOP[150]-46)
    if h<.4:arr(v,a[0],a[1],-1,0,1.1,BLU)
    LB(v,t,c['less']+.03,c['heart']-.02,'LESS BLOOD','COMES BACK',None,BLU,384);LB(v,t,c['heart']+.02,c['sick']-.02,'THE HEART HAS','LESS TO PUMP',None,RED,384);return v
def sick2(t):
    q=t-c['sick'];im=room(2 if (t*1.3)%1<.5 else 3,t,P(t),F,1.);v,p=go(im,t,(120,320,1.75),(118,322,1.95),q,.9);H_(v,t);LB(v,t,c['sick']+.03,c['lives']-.02,'SHE FEELS SICK','',None,RED,384);return v
def lives(t):
    q=t-c['lives'];im=ramp(np.clip(.22+.12*nz26+.2*np.exp(-(((X-90)/140)**2+((Y-140)/170)**2)),0,.99),hx('1c0c1c 30162c 4c2640 704056 9c6a70'),.95).astype(np.uint8);motes(im,t);a,m=IN['womb'][WB(t)];put(im,a,m,150,282,1.0,3*math.sin(t*1.1));u=PH(t)%1;v,p=go(im,t,(140,262,1.13),(142,300,1.5),q,1.3);e=p(126,300)
    s=9+4*max(0,1-u*3);yy,xx=np.mgrid[0:VH,0:VW].astype(float);xx=(xx-e[0])/s;yy=(e[1]-yy)/s;hh=(xx*xx+yy*yy-1)**3-xx*xx*yy**3<0;v[cv2.dilate(hh.astype(np.uint8),np.ones((5,5)))>0]=(60,10,24);v[hh]=(255,96,92) if F(t)<.6 else (255,170,110);v[hh&(np.hypot(xx+.4,yy-.4)<.25)]=(255,236,226)
    H_(v,t);LB(v,t,c['lives']+.03,c['fail']-.02,'THE BABY LIVES ON','THAT PRESSURE TOO',None,RED,384);return v
nz26=nz(26,3)
def fail(t):
    q=t-c['fail'];im=bust(FACE['ana'],0 if (q%1.1)<1.0 else 0,150,300+1.5*math.sin(t*2.2),1.02);v,p=go(im,t,(150,262,1.12),(158,240,1.32),q,1.2);H_(v,t);LB(v,t,c['fail']+.03,c['dose']-.02,'IS THE SPINAL','FAILING?',None,GO,384);return v
TRAY=ramp(np.clip(.52+.05*nz(1.3,5,8)+.14*nz(40,3)-.0007*(X+Y-300),0,.99),hx('2c4a40 486a5c 6c9080 98b8a6 c6dccc eef8ee'),.9).astype(np.uint8);TRAY[(np.abs(X-150)>128)|(np.abs(Y-280)>150)]=u8(TRAY[(np.abs(X-150)>128)|(np.abs(Y-280)>150)]*.55)
def dose(t):
    q=t-c['dose'];im=TRAY.copy();x=lp(330,176,ss(q,0,.35));im[326:340]=u8(im[326:340]*.8);needle(im,x-86,300+1.5*math.sin(t*5),1.,1);v,p=go(im,t,(150,262,1.13),(150,268,1.20),q,1.2);H_(v,t);b=card(v,q-.12,'ANOTHER','DOSE?',130)
    if t>c['no']:cross(v,t-c['no'],*b)
    return v
def opn(t):
    q=t-c['open'];k=lp(1.,1.25,ss(q,.1,.8));im=rvessel(t,k,0.,FL(t));v,p=go(im,t,(150,255,1.2),(150,255,1.62),q,1.2);H_(v,t);LB(v,t,c['open']+.03,c['shift']-.02,'IT WOULD OPEN','THEM EVEN MORE',None,RED,384);return v
KF=lambda t:ss(t,c['shift']+.30,c['off']+.42)
def shift(t):
    q=t-c['shift'];k=KF(t);im=front(t,k,FL(t),WB(t),ss(q,0,.25)*(1-ss(t,c['off']+.22,c['off']+.55)),ss(q,.1,.4));z=ss(t,c['off'],c['off']+.6);v,p=view(im,lp(150,152,z),lp(268,226,z),lp(1.13,1.42,z));H_(v,t)
    if .45<q and k<.95:a=p(238+8*math.sin(t*9),170);arr(v,a[0],a[1],1,0,1.5,GO)
    for n_,x_ in(('HER R',40),('HER L',229)):txt(v,(x_+1,101),n_,VT(32),(10,20,18),'mm');txt(v,(x_,100),n_,VT(32),(250,236,214),'mm')
    if z>.6:a=p(136,150);ring(v,a,24,t,(130,240,190),44)
    LB(v,t,c['shift']+.02,c['off']-.02,'SHIFT THE WOMB','TO HER LEFT',None,GRN,388);LB(v,t,c['off']+.02,c['run']-.02,'OFF THE VEIN','',None,BLU,388);return v
def run(t):
    q=t-c['run'];im=WALL.copy();put(im,*DRIP,150,300+lp(-60,0,ss(q,0,.22)),1.08,2*math.sin(t*3)*(1-ss(q,0,.8)));y=(t*2.6)%1;cv2.circle(im,(150,int(395+30*y)),4,(40,110,160),-1);cv2.circle(im,(150,int(395+30*y)),3,(200,240,255),-1);v,p=go(im,t,(150,256,1.13),(150,284,1.3),q,.8);H_(v,t);LB(v,t,c['run']+.02,c['above']-.02,'RUN IN FLUID','',None,BLU,384);return v
def above(t):
    q=t-c['above'];g=ss(q,.45,1.15);im=bust(FACE['ana'],1,160,300,1.0);im=u8(im*np.array([.62,.60,.66]));syr(im,lp(420,150,ss(q,0,.25)),338,g*.22)
    for i in range(7):
        u=(t*1.8+i/7)%1
        if g>.02:cv2.circle(im,(int(14-20*u),int(336+math.sin(i*2)*5)),3,(255,210,90),-1)
    v,p=go(im,t,(150,262,1.13),(150,280,1.19),q,1.);H_(v,t);LB(v,t,c['above']+.02,c['tight']-.02,'ABOVE ALL: THIS','MEDICINE',None,GRN,384);return v
def tigh(t):
    q=t-c['tight'];k=1-ss(q,.18,.95);im=rvessel(t,k,0.,FL(t),ss(q,0,.6)+.001);v,p=go(im,t,(150,256,1.42),(150,258,1.16),q,1.1);H_(v,t)
    for sg in(-1,1):a=p(150+sg*lp(66,98,k),250);arr(v,a[0]+3*math.sin(t*9),a[1],-sg,0,1.2,(120,232,190))
    LB(v,t,c['tight']+.02,c['check']-.02,'TIGHTENS THE','VESSELS AGAIN',None,GRN,384);return v
def chk(t):
    q=t-c['check'];im=room(0,t,P(t),F,.25);v,p=go(im,t,(170,230,1.25),(200,190,1.75),q,.8);H_(v,t);LB(v,t,c['check']+.02,c['soon']-.02,'KEEP CHECKING','',None,GRN,384);tick(v,216,340,(q-.3)/.25);return v
def soon(t):
    q=t-c['soon'];i=3 if q<.45 else 4 if q<1.15 else 5;im=bust(FACE['her'],i,150,292,1.04,PILW,lp(-14,-6,ss(q,0,.9)));k=np.exp(-(((X-150)/70)**2+((Y-250)/80)**2));v,p=go(im,t,(152,258,1.30),(150,262,1.13),q,1.2);H_(v,t);LB(v,t,c['soon']+.03,c['then']-.02,'HER COLOUR','IS BACK',None,GRN,384);return v
def wrapped(im,x,y,s,rot,cry,t):
    a,m=BABY[int(t*2)%3];a=a.copy()
    if cry>0:cv2.ellipse(a,(161,221),(8,int(3+6*cry)),-8,0,360,(74,14,26),-1);cv2.ellipse(a,(161,221),(9,int(4+6*cry)),-8,0,360,(176,74,76),2);cv2.ellipse(a,(161,224),(4,int(1+2*cry)),-8,0,360,(214,96,96),-1)
    put(im,a,m,x,y,s,rot)
def cry(t):
    q=t-c['then'];on=t>c['cry'];o=(.75+.25*math.sin(t*17)) if on else 0;im=ramp(np.clip(.42+.12*nz26+.34*np.exp(-(((X-120)/110)**2+((Y-190)/130)**2)),0,.99),hx('0e3c28 1a5a3c 2e7c56 58a47c 98cca6 dcf2d6'),.95).astype(np.uint8);wrapped(im,142,330+(2*math.sin(t*23) if on else 0),1.5,-4,o,t);v,p=go(im,t,(160,236,1.13),(160,240,1.26),q,1.2);H_(v,t)
    if on:
        for i in range(3):
            u=((t-c['cry'])*1.5+i/3)%1
            for s in(-1,1):cv2.ellipse(v,(150,222),(int(64+66*u),int(50+60*u)),0,(180 if s<0 else 0)-26,(180 if s<0 else 0)+26,(255,240,190),3 if u<.6 else 2)
    LB(v,t,c['then']+.02,c['cry']-.02,'AND THEN...','',None,GO,384);LB(v,t,c['cry']+.02,c['that']-.02,'A CRY','',None,GRN,384);return v
def end(t):
    q=t-c['that'];im=room(4 if q<.7 else 5,t,1.,F);wrapped(im,272,262+1.5*math.sin(t*3),.60,98,0,t);v,p=go(im,t,(170,250,1.42),(158,256,1.18),q,1.5);H_(v,t);LB(v,t,c['that']+.02,LOOP-.03,'THAT ONE','ISN\'T HERS',None,GRN,384);return v
SEQ=[('im',hook),('what',sick1),('first',what),('numbs',first),('keep',sw),('blood',relax),('sec',leg),('brings',lie),('less',mel),('sick',less),('lives',sick2),('fail',lives),('dose',fail),('open',dose),('shift',opn),('run',shift),('above',run),('tight',above),('check',tigh),('soon',chk),('then',soon),('that',cry)]
CT=[k for k,_ in SEQ]+['baby','loop'];C['loop']=LOOP
def frame(t):
    if t>=LOOP:v=hook(0.)
    else:
        for k,f in SEQ:
            if t<c[k]:v=f(t);break
        else:v=end(t)
    return cuts(v,t,C,CT)
if __name__=='__main__':main('heavywomb',frame,DUR,sys.argv)
