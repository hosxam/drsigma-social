"""A newborn whose mother carries hepatitis B: one shield on loan, one he builds himself."""
import sys;sys.path.insert(0,'/home/claude/px/vid/loanedshield');sys.path.insert(0,'/home/claude/px')
from scen import *
import kit
C,DUR=cues('loanedshield',dict(two=('about to get',0,-.06),mum=('his mother',0,-.08),well=('perfectly well',0,-.30),hurry=('so whats',0,-.08),virus=('theres a virus',0,-.08),hepb=('hepatitis b',0,-.10),birth=('and during',0,-.08),little=('a little',0,-.05),grown=('a grown',0,-.08),his=('his e is',0,-.08),know=('it doesnt',0,-.08),gets=('so if the',0,-.08),liver=('into his liver',0,-.05),stays=('it stays',0,-.06),nine=('in about 9',0,-.08),race=('so its a race',0,-.10),
  n1=('the first needle',0,-.08),shows=('it shows',0,-.08),piece=('one harmless',0,-.05),learn=('and his body',0,-.08),strong=('a strong',0,-.08),weeks=('but that takes',0,-.08),n2=('the second',0,.22),ready=('a shield thats',0,-.08),anti=('antibodies borrowed',0,-.08),other=('from other people',0,-.30),now=('they work',0,-.08),fade=('but they fade',0,-.05),today=('one covers',0,-.08),later=('one covers',1,-.08),
  dont=('so dont',0,-.08),both=('both needles',0,-.08),places=('two different',0,-.08),within=('within 12',0,-.05),doses=('then the other',0,-.08),small=('two small',0,-.10),borrow=('one shield',0,-.05),keep=('one he keeps',0,-.05)),tail=1.05)
c=C;LOOP=DUR-.42
def cv_(v,f,*a,**k):cv2.__dict__[f](v,*a,**k)
def panel(v,x,y,w,h,col):
    v[max(0,y+3):y+h+3,x+3:x+w+3]=(6,6,10);v[max(0,y-1):y+h+1,x-1:x+w+1]=(18,16,24);v[max(0,y):y+h,x:x+w]=(14,20,40);v[max(0,y):max(0,y+2),x:x+w]=col
def dial(v,cx,cy,r,hrs,lim=True):
    """clock face, one turn = 12 hours since birth"""
    cv2.circle(v,(cx,cy),r+3,(18,16,24),-1);cv2.circle(v,(cx,cy),r+1,(230,206,150),-1);cv2.circle(v,(cx,cy),r-1,(244,240,228),-1);a=hrs/12*360
    if a>0:cv2.ellipse(v,(cx,cy),(r-3,r-3),0,-90,-90+a,(120,214,170) if hrs<9 else (250,186,80),-1)
    for i in range(12):
        an=i*math.pi/6;r0=r-(5 if i%3==0 else 3)*(1 if r<30 else 1.8);cv2.line(v,(int(round(cx+math.sin(an)*r0)),int(round(cy-math.cos(an)*r0))),(int(round(cx+math.sin(an)*(r-1))),int(round(cy-math.cos(an)*(r-1)))),(40,34,56),1 if r<30 else 2)
    an=hrs*math.pi/6;e=(int(round(cx+math.sin(an)*(r-6))),int(round(cy-math.cos(an)*(r-6))));cv2.line(v,(cx,cy),e,(30,20,40),2 if r<30 else 5);cv2.circle(v,(cx,cy),2 if r<30 else 5,(214,50,64),-1)
def hours(t):return float(np.interp(t,[0,c['race'],c['n1'],c['n2'],c['now'],c['dont'],c['within'],c['within']+.9,DUR],[1,1,2,3,3.2,3.2,3.2,12,12]))
def cov(t):
    """(silver, gold) cover on the score bar"""
    s=float(np.interp(t,[0,c['ready'],c['ready']+.28,c['fade'],c['today'],c['later']-.2,c['later']+.5,DUR],[0,0,.95,.95,.86,.80,.22,.0]));g=float(np.interp(t,[0,c['learn'],c['strong'],c['strong']+.01,c['weeks']+.9,c['n2'],c['today'],c['later']+.4,DUR],[0,0,.0,.0,.12,.0,.10,.95,.98]));return s,g
def hud(v,t,t0,t1=1e9):
    if t<t0 or t>t1:return
    y=int(lp(-52,26,ss(t,t0,t0+.18)));x,w,h=12,176,46
    if y<3:return
    s,g=cov(t);low=max(s,g)<.3;col=(255,74,88) if low else SLV if s>g else GLD;panel(v,x,y,w,h,col);txt(v,(x+8,y+5),'HIS SHIELD',SK,(196,204,232));n=20;fs,fg=int(round(s*n)),int(round(g*n))
    for i in range(n):
        a=x+8+i*8;v[y+20:y+38,a:a+6]=(36,42,68)
        if i<fs:v[y+20:y+38,a:a+6]=SLV;v[y+20:y+22,a:a+6]=(236,246,255)
        if i<fg:v[y+(29 if i<fs else 20):y+38,a:a+6]=GLD;v[y+(29 if i<fs else 20):y+(31 if i<fs else 22),a:a+6]=(255,236,160)
    if low and int(t*5)%2:txt(v,(x+w-8,y+5),'NONE' if max(s,g)<.05 else 'LOW',SK,(255,140,150),'ra')
    if not(c['learn']<=t<c['n2'] or c['today']<=t<c['dont']):dial(v,230,y+23,20,hours(t))
def born(v,t,t0,t1):
    """birth clock on its own, top right: it starts at birth"""
    if t<t0 or t>t1:return
    y=int(lp(-60,52,ss(t,t0,t0+.16)));hr=ss(t,t0+.10,t0+.55) if t>=0 else 0;dial(v,224,y,26,hr)
def tag(v,x,y,s,col,k=1.):
    w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+14;h=int(28*cl(k))
    if h<4:return
    panel(v,x,y,w,h,col)
    if h>=28:txt(v,(x+w//2+1,y+15),s,VT(32),(248,244,230),'mm')
def cal(v,t,x,y,head,evs,w=84,h=88,col=(46,120,124)):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(18,16,24);d.rectangle((x+4,y+5,x+w+4,y+h+5),fill=(8,6,14));d.rectangle((x-1,y-1,x+w+1,y+h+1),fill=ol);d.rectangle((x,y,x+w,y+h),fill=(246,241,226));d.rectangle((x,y,x+w,y+28),fill=col);d.rectangle((x,y+26,x+w,y+28),fill=(20,50,60))
    for i in(0,1):xx=x+20+i*(w-40);d.rectangle((xx-3,y-6,xx+3,y+5),fill=ol);d.rectangle((xx-1,y-5,xx+1,y+4),fill=(206,216,222))
    v[:]=np.array(I);txt(v,(x+w//2+1,y+16),head,VT(32),(255,246,226),'mm');a=b=evs[0][1];q=1.
    for tt,n in evs[1:]:
        if t>=tt:a,b,q=b,n,cl((t-tt)/.20)
    txt(v,(x+w//2+1,y+58),str(b if q>.5 else a),VT(48),(22,18,30),'mm')
    if q<1:hh=int((h-30)*abs(1-2*q));g=(h-30-hh)//2;v[y+29:y+29+g,x:x+w+1]=(222,214,194);v[y+29+g:y+31+g,x:x+w+1]=(70,54,66)
def tick(v,x,y,k,s=1.):
    P=np.array([(0,10),(8,20),(26,-6)])*s+[x,y]
    for ww,cc in((9,(14,30,26)),(5,(60,224,150))):
        if k>0:e=P[0]+(P[1]-P[0])*cl(k*2);cv2.line(v,tuple(P[0].astype(int)),tuple(e.astype(int)),cc,ww)
        if k>.5:e=P[1]+(P[2]-P[1])*(k*2-1);cv2.line(v,tuple(P[1].astype(int)),tuple(e.astype(int)),cc,ww)
def hook(t):
    s=ss(t,.02,.24);return ward(t,s,clink=t-.24)
PT=lambda p,q:p(*q)
def frame(t):
    t=float(t);p=None
    if t>=LOOP:
        im,_,_=ward(t-DUR,0.);v,p=view(im,*keys(t,[(LOOP,(150,236,1.18)),(DUR,(150,250,1.12))]));born(v,t,LOOP+.05,DUR+1);return cuts(v,t,C,[LOOP])
    if t<c['mum']:                             # one hour old, two needles
        im,b,f=hook(t);dx,dy=shake(t-.24,3);v,p=view(im,*[i+j for i,j in zip(keys(t,[(0,(150,250,1.12)),(.6,(150,252,1.14)),(c['two']-.1,(150,248,1.17)),(c['two']+.5,(150,258,1.13)),(c['mum'],(150,262,1.20))]),(dx,dy,0))])
        dial(v,224,52,26,ss(t,.0,.42)) if t<c['two']+.3 else dial(v,224,int(lp(52,-40,ss(t,c['two']+.3,c['two']+.5))),26,1)
        LB(v,t,-.6,c['two']-.05,'1 HOUR OLD','',None,AMB);LB(v,t,c['two'],c['mum']-.05,'2 NEEDLES','WHY?',None,RED)
    elif t<c['hurry']:                         # mother: well
        a=c['mum'];im=mface(t);v,p=view(im,*keys(t,[(a,(156,226,1.22)),(c['well'],(156,220,1.30)),(c['hurry'],(156,214,1.48))]));LB(v,t,a+.03,c['hurry']-.05,'HIS MOTHER','FEELS WELL',None,GRN)
        if t>c['well']+.25:tick(v,212,366,cl((t-c['well']-.25)/.22),1.1)
    elif t<c['virus']:                         # so what's the hurry
        a=c['hurry'];im,b,f=ward(t,1.);v,p=view(im,*keys(t,[(a,(148,190,1.75)),(c['virus'],(148,178,2.05))]));LB(v,t,a+.03,c['virus']-.04,"SO WHAT'S",'THE HURRY?',None,RED)
    elif t<c['hepb']:                          # her blood
        a=c['virus'];im=blood(t);v,p=view(im,*keys(t,[(a,(150,200,1.5)),(a+.5,(150,240,1.24)),(c['hepb'],(150,236,1.5))]));tag(v,12,30,'HER BLOOD',(230,120,140),(t-a-.05)/.13);LB(v,t,a+.05,c['hepb']-.04,"THERE'S A VIRUS",'IN IT',None,RED)
    elif t<c['birth']:                         # the virus, opened
        a=c['hepb'];im=cutvirus(t,ss(t,a+.34,a+.62));v,p=view(im,*keys(t,[(a,(150,226,1.9)),(a+.22,(150,236,1.30)),(c['birth'],(150,234,1.48))]));LB(v,t,a+.05,c['birth']-.04,'HEPATITIS B','',None,(120,170,40))
    elif t<c['grown']:                         # hers above, his below
        a=c['birth'];q=cl((t-a-.15)/1.75);im=cross_over(t,q);v,p=view(im,*keys(t,[(a,(150,190,1.30)),(c['little'],(150,258,1.42)),(c['grown'],(150,330,1.30))]))
        y1=p(0,30)[1];y2=p(0,310)[1];tag(v,12,int(max(30,y1)),'MOTHER',(230,120,140),(t-a-.05)/.13) if t<c['little']+.35 else None
        if t>a+.15:tag(v,12,int(cl(y2,30,330)),'BABY',(120,200,240),(t-a-.15)/.13)
        LB(v,t,a+.05,c['little']-.05,'DURING THE','BIRTH',None,AMB);LB(v,t,c['little'],c['grown']-.05,'A LITTLE CAN','REACH HIM',None,RED)
    elif t<c['his']:                           # a grown body
        a=c['grown'];q=cl((t-a-.05)/1.55);im=adult(t,q);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(a+.7,(144,280,1.36)),(c['his'],(148,250,1.22))]));LB(v,t,a+.05,c['his']-.05,'A GROWN BODY','FIGHTS IT OFF',None,GRN,366);tick(v,222,44,cl((t-a-1.15)/.22),1.1)
    elif t<c['know']:                          # his is brand new
        a=c['his'];im=bigbaby(t);v,p=view(im,*keys(t,[(a,(150,200,1.24)),(c['know'],(150,186,1.42))]));LB(v,t,a+.05,c['know']-.05,'HIS BODY','IS BRAND NEW',None,(120,110,200))
    elif t<c['gets']:                          # guards that have never met it
        a=c['know'];im=sleepers(t,cl((t-a)/(c['gets']-a)));v,p=view(im,*keys(t,[(a,(160,220,1.16)),(c['gets'],(132,262,1.38))]));LB(v,t,a+.05,c['gets']-.05,"IT DOESN'T KNOW",'AN ENEMY YET',None,(120,110,200))
    elif t<c['liver']:                         # into the liver
        a=c['gets'];w=ss(t,a+.02,a+.30);im,b,f=ward(t,0,w,7,cl((t-a-.25)/.9));v,p=view(im,*keys(t,[(a,(150,250,1.3)),(a+.4,(b[0],b[1],2.0)),(c['liver'],(b[0]-6,b[1],2.7))]));LB(v,t,a+.05,c['liver']-.04,'IF THE VIRUS','GETS IN',None,RED)
    elif t<c['nine']:                          # it stays
        a=c['liver'];s=c['stays'];im=invaded(t,cl((t-a+.15)/.95));dx,dy=shake(t-s,4);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(146,220,1.32)),(s,(146,232,1.42)),(c['nine'],(140,226,1.62))]),(dx,dy,0))]);LB(v,t,a+.05,s-.04,'INTO HIS LIVER','',None,RED);LB(v,t,s,c['nine']-.05,'IT STAYS','',None,RED);edge(v,(200,40,60)) if t>s and int(t*6)%2 else None
    elif t<c['race']:                          # nine in ten
        a=c['nine'];n=int(cl((t-a-.10)/.80)*9.001);im=cots(t,n);v,p=view(im,*keys(t,[(a,(150,190,1.30)),(a+.4,(150,214,1.14)),(c['race'],(150,214,1.12))]));LB(v,t,a+.05,c['race']-.05,'ABOUT 9 OUT OF','10 BABIES',None,AMB,380)
    elif t<c['n1']:                            # race
        a=c['race'];im,b,f=ward(t,1.,ss(t,a,a+.22),4,0.);v,p=view(im,*keys(t,[(a,(150,268,1.5)),(c['n1'],(150,262,1.22))]));hud(v,t,a-.02);LB(v,t,a+.05,c['n1']-.04,"SO IT'S A RACE",'',None,RED)
    elif t<c['shows']:                         # needle one
        a=c['n1'];im=bigsyr(t,'g',cl((t-a-.35)/1.1));v,p=view(im,*keys(t,[(a,(174,176,1.5)),(a+.35,(150,212,1.16)),(c['shows'],(126,250,1.42))]));hud(v,t,-9);LB(v,t,a+.05,c['shows']-.05,'NEEDLE 1','THE VACCINE',None,GLD)
    elif t<c['learn']:                         # the harmless piece
        a=c['shows'];q=cl((t-a)/(c['learn']-a));im=teach(t,q);v,p=view(im,*keys(t,[(a,(210,170,1.35)),(a+1.3,(168,222,1.55)),(c['learn'],(150,256,1.30))]));hud(v,t,-9);LB(v,t,a+.05,c['learn']-.05,'ONE HARMLESS','PIECE OF IT',None,(230,90,140))
    elif t<c['weeks']:                         # he builds
        a=c['learn'];s=c['strong'];pr=ss(t,a+.05,s-.05);im=forge(t,0,pr);
        if t>s:
            u=(t-s)
            for i in range(3):cx=int(150-90+u*330-i*7);k=(np.abs((X-cx)+(Y-282)*.5)<3)&(shield_mask());im[k]=(255,255,240)
        v,p=view(im,*keys(t,[(a,(130,170,1.35)),(a+.9,(150,240,1.20)),(s,(150,268,1.34)),(c['weeks'],(150,276,1.52))]));hud(v,t,-9);LB(v,t,a+.05,s-.05,'HIS BODY BUILDS','ITS OWN SHIELD',None,GLD);LB(v,t,s,c['weeks']-.05,'A STRONG ONE','',None,GLD)
    elif t<c['n2']:                            # but slowly
        a=c['weeks'];im=forge(t,0,lp(0,.42,cl((t-a)/1.25)));v,p=view(im,*keys(t,[(a,(150,268,1.34)),(c['n2'],(150,276,1.28))]));hud(v,t,-9);cal(v,t,176,96,'WEEK',[(0,1),(a+.35,2),(a+.72,3),(a+1.08,4)]);LB(v,t,a+.05,c['n2']-.05,'BUT THAT TAKES','WEEKS',None,RED)
    elif t<c['ready']:                         # needle two
        a=c['n2'];im=bigsyr(t,'s',cl((t-a-.15)/.9));v,p=view(im,*keys(t,[(a,(126,176,1.5)),(a+.3,(150,212,1.16)),(c['ready'],(174,250,1.42))]));hud(v,t,-9);LB(v,t,a+.03,c['ready']-.04,'NEEDLE 2','',None,SLV)
    elif t<c['anti']:                          # a finished shield
        a=c['ready'];im=liver(t);u=ss(t,a+.02,a+.26);attack(im,t,a-1.,116,7);sp(im,shield(176,'s'),LX,LY-4+lp(-240,0,u));dx,dy=shake(t-a-.26,7)
        if 0<t-a-.24<.3:cv2.circle(im,(LX,LY),int(90+420*(t-a-.24)),(236,246,255),3)
        v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,230,1.14)),(c['anti'],(150,236,1.34))]),(dx,dy,0))]);hud(v,t,-9);LB(v,t,a+.10,c['anti']-.05,"A SHIELD THAT'S",'ALREADY MADE',None,SLV)
    elif t<c['now']:                           # from other people
        a=c['anti'];b=c['other'];im=donors(t,cl((t-a)/1.6));v,p=view(im,*keys(t,[(a,(150,420,1.75)),(b-.1,(150,400,1.6)),(b+.45,(150,230,1.14)),(c['now'],(150,234,1.18))]));hud(v,t,-9);LB(v,t,a+.05,b-.05,'ANTIBODIES','',None,SLV);LB(v,t,b,c['now']-.05,'BORROWED FROM','OTHER PEOPLE',None,SLV)
    elif t<c['today']:                         # now, but fading
        a=c['now'];b=c['fade'];im=liver(t);attack(im,t,a,116,7);al=lp(1,.30,ss(t,b+.05,c['today']-.05));sp(im,shield(176,'s'),LX,LY-4,al)
        if t>b:
            for i in range(26):
                u=(t-b)*1.3-RN[i][0]*.5
                if u>0:yy(im,'s',12,LX+(RN[i][1]-.5)*150+20*math.sin(i),LY-70+RN[i][2]*140-70*u,int(i*50+t*60)%360,1-u*.9)
        v,p=view(im,*keys(t,[(a,(150,238,1.40)),(b,(150,232,1.20)),(c['today'],(150,230,1.16))]));hud(v,t,-9);LB(v,t,a+.05,b-.05,'THEY WORK','RIGHT NOW',None,GRN);LB(v,t,b,c['today']-.05,'BUT THEY FADE','',None,RED)
    elif t<c['dont']:                          # handover without a gap
        a=c['today'];b=c['later'];im=liver(t);attack(im,t,a,116,7);k=ss(t,b-.35,b+.40);g=lp(.25,1,ss(t,a+.15,b+.30))
        ghost(im,176,LX,LY-4,.7);sp(im,shield(176,'s'),LX,LY-4,lp(.96,0,k));sp(im,shield(176,'g',int(g*20)),LX,LY-4,1 if t>b-.2 else .55)
        v,p=view(im,*keys(t,[(a,(150,232,1.16)),(b,(150,236,1.24)),(c['dont'],(150,238,1.34))]));hud(v,t,-9);LB(v,t,a+.05,b-.05,'ONE COVERS HIM','TODAY',None,SLV);LB(v,t,b,c['dont']-.05,'ONE COVERS HIM','LATER',None,GLD)
    elif t<c['both']:                          # the tempting mistake
        a=c['dont'];im,b,f=ward(t,0.,1.,7,cl((t-a-.3)/1.4));v,p=view(im,*keys(t,[(a,(150,250,1.24)),(c['both'],(148,256,1.32))]));bx=card(v,t-a-.12,'VACCINE','NEXT MONTH',346)
        if t>a+1.0:cross(v,t-a-1.0,*bx)
        if t>a+1.0 and int(t*6)%2:edge(v,(214,30,50))
    elif t<c['places']:                        # both
        a=c['both'];im,b,f=ward(t,ss(t,a-.06,a+.16),clink=t-a-.16);dx,dy=shake(t-a-.16,3);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,268,1.16)),(c['places'],(150,276,1.24))]),(dx,dy,0))]);LB(v,t,a+.05,c['places']-.04,'BOTH NEEDLES','',None,GRN)
    elif t<c['within']:                        # two places
        a=c['places'];im,P=thighs(t,cl((t-a+.05)/(c['within']-a+.02)),cl((t-a-.42)/.2));v,p=view(im,*keys(t,[(a,(150,290,1.14)),(c['within'],(150,300,1.22))]))
        LB(v,t,a+.05,c['within']-.03,'2 DIFFERENT','PLACES',None,GRN)
        for (x,y),cc,s in zip(P,(SLV,GLD),(0,.18)):
            if t>a+.30+s:cv2.circle(v,p(x,y),int(24+3*math.sin(t*9)),(18,16,24),3);cv2.circle(v,p(x,y),int(24+3*math.sin(t*9)),cc,1)
    elif t<c['doses']:                         # twelve hours
        a=c['within'];im,P=thighs(t,1,1);v,p=view(im,*keys(t,[(a,(150,250,1.18)),(c['doses'],(150,250,1.25))]));v=(v*.62).astype(np.uint8);r=int(78*min(1.06-.06*ss(t,a+.12,a+.2),ss(t,a-.04,a+.12)*1.06));h=hours(t)
        if r>12:
            dial(v,135,262,r,h)
            if r>70:
                for n,(x,y) in(('12',(135,208)),('3',(191,263)),('6',(136,317)),('9',(80,263))):txt(v,(x,y),n,VT(32),(40,30,54),'mm')
        LB(v,t,a+.03,c['doses']-.04,'WITHIN 12 HOURS','OF BIRTH',None,RED)
    elif t<c['small']:                         # the rest of the course
        a=c['doses'];im=(LB_*1.0).astype(np.uint8);b=pose(t);spm(im,b,150,292,0,.92,(9,10,.5));halo(im,150,250,120,(255,190,80),.3);sp(im,shield(150,'g',int(lp(12,20,ss(t,a+.1,a+1.2)))),150,334);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['small'],(150,268,1.22))]))
        for i in range(5):
            tt=a+.08+i*.26;k=ss(t,tt,tt+.14)
            if k>0 and -66<int(96+i*82-(t-a)*118)<VW:
                x=int(96+i*82-(t-a)*118)+80;y=int(lp(-70,34,k))+80;V=np.zeros((VH+80,VW+160,3),np.uint8);V[80:,80:80+VW]=v
                cv2.rectangle(V,(x+3,y+4),(x+69,y+68),(8,6,14),-1);cv2.rectangle(V,(x-1,y-1),(x+67,y+65),(18,16,24),-1);cv2.rectangle(V,(x,y),(x+66,y+64),(246,241,226),-1);cv2.rectangle(V,(x,y),(x+66,y+15),(46,120,124),-1)
                s=cv2.resize(SYR['gs'][0],(64,48),interpolation=0);q=s[...,3]>0;V[y+14:y+62,x+1:x+65][q]=s[q][:,:3];tick(V,x+38,y+46,cl((t-tt-.18)/.16),.8);v=V[80:,80:80+VW].copy()
        LB(v,t,a+.05,c['small']-.05,'THE OTHER DOSES','ON TIME',None,GLD)
    else:                                      # borrowed, kept
        a=c['small'];b=c['borrow'];g=c['keep'];im,(x,y)=pair(t);y-=26;x-=4
        if t>b:
            s=ss(t,b,b+.16);al=1-ss(t,g-.15,g+.35);sp(im,shield(108,'s'),x+lp(-160,0,s),y,al)
        if t>g:
            s=ss(t,g,g+.20);halo(im,x,y,86,(255,200,90),.45*s);sp(im,shield(108,'g'),x,y,max(.2,s))
        v,p=view(im,*keys(t,[(a,(150,226,1.12)),(b,(150,240,1.15)),(g,(150,248,1.18)),(LOOP,(150,254,1.24))]));LB(v,t,a+.05,b-.05,'2 SMALL NEEDLES','',None,GRN);LB(v,t,b,g-.04,'ONE SHIELD','HE BORROWS',None,SLV,40);LB(v,t,g,LOOP-.05,'ONE HE KEEPS','',None,GLD,40)
    return cuts(v,t,C,['mum','hurry','virus','hepb','birth','grown','his','know','gets','liver','nine','race','n1','shows','learn','weeks','n2','ready','anti','now','today','dont','both','places','within','doses','small',LOOP])
_sm=None
def shield_mask():
    global _sm
    if _sm is None:z=np.zeros((H,W,3),np.uint8);s=shield(170,'g').copy();s[...,:3]=255;sp(z,s,150,282);_sm=z[...,0]>0
    return _sm
if __name__=='__main__':main('loanedshield',frame,DUR,sys.argv)
