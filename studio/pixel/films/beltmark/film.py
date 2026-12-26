"""The seat belt saved her. Its bruise is the message."""
import sys;sys.path[:0]=['/home/claude/px/vid/beltmark','/home/claude/px']
from scen import *
import scen
C,DUR=cues('beltmark',dict(why=('so why',0,-.08),walk=('she walked',0,-.08),line=('theres one',0,-.08),home=('shed like',0,-.08),back=('go back',0,-.08),stop=('the car',0,-.06),stops=('stops',0,-.02),keeps=('she keeps',0,-.06),holds=('the belt',1,-.08) if 0 else ('belt holds',0,-.10),sat=('but it',0,-.08),high=('too high',0,-.04),soft=('on the',0,-.06),above=('above the',0,-.06),front=('belt in',0,-.10),spine=('spine behind',0,-.08),bet=('and in',0,-.08),loop=('a loop',0,-.06),sq=('squeeze a',0,-.08),press=('and the',0,-.10),wall=('the wall',0,-.05),split=('split',0,-.10),just=('just a',0,-.06),first=('at first',0,-.08),leaks=('but it',1,-.08),hour=('and hour',0,-.08),climbs=('the pain',0,-.05),so=('this isnt',0,-.40),about=('about one',0,-.08),have=('have an',0,-.06),ct=('get a',0,-.10),clear=('it looks',0,-.08),keep=('keep her',0,-.08),miss=('the first',0,-.10),misses=('misses about',0,-.04),five=('one in',1,-.06),exam=('examine that',0,-.10),again=('again',0,-.10),again2=('again',1,-.12),worse=('getting worse',0,-.10),surg=('she needs',0,-.10),what=('whatever the',0,-.08),said=('said',0,-.05),job=('the belt',1,-.10),left=('then it',0,-.10),read=('read it',0,-.08)),1.05)
c=C;LOOP=DUR-.36
CUTL=['why','walk','line','home','back','stop','sat','front','press','first','leaks','hour','so','about','ct','clear','keep','miss','exam','worse','surg','job','left']
def L_(v,t,a,b,s1,s2='',acc=RED,y=366,ptr=None):LB(v,t,c[a]+.03 if isinstance(a,str) else a,(c[b] if isinstance(b,str) else b)-.03,s1,s2,ptr,acc,y)
def fr(L,x):return L[int(min(len(L)-1,max(0,x)))]
F=HK['f'];OFF=HK['off'];LOW=HK['low'];LOWL=HK['lowl'];BY=338          # canvas row of the belt
# ------------------------------------------------ hook
def hook(t):
    d=t*520 if t<.22 else .22*520+60*(1-math.exp(-(t-.22)*9))
    i=0 if t<.17 else 1 if t<.215 else 2 if t<.40 else 3 if t<.50 else 4 if t<.62 else 5
    im=carf(F[i],d,1. if t<.2 else 0.);k=ss(t,.78,1.10)
    if k>0:im=dis(im,mark(carf(OFF,d),OFF['mk'],1.,None if t>1.6 else lp(70,240,ss(t,.92,1.42))),k)
    q=t-.21;sh=shake(q,7);z=ss(t,.55,1.15);v,p=view(im,150+sh[0],lp(248,352,z)+sh[1],lp(1.12,1.62,z))
    if 0<=q<.30:                                                  # the belt bites: short lines off both ends
        x0,y0=p(75,BY);x1,y1=p(222,BY);r=10+90*q
        for (x,y),s in(((x0,y0),-1),((x1,y1),1)):
            for a in(-.7,0,.7):cv2.line(v,(int(x+s*math.cos(a)*r),int(y+math.sin(a)*r)),(int(x+s*math.cos(a)*(r+13)),int(y+math.sin(a)*(r+13))),(255,240,190),3)
    L_(v,t,-.12,'why','THE SEAT BELT','SAVED HER LIFE',GRN);return v
def pulse(t):return .86+.14*math.sin(t*5)
def ward_(o,t,a=1.,cy=230):im=mark(o['out'],o['mk'],a*pulse(t),hot=max(0,math.sin(t*5)));dust(im,t);return breathe(im,t,cy=cy)
def why(t):
    a,b=c['why'],c['walk'];im=dis(ward_(SIT['stare'],t,cy=330),ward_(SIT['stare2'],t,cy=330),ss(t,a+.55,a+.80));u=ss(t,a,b);v,p=view(im,lp(164,162,u),lp(284,304,u),lp(1.12,1.26,u))
    x,y=p(98,372);ring(v,x,y,int(40+2*math.sin(t*6)) if 0 else 34,t-a-1.0);L_(v,t,'why','walk','WHY IS THE DOCTOR','STARING AT IT?',RED);return v
def house(v,x,y,q):
    if q<=0:return
    k=ss(q,0,.2);r=int(34*k);cv2.circle(v,(x-20,y+44),int(4*k),INK,-1);cv2.circle(v,(x-20,y+44),int(3*k),CREAMC,-1);cv2.circle(v,(x-12,y+36),int(7*k),INK,-1);cv2.circle(v,(x-12,y+36),int(5*k),CREAMC,-1);cv2.ellipse(v,(x,y),(r+12,r),0,0,360,INK,-1);cv2.ellipse(v,(x,y),(r+9,max(0,r-3)),0,0,360,CREAMC,-1)
    if k>.9:
        cv2.fillPoly(v,[np.array([(x-20,y-1),(x,y-19),(x+20,y-1)])],(214,72,52));cv2.polylines(v,[np.array([(x-20,y-1),(x,y-19),(x+20,y-1)])],True,INK,2);cv2.rectangle(v,(x-14,y),(x+14,y+17),(120,170,226),-1);cv2.rectangle(v,(x-14,y),(x+14,y+17),INK,2);v[y+5:y+17,x-3:x+5]=(110,60,40);v[y+4:y+10,x-11:x-6]=(255,226,120)
def walk(t):
    im=ward_(SIT['home'],t,cy=330);a=c['walk'] if t<c['line'] else c['home'];q=t-a;v,p=view(im,lp(140,132,ss(q,0,1.6)),lp(300,290,ss(q,0,1.6)),1.12+.05*q)
    if t>c['home']:house(v,*p(178,158),t-c['home']-.12);L_(v,t,'home','back',"SHE'D LIKE TO",'GO HOME',BLU)
    else:L_(v,t,'walk','line','SHE WALKED AWAY','FROM THE CRASH',GRN)
    return v
def line(t):
    a=c['line'];q=t-a;im=mark(carf(OFF),OFF['mk'],pulse(t),lp(74,236,ss(q,.05,1.25)),hot=max(0,math.sin(t*5)));dust(im,t);u=ss(q,0,2.2);v,p=view(im,150,lp(346,350,u),lp(1.75,2.05,u))
    if q<1.35:x,y=p(lp(74,236,ss(q,.05,1.25)),BY-2);cv2.circle(v,(cl(x,4,VW-5),y),5,(255,226,240),-1)
    L_(v,t,'line','home','ONE DARK LINE:','HER LOWER BELLY',RED);return v
def back(t):
    a,b=c['back'],c['stop'];u=cl((t-a-.10)/(b-a-.25));s=[mark(carf(OFF),OFF['mk'],1.-ss(u,0,.25))]+[carf(F[i],-t*260 if i==0 else 0,.6 if i==0 else 0) for i in ((4,3,2,1,0) if 1 else ())];k=u*5.3;i=int(min(5,k));im=s[i];v,p=view(im,150,lp(330,250,ss(u,0,.8)),lp(1.5,1.12,ss(u,0,.8)));v=rewind(v,t,1-ss(u,.8,1));clock(v,VW-40,56,-t*2.2,24)
    for j in(0,1):x=30+j*20;P=np.array([(x+14,44),(x,56),(x+14,68)]);cv2.fillPoly(v,[P],CREAMC);cv2.polylines(v,[P],True,INK,2)
    L_(v,t,'back','stop','GO BACK TO','THAT SECOND',BLU);return v
def side(t):
    a=c['stop'];ts=c['stops']+.10;d=-(t-a)*620 if t<ts else -(ts-a)*620-40*(1-math.exp(-(t-ts)*9));q=t-c['keeps'];i=0 if q<.05 else 1 if q<.24 else 2 if q<.52 else 3
    if t>c['holds']+.30:i=4
    o=SD[i];bg=street(-d,1. if t<ts else 0.);im=bg;im[330:]=(14,14,26);im[:46]=ramp(np.clip(.4+.05*NZ2[:46],0,.9),hx('11121c 1c1e2c 292c3e 383c52'),.9);im[44:47]=INK;im[326:332]=(40,44,64);m=o['m'];im[m]=o['out'][m]
    if t>c['holds']:
        k=cv2.dilate(o['belt'].astype(np.uint8),np.ones((3,3)))>0;e=k&~o['belt'];im[e]=AMB
    sh=shake(t-ts,7) if t<c['holds'] else shake(t-c['holds']-.12,5);u=ss(t,c['keeps'],c['holds']+.3);v,p=view(im,lp(156,140,u)+sh[0],lp(238,288,u)+sh[1],lp(1.12,1.24,u))
    if 0<q and t<c['holds']+.1:
        for j in range(3):x,y=int(46-j*12-6*((t*2.2)%1)),216;chev(v,x,y,-1,0,9,AMB)
    L_(v,t,'stop','keeps','THE CAR STOPS','',RED);L_(v,t,'keeps','holds','SHE KEEPS GOING','',(230,160,30));L_(v,t,'holds','sat','THE BELT HOLDS','',GRN);return v
def xray(t):
    lo=ss(t,c['sat']+.25,c['high']+.42);im=xfront(t,lo,ss(t,c['soft'],c['soft']+.3)*(1-ss(t,c['above'],c['above']+.2)),ss(t,c['above'],c['above']+.25));u=ss(t,c['sat'],c['front']);v,p=view(im,150,lp(300,270,u),lp(1.12,1.30,u))
    if t<c['high']+.6:
        for sx in(66,234):x,y=p(sx,lp(300,250,(t*1.8)%1));chev(v,x,y,0,-1,9,AMB)
    L_(v,t,'sat','soft','IT SAT TOO HIGH','',RED);L_(v,t,'soft','above','ON THE SOFT PART','',(230,110,50),366,p(168,214));L_(v,t,'above','front','ABOVE THE','HIP BONES',GRN,366,p(206,270));return v
def sect(t):
    k=lp(.10,.34,ss(t,c['bet'],c['sq'])) if t<c['sq'] else lp(.34,1.,ss(t,c['sq'],c['sq']+.42))
    hot='belt' if t<c['spine'] else 'spine' if t<c['bet'] else 'loop';im=section(t,k,hot);q=t-c['sq']-.36;sh=shake(q,4);v,p=view(im,*keys(t,[(c['front'],(122,262,1.12)),(c['spine'],(121,262,1.12)),(c['bet'],(132,262,1.16)),(c['loop'],(116,268,1.34)),(c['sq'],(112,270,1.40)),(c['press'],(106,272,1.62))]));v=np.roll(v,(int(sh[1]),int(sh[0])),(0,1))
    if t>c['sq'] and t<c['press']:
        for j in range(2):x,y=p(lp(30,40,.5+.5*math.sin(t*9))+j*13-6,261);chev(v,x,y,1,0,9,AMB)
    L_(v,t,'front','spine','BELT IN FRONT','',(230,160,30),366,p(16,282));L_(v,t,'spine','bet','SPINE BEHIND','',BLU,366,p(196,292));L_(v,t,'bet','sq','IN BETWEEN:','A LOOP OF BOWEL',RED,366,p(int(PX(.095)),330));L_(v,t,'sq','press','SQUEEZE A','CLOSED TUBE',RED);return v
def pain(t):
    """0..1"""
    if t<c['leaks']:return .10
    if t<c['hour']:return .10
    return lp(.12,.86,ss(t,c['hour']+.1,c['so']-.15)) if t<c['so'] else 1.
def close(t):
    if t<c['first']:
        s=ss(t,c['press']+.05,c['press']+.62);sp=ss(t,c['split'],c['split']+.10);lk=0.;s2=s-.0;im,h=closed(t,s2,sp);z=ss(t,c['just']-.05,c['just']+.45);sh=shake(t-c['split'],6);v,p=view(im,lp(150,h[0],z)+sh[0],lp(262,h[1]-14,z)+sh[1],lp(1.12,2.1,z));bar(v,'PRESSURE',lp(.12,1.,s)*(1-.35*ss(t,c['split'],c['just'])),7,y=34)
        L_(v,t,'press','wall','PRESSURE JUMPS','',RED);L_(v,t,'wall','just','THE WALL','CAN SPLIT',RED)
        if t>c['just']:x,y=p(*h);ring(v,x,y,34,t-c['just']-.25);L_(v,t,'just','first','A TINY HOLE','',RED)
        return v
    a=c['leaks'];s=lp(.75,.45,ss(t,a,a+.8));im,h=closed(t,s,1.,1.9,1.,a-.5);u=t-a;v,p=view(im,lp(h[0],h[0]-6,u),lp(h[1]+14,h[1]+20,u),lp(1.9,1.72,u));bar(v,'PAIN',pain(t),9);L_(v,t,'leaks','hour','BUT IT LEAKS','',(230,160,30));return v
def lie(t):
    if t<c['leaks']:
        a=c['first'];im=ward_(PN[0],t,cy=350);v,p=view(im,lp(140,132,ss(t,a,a+1.4)),lp(300,318,ss(t,a,a+1.4)),lp(1.14,1.30,ss(t,a,a+1.4)));bar(v,'PAIN',.10,9);clock(v,VW-38,92,.05+.02*(t-a),22);L_(v,t,'first','leaks','AT FIRST IT','HARDLY HURTS',GRN);return v
    a,b=c['hour'],c['so'];u=cl((t-a)/(b-a));i=0 if u<.18 else 1 if u<.42 else 2 if u<.70 else 3;im=ward_(PN[i],t,1. if i==0 else 0.,cy=350);z=ss(t,a,b);v,p=view(im,lp(140,112,z),lp(304,306,z),lp(1.14,1.42,z));bar(v,'PAIN',pain(t),9);clock(v,VW-38,92,.1+ss(u,0,1)*5.2,22)
    L_(v,t,'hour','climbs','HOUR BY HOUR','',(230,160,30));L_(v,t,'climbs','so','THE PAIN CLIMBS','',RED);return v
def notjust(t):
    a=c['so'];im=mark(carf(OFF),OFF['mk'],pulse(t),hot=max(0,math.sin(t*5)));dust(im,t);v,p=view(im,150,344,1.75+.10*(t-a));B=card(v,t-a,"IT'S JUST",'A BRUISE',48);cross(v,t-c['so']-.62,*B);x,y=p(152,BY);k=ss(t,a+.8,a+1.1)
    if k>0:cv2.ellipse(v,(x,y),(int(118+3*math.sin(t*7)),int(34+2*math.sin(t*7))),0,0,360*k,INK,6);cv2.ellipse(v,(x,y),(int(118+3*math.sin(t*7)),int(34+2*math.sin(t*7))),0,0,360*k,AMB,3)
    return v
def ppl(t):
    a=c['about'];im=eight(t,a,c['about']+.62);v,p=view(im,150,lp(250,254,ss(t,a,c['ct'])),1.115);L_(v,t,a+.02 if 0 else 'about','have','ABOUT 1 IN 8','WITH THIS MARK',RED);L_(v,t,'have','ct','HAVE AN','INJURED BOWEL',RED);return v
def scan(t):
    if t<c['clear']:
        a=c['ct'];q=cl((t-a)/(c['clear']-a-.05));im=fr(CTR,q*6)['out'].copy();r=int(t*24)%12
        dust(im,t);v,p=view(im,lp(142,160,q),lp(246,238,q),lp(1.12,1.24,q));L_(v,t,'ct','clear','GET A CT','',BLU);return v
    a=c['clear'];v=ctview(t,cl((t-a+.05)/.34),1+.05*(t-a));bx=t-a-.40
    if bx>0:cv2.circle(v,(VW-44,62),19,INK,-1);cv2.circle(v,(VW-44,62),17,(20,130,108),-1);tick(v,VW-45,62,bx/.2,(230,255,240),1.)
    L_(v,t,'clear','keep','IT LOOKS CLEAR?','',GRN);return v
def keep(t):
    a=c['keep'];im=ward_(PN[0],t,cy=350);u=ss(t,a,c['miss']);v,p=view(im,lp(150,132,u),lp(262,300,u),lp(1.12,1.24,u));clock(v,VW-40,58,.4+(t-a)*1.6,24);L_(v,t,'keep','miss','KEEP HER ANYWAY','',RED);return v
def miss(t):
    a=c['miss'];im=five(t,a+.05,c['misses']+.42,c['misses']+.40);v,p=view(im,150,232,1.115);L_(v,t,'miss','misses','THE FIRST SCAN','',BLU);L_(v,t,'misses','exam','MISSES ABOUT','1 IN 5',RED);return v
PRS=[('exam',.28),('again',.12),('again2',.12)]
def press(t):
    b=0.
    for n,o in PRS:q=t-c[n]-o;b=max(b,ss(q,-.16,.02)*(1-ss(q,.18,.36)))
    return b
def exam(t):
    b=press(t);im=ward_(fr(LYE,b*2.99),t,cy=400);a=c['exam'];u=ss(t,a,c['worse']);v,p=view(im,lp(138,124,u),lp(286,318,u),lp(1.14,1.40,u));n=sum(t>c[n]+o for n,o in PRS);clock(v,40,56,.6+n*1.0+.25*(t-a),24)
    if b>.4:
        x,y=p(150,364)
        for j in(-1,1):chev(v,x+j*44,y-34,0,1,8,AMB)
    L_(v,t,'exam','again','EXAMINE','THAT BELLY',BLU);L_(v,t,'again','again2','AGAIN','',(230,160,30));L_(v,t,'again2','worse','AND AGAIN','',(230,110,50));return v
def worse(t):
    a=c['worse'];im=ward_(PN[3],t,0.,cy=350);v,p=view(im,112,304,1.42+.12*(t-a));bar(v,'PAIN',lp(.72,1.,ss(t,a,a+.35)),9);edge(v,(200,40,56)) if t>a+.1 else None;L_(v,t,'worse','surg','GETTING WORSE?','',RED);return v
def surg(t):
    a=c['surg'];k=ss(t,a+.12,a+.55);im=dis(SUR['off'],SUR['on'],k);im=u8(im);dust(im,t,20,5);im=breathe(im,t,cy=380,a=1);u=ss(t,a,c['job']);v,p=view(im,150,lp(238,246,u),lp(1.12,1.2,u));L_(v,t,'surg','what','SHE NEEDS','SURGERY',RED)
    if t>c['what']:B=card(v,t-c['what'],'THE SCAN','LOOKED CLEAR',300);cross(v,t-c['what']-.42,*B)
    return v
def job(t):
    a=c['job'];q=t-a;i=0 if q<.16 else 1 if q<.22 else 2;im=carf(LOW[i] if q<.5 else dict(LOW[2]));sh=shake(q-.22,6);u=ss(q,.2,1.0);v,p=view(im,150+sh[0],lp(318,350,u)+sh[1],lp(1.22,1.52,u))
    if q>.45:
        x,y=p(150,366);tick(v,VW//2,70,(q-.45)/.2,MINT,1.8)
        for sx in(-1,1):chev(v,x+sx*52,y+42,0,-1,8,MINT)
    L_(v,t,'job','left','THE BELT','DID ITS JOB',GRN);return v
def left(t):
    a=c['left'];q=t-a;b=carf(OFF);im=mark(b,OFF['mk'],1.,lp(74,236,ss(q,.05,.70)),hot=max(0,math.sin(t*5)))
    e=ss(t,LOOP-.12,LOOP+.30)
    if e>0:im=dis(im,carf(F[0],0,1.),e)
    dust(im,t);z=ss(t,LOOP-.35,DUR-.03);u=ss(q,0,1.6);v,p=view(im,150,lp(lp(344,350,u),248,z),lp(lp(1.66,2.0,u),1.12,z))
    if t>c['read'] and z<.05:x,y=p(152,BY);w=ss(t,c['read'],c['read']+.3);cv2.ellipse(v,(x,y),(int(124+3*math.sin(t*7)),int(38+2*math.sin(t*7))),0,0,360*w,INK,6);cv2.ellipse(v,(x,y),(int(124+3*math.sin(t*7)),int(38+2*math.sin(t*7))),0,0,360*w,AMB,3)
    L_(v,t,'left','read','THEN IT LEFT','A MESSAGE',RED);L_(v,t,'read',DUR-.30,'READ IT','',RED);return v
SC_=[('why',hook),('walk',why),('line',walk),('home',line),('back',walk),('stop',back),('sat',side),('front',xray),('press',sect),('first',close),('leaks',lie),('hour',close),('so',lie),('about',notjust),('ct',ppl),('keep',scan),('miss',keep),('exam',miss),('worse',exam),('surg',worse),('job',surg),('left',job)]
def frame(t):
    for k,f in SC_:
        if t<c[k]:v=f(t);break
    else:v=left(t)
    return cuts(np.ascontiguousarray(v),t,C,CUTL)
if __name__=='__main__':main('beltmark',frame,DUR,sys.argv)
