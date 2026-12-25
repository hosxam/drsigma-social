"""Fava beans, G6PD deficiency: the cells with no shield."""
import sys;sys.path[:0]=['/home/claude/px/vid/noshield','/home/claude/px']
import scen
globals().update({k:v for k,v in vars(scen).items() if not k.startswith("__")})
C,DUR=cues('noshield',dict(fri=('on friday',0,-.10),plate=('a big',0,-.12),now=('now his eyes',0,-.10),yel=('yellow',0,-.05),what=('what did',0,-.06),here=('heres one',0,-.12),carry=('it carries',0,-.05),rust=('and oxygen',0,-.08),rusty=('things rust',0,-.05),has=('so it has',0,-.10),enz=('an enzyme',0,-.08),his=('his is',0,-.12),weak=('weak',0,-.04),born=('he was born',0,-.05),norm=('on a normal',0,-.10),nob=('nobody',0,-.05),then=('then come',0,-.10),work=('they work',0,-.08),fren=('his friends',0,-.10),shrug=('shrug',0,-.03),cant=('his cant',0,-.08),pigm=('the red pigment',0,-.09),clump=('clumps',0,-.05),spl=('the spleen',0,-.10),bites=('bites',0,-.20),burst=('and they',0,-.10),pop=('burst',0,.0),spill=('all that',0,.10),turny=('turns yellow',0,-.04),skin=('in his skin',0,-.10),urine=('and it turns',0,-.10),dark=('dark',0,-.05),tea=('like tea',0,-.08),hep=('so it isnt',0,-.10),isnt=('isnt',0,-.02),count=('but he needs',0,-.10),today=('today',0,-.04),test=('the enzyme',0,-.10),normal=('normal',1,-.05),dont=('dont believe',0,-.08),gone=('the weakest',0,-.10),gone2=('gone',0,-.10),young=('youre testing',0,-.08),surv=('survived',0,-.04),again=('test again',0,-.10),weeks=('several',0,-.05),nob2=('from now',0,.08),nofava=('no fava',0,-.05),med=('and check',0,-.10),newm=('new medicine',0,-.04),fine=('the beans were',0,-.10),shi=('his shield',0,-.10),wasnt=('wasnt',0,-.04)),tail=1.0)
c=C;LOOP=DUR-.62
AMB=(236,150,40);GRNN=(20,150,110);CYA=(50,140,230);PUR=(140,80,190)
def LB(v,t,a,b,s1,s2='',acc=RED,y=None,ptr=None):label(v,t,a,b,s1,s2,26,(366 if s2 else 392) if y is None else y,ptr,acc)
def RC(t):return k1(t,[(0,1),(c['burst'],1),(c['pop']+.5,.86),(c['skin'],.76),(99,.75)])
def YL(t):return k1(t,[(0,.0),(c['spill'],.0),(c['skin'],.45),(c['urine'],.80),(99,.80)])
MX,MY=148,280
def face(im,q,yk,t,ks=None,dy=0):paste(im,yel(q[0],HK[q[0]],yk,ks),1.0*math.sin(t*1.4),dy+1.2*math.sin(t*2.2))
def hook(q):
    """q seconds from the first frame (negative at the end of the loop)"""
    im=SOFT.copy();steam(im,q,150,470,7,h=150,w=110);j='j4' if q<.20 else 'j3' if q<.27 else 'j2' if q<.32 else 'j1' if q<.37 else 'c1' if int(q*7)%2 else 'c0';yk=ss(q,.32,.62);face(im,(j,),yk,q,ks=.75*yk)
    u=ss(q,-.62,.16);x,y=lp(-60,MX,u),lp(MY+70,MY+2,u)
    if q>.36:o=ss(q,.36,.75);x,y=lp(MX,-90,o),lp(MY+2,MY+70,o)
    if q>=.08:y-=11*ss(q,.06,.20)*(1-ss(q,.35,.45))
    s=SP['full' if q<.30 else 'empty'];o=im.copy();paste(o,s,x-169,y-57)
    if .10<q<.36:                                                 # the bowl of the spoon slips behind the lips
        k=np.zeros((H,W),bool);k[:, :int(lp(MX+40,MX-8,ss(q,.10,.30)))]=True;im[k]=o[k]
    else:im=o
    if yk>0 and q<1.2:
        r=10+70*ss(q,.34,.8);a=1-ss(q,.5,.95)
        for ex in(103,169):
            for i in range(8):
                g=i*math.pi/4+.4;p0,p1=(ex+r*.45*math.cos(g),216+r*.45*math.sin(g)),(ex+(r*.45+9*a)*math.cos(g),216+(r*.45+9*a)*math.sin(g))
                if a>.1:ln(im,p0,p1,(255,226,80),2)
    return im
def frame(t):
    t=float(t);cutl=['fri','plate','now','here','rust','has','his','norm','then','work','fren','pigm','spl','bites','burst','skin','urine','hep','count','test','gone','again','nob2','med','fine','shi']
    if t<c['fri'] or t>=LOOP:
        q=t if t<c['fri'] else t-DUR;im=hook(q);v,p=vw(im,*keys(q,[(-.62,(150,250,1.14)),(0,(149,250,1.20)),(.32,(147,248,1.30)),(.9,(142,236,1.62))]));LB(v,t,.04,c['fri']-.02,"HE'S SIX",'',AMB)
    elif t<c['plate']:
        a=c['fri'];u=(t-a)*1.1;E=TB['eat'];k=.5-.5*math.cos(u*2*math.pi/1.5);im=table(t,E[int(round(k*(len(E)-1)))],TB['f1' if t%2<1 else 'f0'],0);v,p=vw(im,*keys(t,[(a,(150,250,1.13)),(c['plate'],(120,262,1.32))]));calmini(v,t-a);LB(v,t,a+.04,c['plate']-.02,'ON FRIDAY','',AMB,40)
    elif t<c['now']:
        a,b=c['plate'],c['now'];im=cloth(0,20);u=(t-a)/(b-a);lv=min(4,int(u*4.9));shadow(im,160,300,150,80,.75);q=BO['b'][lv];paste(im,q,10,150);steam(im,t,150,230,8)
        ph=(u*4.9)%1;d=math.sin(math.pi*ph);sx,sy=lp(-40,150,d),lp(330,250,d);paste(im,SP['full' if ph>.5 else 'empty'],sx-169,sy-57-(24 if ph>.5 else 0)*d)
        v,p=vw(im,*keys(t,[(a,(150,255,1.13)),(b,(150,262,1.34))]));LB(v,t,a+.05,b-.03,'A BIG PLATE','OF FAVA BEANS',GRNN)
    elif t<c['here']:
        a,b=c['now'],c['what'];im=SOFT.copy();g='e0' if t<b-.35 else 'e1' if t<b+.25 else 'e2' if t<b+.55 else 'e0';yk=.25+.75*ss(t,a+.1,c['yel']+.15);paste(im,yel(g,EY[g],yk,.70*yk),0,1.5*math.sin(t*2));v,p=vw(im,*keys(t,[(a,(150,235,1.13)),(c['yel'],(150,232,1.22)),(b+.45,(150,232,1.24)),(c['here'],(EYX,EYYY,5.4))]));LB(v,t,a+.05,b-.03,'NOW HIS EYES','ARE YELLOW',YE);LB(v,t,b+.02,c['here']-.10,'WHAT DID','THE BEANS DO?',RED)
    elif t<c['rust']:
        a,b=c['here'],c['carry'];im=plasma(t,n=18);x=lp(60,150,ss(t,a-.1,a+.7));hero(im,x,248+3*math.sin(t*2),lp(.6,1.02,ss(t,a-.1,a+.7)),t)
        for i in range(9):
            k=ss(t,b-.05+i*.09,b+.30+i*.09)
            if k<=0:continue
            g=i*2.4+t*.35;R=lp(230,34+34*((i*7)%3)/2,k);oxy(im,x+R*math.cos(g),248+R*.92*math.sin(g),7)
        v,p=vw(im,*keys(t,[(a,(150,250,1.9)),(a+.6,(150,250,1.22)),(c['rust'],(150,250,1.34))]));LB(v,t,a+.05,b-.03,'ONE OF HIS','RED CELLS',RED);LB(v,t,b+.02,c['rust']-.03,'IT CARRIES OXYGEN','ALL DAY',CYA)
    elif t<c['has']:
        a,b=c['rust'],c['rusty'];im=rp(.40+.10*_n1[:H,100:400]+.25*np.exp(-(((X-120)/110)**2+((Y-200)/140)**2)),hx('0a1a26 12303e 1c4854 2a626a 40807e 64a094'));k=ss(t,a+.35,c['has']-.15)*1.5-.05;q=KY;shadow(im,170,310,120,150,.45);q=dict(q,im=rusted(k));dy=-10+3*math.sin(t*2.2);paste(im,q,0,dy)
        r=np.random.default_rng(6)
        for i in range(26):
            t0=a-.3+i*.055;u=cl((t-t0)/.45);x1,y1=lp(196,92,i/26)+r.uniform(-16,16),lp(110,380,i/26)+r.uniform(-14,14);g=r.uniform(0,6.28)
            if 0<u<1:oxy(im,lp(x1+180*math.cos(g),x1,u),lp(y1+180*math.sin(g),y1,u),6)
            elif u>=1 and t-t0<.85:rustp(im,x1,y1,5*(1-(t-t0-.45)/.4)+1,t,i)
        for i in range(24):                                      # flakes
            p_=(t*.7+i/24)%1
            if k>i/24:im[int(260+220*p_)%H,int(90+130*((i*.37)%1)+6*math.sin(t*3+i))%W]=(214,110,50)
        v,p=vw(im,*keys(t,[(a,(150,240,1.14)),(c['has'],(144,246,1.38))]));LB(v,t,a+.05,c['has']-.03,'OXYGEN MAKES','THINGS RUST',RUST)
    elif t<c['his']:
        a,b=c['has'],c['enz'];im=plasma(t,n=16);pw=ss(t,a+.10,a+.75);halo(im,150,245,135,(60,140,240),.28*pw);hero(im,150,245,.92,t)
        if pw<1:                                                  # plates fly in
            for i in range(26):
                g=i*2.399;R=lp(260,92,ss(t,a-.05+i*.012,a+.40+i*.012));q=SH['weak'][0];x,y=150+R*math.cos(g),245+R*math.sin(g);cv2.circle(im,(int(x),int(y)),8,(6,22,70),-1);cv2.circle(im,(int(x),int(y)),6,(86,168,250),-1);cv2.circle(im,(int(x)-2,int(y)-2),2,(230,246,255),-1)
        shield(im,150,245,1.02,t,pw)
        r=np.random.default_rng(2)
        for i in range(12):                                       # oxidant sparks bounce off
            u=(t*.9+i/12)%1;g=i*2.1;R=lp(230,112,u/.6) if u<.6 else lp(112,170,(u-.6)/.4)
            if t>a+.8:rustp(im,150+R*math.cos(g+(.3 if u>.6 else 0)),245+R*math.sin(g+(.3 if u>.6 else 0)),6,t,i)
        v,p=vw(im,*keys(t,[(a,(150,250,1.14)),(b,(150,250,1.22)),(c['his'],(150,250,1.13))]));LB(v,t,a+.05,b-.03,'SO IT HAS','A SHIELD',CYA);LB(v,t,b+.02,c['his']-.03,'AN ENZYME','G6PD',CYA)
    elif t<c['norm']:
        a,b=c['his'],c['born'];im=two(t,1.,.85+.15*math.sin(t*5));v,p=vw(im,*keys(t,[(a,(150,232,1.13)),(b-.05,(152,238,1.15)),(b+.35,(176,268,1.30)),(c['norm'],(178,272,1.34))]));tags(v,p);LB(v,t,a+.05,b-.03,'HIS IS WEAK','',RED,30);LB(v,t,b+.02,c['norm']-.03,'HE WAS BORN','THAT WAY',RED)
    elif t<c['then']:
        a,b=c['norm'],c['nob'];s=blink3(t);im=table(t,TB[('s0','s1','sb')[s]],TB[('f0','f1','f0')[s]],None);v,p=vw(im,*keys(t,[(a,(150,250,1.13)),(c['then'],(150,240,1.20))]));LB(v,t,a+.05,b-.03,'ON A NORMAL DAY','',GRNN);LB(v,t,b+.02,c['then']-.03,'NOBODY','WOULD KNOW',GRNN)
    elif t<c['work']:
        a=c['then'];im=plasma(t,n=12)
        for i in range(9):
            u=ss(t,a-.25+i*.05,a+.30+i*.05);x,y=40+((i*97)%230),lp(-90,80+((i*61)%330),u);q=BE[(int(t*9)+i*3)%12];st(im,q,x+3*math.sin(t*2+i),y,.50 if i%3 else .74)
            for j in range(4):g=t*2+j*1.57+i;rustp(im,x+46*math.cos(g)*(.6+.4*u),y+40*math.sin(g)*(.6+.4*u),4+j%2,t,j) if u>.8 else 0
        v,p=vw(im,*keys(t,[(a,(150,250,1.13)),(c['work'],(150,250,1.24))]));LB(v,t,a+.05,c['work']-.03,'THEN COME','THE BEANS',GRNN);hud(v,RC(t),YL(t),t)
    elif t<c['fren']:
        a=c['work'];im=plasma(t,n=8,wall=False);k=ss(t,a+.35,a+.70);x,y=lp(150,172,k),lp(235,196,k);rot=lp(0,112,k);q=BT['full'] if k<.02 else BT['full'];z=1.05+.0*k
        r=np.random.default_rng(8);mx,my=x-math.sin(math.radians(rot))*88,y-math.cos(math.radians(rot))*88
        for i in range(90):
            t0=a+.62+i*.0095;w=t-t0
            if w>0:
                sx,sy=r.uniform(-90,-14),r.uniform(-20,40);px,py=mx+sx*w*1.3,my+sy*w+190*w*w*1.4+4;rustp(im,px,py,2+((i*7)%5),t,i)
        co=t-(a+.18);qf=dict(BT['full'])
        st(im,NOCORK if co>0 else qf,x,y,z,rot=rot)
        if co>0:st(im,BT['cork'],150+60*co*2,130-250*co+420*co*co,1.05,rot=co*400)
        v,p=vw(im,*keys(t,[(a,(150,240,1.14)),(c['fren'],(140,262,1.30))]));LB(v,t,a+.05,c['fren']-.03,'THEY WORK LIKE','RUST IN A BOTTLE',RUST);hud(v,RC(t),YL(t),t)
    elif t<c['pigm']:
        a,b=c['fren'],c['cant'];wk=(1-ss(t,b+.02,b+.42))*(.8+.2*math.sin(t*9));im=two(t,1.,wk,rust=ss(t,a-.05,a+.4),dead=ss(t,b+.2,b+.5));v,p=vw(im,*keys(t,[(a,(130,226,1.20)),(b-.08,(122,214,1.40)),(b+.22,(184,296,1.42)),(c['pigm'],(190,302,1.55))]));tags(v,p);LB(v,t,a+.05,b-.03,"HIS FRIEND'S",'SHRUG IT OFF',CYA);LB(v,t,b+.02,c['pigm']-.03,"HIS CAN'T",'',RED,88);hud(v,RC(t),YL(t),t)
    elif t<c['spl']:
        a=c['pigm'];im=plasma(t,n=10);k=ss(t,a+.05,c['clump']+.40);hero(im,150,245,1.08,t,clump=max(.02,k),tint=(1-.16*k,1-.22*k,1-.16*k))
        for i in range(8):g=i*.785+t*.6;rustp(im,150+116*math.cos(g),245+112*math.sin(g),7,t,i)
        v,p=vw(im,*keys(t,[(a,(150,250,1.18)),(c['spl'],(150,250,1.46))]));LB(v,t,a+.05,c['spl']-.03,'THE RED PIGMENT','CLUMPS',PUR,ptr=p(139,303) if t>c['clump']+.1 else None);hud(v,RC(t),YL(t),t)
    elif t<c['bites']:
        a=c['spl'];im=glassb(t,sp=1);v,p=vw(im,*keys(t,[(a,(150,262,1.5)),(a+.2,(152,270,1.7)),(c['bites'],(170,293,4.6))]));LB(v,t,a+.05,c['burst']-.03,'THE SPLEEN','TAKES BITES',PUR);hud(v,RC(t),YL(t),t)
    elif t<c['burst']:
        a=c['bites'];im=sieve(t,(t-a)/(c['burst']-a));v,p=vw(im,*keys(t,[(a,(150,250,1.13)),(c['burst'],(150,276,1.24))]));LB(v,t,c['spl']+.05,c['burst']-.03,'THE SPLEEN','TAKES BITES',PUR);hud(v,RC(t),YL(t),t)
    elif t<c['skin']:
        a,b=c['burst'],c['pop'];w=ss(t,c['turny']-.25,c['skin']+.1);im=plasma(t,warm=.62*w,n=8)
        for i,(x,y,s,d,kd) in enumerate(((150,235,.98,.0,'bite3'),(62,120,.42,.16,'bite2'),(244,140,.46,.26,'bite1'),(70,392,.42,.36,'bite1'),(236,376,.40,.48,'bite2'))):
            q=t-b-d
            if q<0:hero(im,x,y+2*math.sin(t*3+i),s*(1+.10*ss(q,-.25,0)),t,kd,clump=1. if i==0 else 0)
            elif q<.7:puff(im,x,y,q/.7,80*s,22 if i else 34,i)
        if t>b:pig(im,t,int(230*ss(t,b,b+.7)),w,sp=lp(40,190,ss(t,b,b+.9)))
        v,p=vw(im,*keys(t,[(a,(150,240,1.32)),(b,(150,240,1.24)),(c['skin'],(150,250,1.13))]));LB(v,t,a+.05,c['spill']-.03,'AND THEY','BURST',RED);LB(v,t,c['spill']+.0,c['turny']-.03,'SPILLED PIGMENT','',RED);LB(v,t,c['turny'],c['urine']+0,'IT TURNS YELLOW','IN HIS SKIN',YE);hud(v,RC(t),YL(t),t)
    elif t<c['urine']:
        a=c['skin'];k=ss(t,a,c['urine']-.15);im=SOFT.copy();paste(im,HK['c0' if False else 'j0'],0,-26+1.2*math.sin(t*2));q=yel('j0',HK['j0'],1.,1.);K=im.copy();paste(K,q,0,-26+1.2*math.sin(t*2));yf=lp(460,60,k);m=(Y+14*np.sin(X/13+t*4)+40*(TL[:H,:W]-.5))>yf;im[m]=K[m]
        r=np.random.default_rng(3)
        for i in range(40):
            x,y=r.uniform(20,280),yf+r.uniform(-26,26)
            if 60<y<470:cv2.circle(im,(int(x),int(y)),2,(255,220,70),-1)
        v,p=vw(im,150,250,lp(1.14,1.24,k));LB(v,t,c['turny'],c['urine']-.03,'IT TURNS YELLOW','IN HIS SKIN',YE);hud(v,RC(t),YL(t),t)
    elif t<c['hep']:
        a,b=c['urine'],c['tea'];im=lab();im[404:]=im[404:];mx=ss(t,a+.15,c['dark']+.35);s=ss(t,b-.15,b+.15);cx=lp(150,96,s);shadow(im,cx+12,424,74,18,.7);cup(im,cx,420,lp(118,100,s),mx,t)
        if s>0:istikan(im,lp(380,206,s),420,84,t);steam(im,t,206,300,6,h=80,w=22)
        v,p=vw(im,*keys(t,[(a,(150,330,1.35)),(b-.1,(150,330,1.42)),(b+.2,(152,326,1.18)),(c['hep'],(152,328,1.24))]));LB(v,t,a+.05,b-.03,'IT TURNS','HIS URINE DARK',AMB,84);LB(v,t,b+.02,c['hep']-.03,'LIKE TEA','',AMB,84);hud(v,RC(t),YL(t),t)
    elif t<c['count']:
        a=c['hep'];im=rp(.34+.09*_n1[:H,40:340]+.34*np.exp(-(((X-150)/120)**2+((Y-280)/120)**2)),hx('06161c 0a262e 103a42 1a5258 2a6c6e 448a86 6eaca2'));q=OR['li'];s=1+.015*math.sin(t*4);st(im,q,150,290,.98*s)
        r=np.random.default_rng(4)
        for i in range(44):
            u=(t*.75+i/44)%1;y0=r.uniform(170,420);x=lp(-10,118+r.uniform(-20,60),u);y=lp(y0,280+r.uniform(-30,30),u)
            if u<.9:cv2.circle(im,(int(x),int(y)),4,(90,60,10),-1);cv2.circle(im,(int(x),int(y)),3,YE,-1)
        v,p=vw(im,*keys(t,[(a,(150,262,1.14)),(c['count'],(150,262,1.22))]));bx=card(v,t-a+.04,"IT'S",'HEPATITIS',82);cross(v,t-c['isnt']-.30,*bx);LB(v,t,c['isnt']+.28,c['count']-.03,'NOT HEPATITIS','',GRNN)
    elif t<c['test']:
        a=c['count'];im=lab();rack(im);k=ss(t,a-.05,a+.30);y=lp(-10,216,k);f=ss(t,a+.05,a+.9);tubef(im,150,y,f,t)
        rack(im,True);v,p=vw(im,*keys(t,[(a,(150,250,1.13)),(c['test'],(150,250,1.30))]));hud(v,RC(t),YL(t),t);LB(v,t,a+.05,c['test']-.03,'HE NEEDS A','BLOOD COUNT',RED);q=ss(t,c['today']-.03,c['today']+.12)
        if q>0:w=int(118*(1+.5*(1-q)));chip(v,204,96+4*0,'TODAY',(206,34,46))
    elif t<c['gone']:
        a,b=c['test'],c['dont'];im=lab();rack(im);tubef(im,62,250,1.,t,.8);rack(im,True);v,p=vw(im,*keys(t,[(a,(150,250,1.13)),(b,(150,250,1.18)),(c['gone'],(150,250,1.26))]));v=(v*.72).astype(np.uint8);sx,sy=shake(t-b-.05,5);h=190*ss(t,a+.02,a+.62);v[70:92,24:246]=(30,40,58);v[72:90,26:244]=(120,140,156);v[78:84,30:240]=(14,18,30);slip(v,32+int(sx),84+int(sy),max(2,h),'NORMAL' if t>c['normal']-.05 else None);tk=t-c['normal']-.10
        if tk>0 and t<b:tick(v,214,250,tk,1.3)
        if t>b:q=ss(t,b,b+.12);stampx(v,212,238,'?',(214,36,48),lp(1.7,1.,q)+.05*math.sin(t*9),34)
        LB(v,t,a+.05,b-.03,'THE ENZYME TEST','COMES BACK NORMAL',GRNN);LB(v,t,b+.02,c['gone']-.03,"DON'T BELIEVE",'IT YET',RED)
    elif t<c['again']:
        a,b=c['gone'],c['young'];im=intube(t,ss(t,a+.45,c['gone2']+.30),ss(t,b-.1,b+.4));v,p=vw(im,*keys(t,[(a,(150,250,1.12)),(c['gone2'],(150,250,1.2)),(b+.2,(150,250,1.2)),(c['again'],(150,262,1.42))]));LB(v,t,a+.05,b-.03,'THE WEAKEST CELLS','ARE GONE',RED,30);LB(v,t,b+.02,c['surv']-.03,"YOU'RE TESTING",'THE YOUNG ONES',CYA,30);LB(v,t,c['surv'],c['again']-.03,'THE ONES','THAT SURVIVED',CYA,30)
    elif t<c['nob2']:
        a,b=c['again'],c['weeks'];im=lab();v,p=vw(im,150,250,1.14+.03*math.sin(t));v=(v*.62).astype(np.uint8);u=(t-a)/(b+.08-a)*4;i=int(min(3,u));f=cl(u-i);calpage(v,30,70,210,190,0,28,'WEEKS LATER' if u>=3 else 'WEEKS');calpage(v,30,70,210,190,0,int(28*min(1,f*1.6)) if u<4 else 28,'WEEKS LATER' if i==3 else 'WEEKS')
        for j in range(3):                                         # torn pages fall away
            w=t-(a+(j+1)*(b+.08-a)/4)
            if 0<w<.6:page(v,135+120*w*(1 if j%2 else -1),170+60*w+700*w*w,w*200*(1 if j%2 else -1))
        q=t-(b+.02)
        if q>0:slip(v,32,int(lp(480,150,ss(q,0,.22))),190,'LOW',rc=(206,34,46)) if True else 0
        LB(v,t,a+.05,b-.03,'TEST AGAIN','',CYA);LB(v,t,b,c['nob2']-.03,'IN SEVERAL WEEKS','',CYA)
    elif t<c['med']:
        a,b=c['nob2'],c['nofava'];k=ss(t,b,b+.6);im=cloth(0,60);x,y=lp(150,174,k),lp(262,196,k);shadow(im,x+10,y+36,150,80,.7);paste(im,BO['b'][0],x-140,y-112);sx,sy=lp(-30,x-116,ss(t,a+.1,b)),lp(380,y+40,ss(t,a+.1,b));paste(im,SP['empty'],sx-150,sy-57)
        if k>0:
            for i in range(5):yy=int(300+i*12);ln(im,(60+i*9,yy-10*k),(60+i*9+34*k,yy-44*k),(255,240,214),2)
        v,p=vw(im,150,250,1.13);X0,Y0=p(x,y);q=t-b-.35
        if q>0:
            r=int(lp(150,92,ss(q,0,.15)));cv2.circle(v,(X0,Y0),r,(60,6,16),14);cv2.circle(v,(X0,Y0),r,(226,34,52),9);d=int(r*.7);cv2.line(v,(X0-d,Y0-d),(X0+d,Y0+d),(60,6,16),14);cv2.line(v,(X0-d,Y0-d),(X0+d,Y0+d),(226,34,52),9)
        LB(v,t,a+.05,b-.03,'FROM NOW ON','',RED);LB(v,t,b+.02,c['med']-.03,'NO FAVA BEANS','',RED)
    elif t<c['fine']:
        a=c['med'];im=lab();k=Y>290;im[k]=rp(.55-.0016*(Y-290)+.04*np.sin((X+t*90)/9),hx('141a30 26304e 3c4a6c 5a6c8e 8496b2'))[k];im[288:291]=(220,232,240)
        g=(t-a)/.44;sg=int(g)+ss(g%1,.62,1.)
        for i,n in enumerate(('box','strip','cap','box')):
            x=137+(sg-i)*200;q=MI[n]
            if -120<x<420:shadow(im,x+8,300,80,18,.6);st(im,q,x,250,.62 if n!='cap' else .8)
        v,p=vw(im,150,250,1.14);cx,cy,R=135,214,74;Z=cv2.resize(v[cy-R//2:cy+R//2+38,cx-R//2:cx+R//2],(R*2,int((R+38)*2)),interpolation=0);yy,xx=np.mgrid[-R:R,-R:R];mk=xx**2+yy**2<(R-6)**2;w=v[cy-R+26:cy+R+26,cx-R:cx+R];w[mk]=Z[38:38+2*R][mk];cy+=26;cv2.line(v,(cx+52,cy+52),(cx+100,cy+100),(20,20,40),20);cv2.line(v,(cx+52,cy+52),(cx+100,cy+100),(60,130,230),13);cv2.circle(v,(cx,cy),R-3,(20,24,44),10);cv2.circle(v,(cx,cy),R-3,(206,220,234),6)
        LB(v,t,a+.05,c['fine']-.03,'CHECK EVERY','NEW MEDICINE',CYA)
    elif t<c['shi']:
        a=c['fine'];im=cloth(0,20);shadow(im,160,290,150,80,.75);paste(im,BO['b'][0],10,140);steam(im,t,150,220,8);v,p=vw(im,*keys(t,[(a,(150,250,1.4)),(c['shi'],(150,250,1.18))]));tick(v,204,120,t-a-.55,2.0);LB(v,t,a+.05,c['shi']-.03,'THE BEANS','WERE FINE',GRNN)
    else:
        a,b=c['shi'],c['wasnt'];im=plasma(t,n=14);w=1-ss(t,b,b+.35);hero(im,150,240,.95,t,clump=0);shield(im,150,240,1.02,t,w*(.9+.1*math.sin(t*20)),'weak')
        if w<1:
            for i in range(18):
                q=cl((t-b-i*.01)/.7);g=i*2.4;R=98+70*q
                if q<1:cv2.circle(im,(int(150+R*math.cos(g)),int(240+R*math.sin(g)+90*q*q)),max(1,int(5*(1-q))),(120,190,250),-1)
        v,p=vw(im,150,248,1.16);LB(v,t,a+.05,LOOP-.03,'HIS SHIELD',"WASN'T",RED)
    return cuts(v,t,C,cutl+[LOOP])
def blink3(t):return 2 if (t%1.9)<.10 else int(t*.9)%2
def calmini(v,q):
    k=ss(q,0,.18);x,y=178,int(lp(-70,30,k));v[max(0,y+4):y+62,x+4:x+78]=(v[max(0,y+4):y+62,x+4:x+78]*.4).astype(np.uint8)
    if y>8:v[y-2:y+60,x-2:x+76]=(24,20,34);v[y:y+58,x:x+74]=(250,246,232);v[y:y+18,x:x+74]=(206,34,46);txt(v,(x+37,y+38),'FRI',VT(48),(30,26,40),'mm')
EYX,EYYY=64,274
_RK={}
def rusted(k):
    k_=int(round(cl(k/1.45)*14))
    if k_ not in _RK:
        im=KY['im'].copy();n=KY['n'];h,w=n.shape;yy=np.mgrid[0:h,0:w][0]/h;m=KY['m']&~KY['e']&((.5+.32*n+.25*(yy-.5)+.10*(TL[:h,:w]-.5))<k_/14*1.35-.15);r=rp(KY['v']*.86+.05*n,hx('2a0a04 561a08 8a300c b44a16 d46a26 ec9446 fcc484'));im[m]=r[m];_RK[k_]=im
    return _RK[k_]
def _nc():
    q=BT['full'];im,m=q['im'].copy(),q['m'].copy();ck=BT['cork'];g=BT['glass'];x0,y0=ck['o'][0]-q['o'][0],ck['o'][1]-q['o'][1];h,w=ck['m'].shape;gm=np.zeros_like(m);gi=np.zeros_like(im);a,b=g['o'][0]-q['o'][0],g['o'][1]-q['o'][1];gh,gw=g['m'].shape;gm[b:b+gh,a:a+gw]=g['m'];gi[b:b+gh,a:a+gw]=g['im'];s=np.zeros_like(m);s[y0:y0+h,x0:x0+w]=ck['m'];im[s&gm]=gi[s&gm];m&=~(s&~gm);H2,W2=m.shape;P=np.zeros((H2+40,W2,3),np.uint8);Q_=np.zeros((H2+40,W2),bool);P[:H2]=im;Q_[:H2]=m;return dict(im=im,m=m,o=q['o'])
NOCORK=_nc()
P1,P2=(102,166),(198,306)
def two(t,pf,pw,rust=0.,dead=0.):
    im=plasma(t,n=12);
    for (x,y),k,pwr,d in((P1,'full',pf,0),(P2,'weak',pw,dead)):
        y+=3*math.sin(t*2+x);halo(im,x,y,96,(60,140,240),(.30 if k=='full' else .12)*pwr);hero(im,x,y,.68,t+x,tint=(1-.14*d,1-.2*d,1-.14*d));shield(im,x,y,.76,t,pwr,k)
    if rust>0:
        for i in range(30):
            a=i*2.399;cx,cy=P1 if i%2 else P2;u=(t*1.25+i*.137)%1;hit=80 if i%2 else (80 if pw>.5 else 34);R=lp(190,hit,u/.6) if u<.6 else (lp(hit,140,(u-.6)/.4) if hit==80 else hit);b=a+(.35 if u>.6 and hit==80 else 0);x,y=cx+R*math.cos(b),cy+R*math.sin(b)
            if TL[i%8,(i*3)%8]<rust*1.1:
                rustp(im,x,y,6,t,i)
                if .56<u<.68 and hit==80:cv2.circle(im,(int(x),int(y)),9,(210,240,255),1)
    return im
def tags(v,p):
    x,y=p(P1[0],P1[1]);y=max(76,y-16)
    if x>30:chip(v,max(48,min(222,x+92)),max(80,p(0,P1[1]-46)[1]),'FRIEND',(24,86,170)) if p(0,P1[1])[1]>60 else 0
    x,y=p(*P2)
    if y<430:chip(v,max(30,min(240,x-92)),min(400,p(0,P2[1]+22)[1]),'HIM',(170,34,48))
GB_=rp(.30+.10*_n1[:H,:W]+.25*np.exp(-(((X-150)/110)**2+((Y-270)/170)**2)),hx('030a16 06162a 0a2540 103858 184e70'))
def glassb(t,sp=0):
    im=GB_.copy();q=GH_['g'];m=q['m'].copy();yy=np.arange(m.shape[0])[:,None]+q['o'][1];m&=(TL[:m.shape[0],:m.shape[1]]<np.clip((372-yy)/30.,0,1));paste(im,dict(q,m=m));paste(im,GH_['li'],al=.55);x,y=GH_['spc'];halo(im,x,y,40,(210,130,240),.4+.25*math.sin(t*9));paste(im,GH_['sp']);r=int(26+4*math.sin(t*8));cv2.circle(im,(int(x),int(y)),r,(255,226,255),1);return im
SB=None
def sieve(t,u):
    """section of the spleen: cells squeeze through slits, lose a neat bite, the lump stays behind"""
    global SB
    if SB is None:
        top=rp(.42+.12*_n1[:H,:W]+.06*_n2[:H,:W],hx('14041e 260a32 3e124a 5a1e64 7a3280 9c4e9c'));bot=rp(.46+.10*_n1[:H,300:600]+.05*_n2[:H,300:600],hx('24040e 40081a 641024 8a1c30 ac3040 c84c52'));SB=np.where((Y<262)[...,None],top,bot)
    im=SB.copy();r=np.random.default_rng(3)
    for i in range(14):st(im,CE['r30' if i%2 else 'b30'][i%6],(r.uniform(0,340)+t*30)%340-20,(r.uniform(330,500) if i%2==0 else r.uniform(60,190)),1.,tint=(.55,.5,.62))
    L=((78,.0),(222,.16),(150,.32))
    def cel(x,off,front):
        q=cl((u*1.35-off)/.85);y=lp(118,400,q);d=abs(y-262);sq=1-ss(d,8,62);
        if y<262:st(im,CE['r72'][2],x,y,(1-.62*sq)*1.12,1.12*(1+.35*sq));M.blob(im,x+20*(1-.6*sq),y-14,9,8,CLP,(10,2,6))
        else:st(im,CE['b72'][1],x,y,(1-.62*sq)*1.12,1.12*(1+.35*sq))
        return q,y
    G=[cel(x,o,0) for x,o in L]
    for x in(6,42,114,186,258,294):
        k=1.0;st(im,WL['w%d'%(int(x)%3)],x+0,262+2*math.sin(t*3+x),.80 if x in(42,114,186,258) else .7,1.15)
    for (x,o),(q,y) in zip(L,G):
        if y>=262:M.blob(im,x+3,246,11,9,CLP,(10,2,6));cv2.circle(im,(x,246),2,(150,80,90),-1)
    return im
def rack(im,front=False):
    if not front:im[330:346,30:270]=(150,40,56);im[330:333,30:270]=(232,110,110);return
    im[372:400,24:276]=(176,46,60);im[372:376,24:276]=(244,130,120);im[396:400,24:276]=(90,16,32);im[400:404,24:276]=(30,10,20)
    for x in(36,262):im[330:396,x:x+8]=(140,34,50)
def tubef(im,x,y,f,t,s=.92):
    q0,q1=MI['tubee'],MI['tube'];h,w=q0['m'].shape;yy=np.mgrid[0:h,0:w][0];a=np.where((yy>h*lp(.95,.36,f))[...,None],q1['im'],q0['im']);st(im,dict(im=a,m=q0['m']),x,y,s)
    lx=int(x-26*s);im[int(y-20):int(y+60),lx:lx+int(52*s)]=(248,246,238);im[int(y-20):int(y-12),lx:lx+int(52*s)]=(70,160,170)
    for i in range(4):im[int(y-2+i*13):int(y+3+i*13),lx+5:lx+5+(34,26,38,20)[i]]=(150,158,172)
def _tb():
    im=rp(.42+.08*_n1[:H,:W]-.1*np.abs(X-150)/150,hx('08182a 0e2a42 163e5a 225672 367490'));k=(X>30)&(X<270)&(Y<470);v=.62-.30*np.abs((X-150)/120)**2+.05*_n2[:H,:W];im[k]=rp(v,hx('5a0c1c 84162a ae2c38 cc4c4c e27a6c f4b09c'))[k]
    for x,w,cc in((26,6,(196,226,238)),(32,3,(255,255,255)),(262,6,(150,190,210)),(268,4,(90,130,156))):im[:470,x:x+w]=cc
    im[466:474,26:272]=(150,190,210);return im
TBG=_tb()
def intube(t,g,yk):
    """inside the blood tube: weak old cells fade to ghosts, bright young ones stay"""
    im=TBG.copy();r=np.random.default_rng(9);n=0
    for j in range(6):
        for i in range(4):
            x=64+i*57+(j%2)*14-7+r.uniform(-5,5)+2*math.sin(t*2+i+j);y=100+j*62+r.uniform(-6,6)+3*math.sin(t*1.7+i*2+j);young=(i+j*2+j//2)%4==1
            if young:
                if yk>0:halo(im,x,y,44,(120,190,255),.45*yk)
                st(im,CE['y72'][(i+j)%6],x,y,.80+.10*yk);shield(im,x,y,.36+.03*yk,t+i,1.,'full',rim=True)
            else:
                k=ss(g,.0+.5*((i*5+j*3)%7)/7,.45+.5*((i*5+j*3)%7)/7);q=CE['o72'][(i+j)%6]
                if k<1:st(im,q,x,y,.76*(1-.12*k),al=1-k)
                if k>.3:cv2.ellipse(im,(int(x),int(y)),(25,22),0,int(t*20),int(t*20)+300,(255,206,196),1)
    return im
def page(v,x,y,rot):
    P=cv2.boxPoints(((float(x),float(y)),(156,130),float(rot))).astype(np.int32);cv2.fillPoly(v,[P],(238,232,214));cv2.polylines(v,[P],True,(30,30,50),2)
    m=(P[0]+P[1])//2;cv2.line(v,tuple(int(q) for q in P[1]),tuple(int(q) for q in P[2]),(24,120,130),9)
if __name__=='__main__':main('noshield',frame,DUR,sys.argv)
