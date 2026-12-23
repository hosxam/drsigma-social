"""He drops his coffee; ten minutes later the arm works. A TIA, followed backwards to the neck."""
import sys;sys.path[:0]=['/home/claude/px/vid/secondcoffee','/home/claude/px']
from scen import *
import scen as SC
_ic=SC._ic
C,DUR=cues('secondcoffee',dict(ten=('ten minutes',0,-.07),works=('his arm',0,-.06),again=('works again',0,-.02),why=('so why',0,-.09),home=('he go',0,0),slept=('i slept',0,-.10),bad=('on it',0,0),go=('go up',0,-.12),into=('into his brain',0,-.02),clot=('a small',0,-.10),land=('landed',0,.05),br=('in the branch',0,-.05),arm=('the arm area',0,-.03),cells=('the cells',0,-.10),notd=('not dead',0,-.06),just=('just out',0,-.05),then=('then the clot',0,-.10),broke=('broke up',0,.08),blood=('the blood',0,-.05),woke=('and the arm',0,-.09),wk=('woke up',0,0),so=('so is',0,-.10),follow=('follow that',0,-.10),back=('backwards',0,0),down=('down into',0,-.08),where=('where the',0,-.06),two=('splits in',0,0),rough=('theres a',0,-.09),fatty=('fatty patch',0,0),another=('and another',0,-.07),grow=('growing',0,0),next=('the next',0,-.06),notb=('may not',0,-.02),called=('its called',0,-.02),tia=('a tia',0,-.03),see=('see him',0,-.09),no=('no the',0,-.05),risk=('the risk',0,-.12),first=('the first',0,-.05),today=('so today',0,-.10),sbr=('scan his brain',0,-.04),sne=('scan his neck',0,-.12),chk=('check his',0,-.08),bec=('because clots',0,-.05),start=('start there',0,-.05),med=('then give',0,-.09),fits=('that fits',0,-.05),good=('good his',0,-.09),aw=('arm works',1,-.05),now=('now make',0,-.08),still=('still does',0,-.05),fri=('on friday',0,-.05)),tail=1.0)
c=C;TEND=DUR;HOOKZ=(132,300,1.52)
def talk(t,a,b):return 0. if not a<t<b else .12+.5*abs(math.sin(t*13.7))*(.6+.4*math.sin(t*5.1))
def blink(t):return .05 if (t*.41+.13)%1>.955 else 1.
def rx(t,seed=0):return .6*math.sin(t*1.1+seed)
def frame(t):
    o_=None
    if t<c['ten']:                                                  # ---- the arm dies, the cup falls
        q=cl((t-.05)/.80);i=0 if t<.05 else int(round(1+12*q));o=DROP[i] if t<.95 else HANGF[int(1.5+1.5*math.sin(t*4))]
        im=office(o,t,0.,t);g=DROP[0]['pt']['grip'];s_=shake(t-THIT,7);fl=opx(LAND)
        z=keys(t,[(0,(g[0]+4,g[1]-40,1.75)),(.10,(g[0]+4,g[1]-32,1.75)),(THIT+.02,(fl[0]-6,fl[1]-46,1.75)),(THIT+.24,(fl[0]-14,fl[1]-44,1.60)),(1.05,(152,400,1.30))]);v,p=viewL(im,z[0]+s_[0],z[1]+s_[1],z[2]);armchip(v,t,1-ss(t,.0,.16),-1)
        LB(v,t,.04,c['ten']-.03,'HE DROPPED','HIS COFFEE',None,AMB,366)
    elif t<c['works']:                                              # ---- ten minutes on the wall clock
        a=c['ten'];v,p=viewL(SOFT,150+rx(t,2),260,lp(1.12,1.22,ss(t,a,c['works'])));v[:]=(v*.80).astype(np.uint8);k=ss(t,a+.18,c['works']-.18);r=int(lp(50,98,ss(t,a,a+.22)));bigclock(v,135,200,r,lp(0,10,k),0.)
        LB(v,t,a+.02,c['works']-.03,'TEN MINUTES LATER','',None,AMB)
    elif t<c['why']:                                                # ---- the fingers wake
        a=c['works'];q=cl((t-a-.12)/.72);n=len(HD['wake'])-1;f=HD['wake'][int(round(q*n))] if t<a+.98 else HD['grip'][int(round((len(HD['grip'])-1)*abs(math.sin((t-a-.98)*4.6))))] if t>a+1.0 else HD['wake'][n]
        im=hand(f,t,None,34);v,p=viewL(im,*keys(t,[(a,(150,216,1.12)),(c['why'],(150,200,1.2))]));armchip(v,t,q,-1)
        if .02<q<1:
            for j in range(5):glow(v,60+j*36+8*math.sin(t*9+j),70+14*math.sin(j*2.),7,(255,240,190),.8*math.sin(q*3.14))
        LB(v,t,a+.02,c['why']-.03,'HIS ARM WORKS','AGAIN',None,MINT)
    elif t<c['slept']:                                              # ---- so why can't he go home
        a=c['why'];q=ss(t,a-.1,a+.42);f=WAKE[int(round(7*q))] if q<1 else FLEX[int(round(2.5-2.5*math.cos((t-a-.42)*7)))];im=office(f,t,10.,9.);v,p=viewL(im,*keys(t,[(a,(128,250,1.30)),(a+.6,(132,196,1.75)),(c['slept'],(134,184,1.95))]));armchip(v,t,1.,-1)
        LB(v,t,a,c['slept']-.03,"SO WHY CAN'T",'HE GO HOME?',None,RED)
    elif t<c['go']:                                                 # ---- I slept on it badly
        a=c['slept'];sm=ss(t,c['bad']+.4,c['bad']+.8);im=face(FACE,t,SOFT,8,open=(blink(t)*.95,blink(t)*.95),mouth=talk(t,a+.12,c['bad']+.62)*.8,smile=.55*sm+.1,brow=.4+.5*math.sin((t-a)*3),gaze=(round(2.2*math.sin(t*1.8)),0));v,p=viewL(im,150+rx(t),lp(262,252,ss(t,a,c['go'])),lp(1.12,1.24,ss(t,a,c['go'])))
        LB(v,t,a+.02,c['go']-.03,'"I SLEPT ON IT','BADLY"',None,AMB)
    elif t<c['clot']:                                               # ---- up the arm, across, into the left brain
        a=c['go'];u=ss(t,a+.02,c['clot']-.30);im=ghost(t,u,.7+.3*math.sin(t*12));x,y=roadp(u);bx,by=roadp(1.)
        v,p=viewL(im,*keys(t,[(a,(110,600,1.55)),(a+.45,(x*.7+60,y-10,1.45)),(c['clot']-.35,(bx-10,by+30,1.9)),(c['clot'],(bx,by+8,3.0))]) if t>a+.45 else (lp(90,x*.7+60,ss(t,a,a+.45)),lp(600,y-10,ss(t,a,a+.45)),1.5))
        LB(v,t,a,c['into']-.02,'GO UP','',None,AMB);LB(v,t,c['into'],c['clot']-.03,'INTO HIS BRAIN','',None,AMB)
    elif t<c['cells']:                                              # ---- a clot lands in the arm branch
        a,b=c['clot'],c['land']+.10;w=cl((t-a)/(b-a));u=lp(UTOP-.02,UCL,w**1.35);hit=t-b;qu=ss(t,b+.10,c['arm']+.35);im=side(t,qu*.92,0. if t>b else .55+.35*math.sin(t*9),0,None,UCL if hit>0 else None);x,y=upr(u)
        if hit<0:clot(im,x,y,34,int(t*16),t*200)
        else:clot(im,x+.8*math.sin(t*30)*math.exp(-hit*5),y,30,3,-6)
        if t>c['arm']:outline(im,1,(190,206,255) if int(t*5)%2 else (255,226,130),t)
        s_=shake(hit,5);z=keys(t,[(a,(lp(250,300,0),330,1.55)),(b,(330,232,2.15)),(c['br']+.3,(338,205,2.35)),(c['cells'],(344,176,2.6))]);v,p=viewL(im,z[0]+s_[0],z[1]+s_[1],z[2]);k=1-ss(t,b,b+.35);armchip(v,t,k,a+.1)
        if 0<hit<.8:ring(v,*p(*upr(UCL)),t,(255,120,100),12,40)
        LB(v,t,a+.02,c['br']-.03,'A SMALL CLOT','LANDED',p(x,y) if t<b+.1 else p(*upr(UCL)),RED);LB(v,t,c['br'],c['cells']-.03,'IN THE BRANCH TO','THE ARM AREA',p(ACX[0]+4,ACX[1]-6) if t>c['arm'] else p(*upr(UCL)),VIO)
    elif t<c['then']:                                               # ---- cells go quiet
        a=c['cells'];k=ss(t,a+.25,c['notd']-.25);im=cellscene(t,k);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['notd'],(150,244,1.30)),(c['just'],(150,238,1.62)),(c['then'],(150,236,1.95))]));armchip(v,t,0,-1)
        LB(v,t,a+.02,c['notd']-.03,'THE CELLS','GO QUIET',None,VIO);LB(v,t,c['notd'],c['just']-.03,'NOT DEAD','',p(150,236),MINT);LB(v,t,c['just'],c['then']-.03,'JUST','OUT OF BREATH',None,AMB)
    elif t<c['woke']:                                               # ---- it breaks up, blood runs again
        q=t-c['broke'];im=branch(t,q);s_=shake(q,7);z=keys(t,[(c['then'],(184,260,1.35)),(c['broke'],(184,240,1.62)),(c['broke']+.5,(182,230,1.22)),(c['woke'],(180,220,1.16))]);v,p=viewL(im,z[0]+s_[0],z[1]+s_[1],z[2]);armchip(v,t,.5*ss(t,c['blood']+.2,c['woke']),-1)
        LB(v,t,c['then']+.02,c['blood']-.03,'THEN THE CLOT','BROKE UP',None,AMB);LB(v,t,c['blood'],c['woke']-.03,'THE BLOOD','CAME BACK',None,RED)
    elif t<c['so']:                                                 # ---- the arm wakes: brain above, hand below
        a=c['woke'];k=ss(t,a+.05,a+.5);im=side(t,.92*(1-k),.95*ss(t,a+.15,a+.6)*(.75+.25*math.sin(t*9)));v,p=viewL(im,334,lp(196,206,k),1.95);n=len(HD['wake'])-1;h=hand(HD['wake'][int(round(n*ss(t,a+.18,a+.62)))],t);w,_=viewL(h,150,190,1.12);yy,xx=np.mgrid[0:VH,0:VW];y0=int(lp(VH+20,236,ss(t,a-.02,a+.18)));ln=yy-(y0+(xx-135)*-.16);k2=ln>0;v[k2]=np.roll(w,y0-70,0)[k2];v[(ln<=0)&(ln>-6)]=INK;v[(ln<=-1)&(ln>-4)]=(255,226,140);armchip(v,t,.5+.5*ss(t,a+.15,a+.5),-1)
        LB(v,t,a+.02,c['so']-.03,'AND THE ARM','WOKE UP',None,MINT)
    elif t<c['follow']:                                             # ---- so is it over?
        a=c['so'];im=face(BUST,t,SOFT,10,open=(blink(t),blink(t)),smile=lp(.9,.0,ss(t,a+.35,a+.7)),mouth=0,brow=lp(.2,1.,ss(t,a+.35,a+.7)),pain=.5*ss(t,a+.4,a+.75),gaze=(0,0));v,p=viewL(im,150,216,lp(1.35,1.6,ss(t,a,c['follow'])))
        LB(v,t,a+.02,c['follow']-.03,'SO IS IT OVER?','',None,RED)
    elif t<c['rough']:                                              # ---- backwards down the artery, to the fork
        a=c['follow'];u=keys(t,[(a+.10,(UCL,)),(c['back'],(UMC+.02,)),(c['down'],(UTOP,)),(c['where']-.05,(UFK+.05,)),(c['rough'],(UFK+.0,))])[0];im=side(t,0,0,0,None,None,True);x,y=upr(u)
        for j in range(5):
            uu=u+.012*(j+1)
            if uu<UCL:clot(im,*upr(uu),30,int(-t*14)-j,-t*220-j*30,.5-.09*j)
        clot(im,x,y,34 if t<c['down'] else 40,int(-t*14)%16,-t*220);fx,fy=_ic[4]
        z=keys(t,[(a,(338,190,2.2)),(c['back']+.1,(290,290,1.75)),(c['down'],(280,380,1.55)),(c['where'],(270,700,1.45)),(c['two'],(262,770,1.6)),(c['rough'],(286,752,2.7))]);v,p=viewL(im,*z)
        if t<c['where']:chevrons(v,UPR[int(len(UPR)*.10):],p,t,True)
        else:
            k=ss(t,c['two']-.05,c['two']+.25)
            for P in(_ic[2:46],np.array(j_('eca'))[2:40]):n=int(4+k*(len(P)-5));cv2.polylines(v,[np.array([p(*q) for q in P[:n]],np.int32)],False,INK,9);cv2.polylines(v,[np.array([p(*q) for q in P[:n]],np.int32)],False,(255,214,110),4)
        X0,Y0=214,30                                               # rewind sign
        if int(t*4)%4 and t<c['where']:
            for d in(0,16):cv2.fillPoly(v,[np.int32([(X0+d+16,Y0),(X0+d+16,Y0+24),(X0+d,Y0+12)])],INK);cv2.fillPoly(v,[np.int32([(X0+d+14,Y0+4),(X0+d+14,Y0+20),(X0+d+3,Y0+12)])],(255,246,226))
        LB(v,t,a+.02,c['down']-.03,'FOLLOW THAT CLOT','BACKWARDS',None,AMB);LB(v,t,c['down'],c['where']-.03,'DOWN INTO','HIS NECK',None,AMB);LB(v,t,c['where'],c['rough']-.03,'WHERE THE ARTERY','SPLITS IN TWO',None,AMB)
    elif t<c['notb']:                                               # ---- the patch and the clot growing on it
        g=keys(t,[(c['another']-.05,(0.,)),(c['next'],(1.,))])[0];im=fork(t,g,ss(t,c['next']-.1,c['notb']));v,p=viewL(im,*keys(t,[(c['rough'],(176,290,1.05)),(c['fatty'],(196,262,1.45)),(c['another'],(200,256,1.65)),(c['next'],(206,248,2.0)),(c['notb'],(206,246,2.25))]))
        if t>c['next']-.1:edge(v,(214,40,70)) if int(t*7)%2 else 0
        LB(v,t,c['rough']+.02,c['another']-.03,'A ROUGH,','FATTY PATCH',p(252,262) if t>c['fatty']-.1 else None,AMB);LB(v,t,c['another'],c['next']-.03,'ANOTHER CLOT','IS GROWING ON IT',p(214,246) if t>c['another']+.35 else None,RED);LB(v,t,c['next'],c['called']-.03,'THE NEXT ONE','MAY NOT BREAK UP',None,RED)
    elif t<c['called']:                                             # ---- what the next one could do
        a=c['notb'];b=a+.24;hit=t-b;u=lp(UFK+.03,UMC-.03,cl((t-a)/(b-a)));im=side(t,0,0,ss(t,b,b+.35),None,UMC-.03 if hit>0 else None);x,y=upr(u);clot(im,x,y,62 if hit<0 else 58,3 if hit>0 else int(t*16),70);s_=shake(hit,8);z=keys(t,[(a,(290,430,1.05)),(b,(300,330,1.2)),(c['called'],(316,250,1.45))]);v,p=viewL(im,z[0]+s_[0],z[1]+s_[1],z[2]);armchip(v,t,1-ss(t,b,b+.15),-1);edge(v,(214,40,70)) if int(t*7)%2 else 0
        LB(v,t,c['next'],c['called']-.03,'THE NEXT ONE','MAY NOT BREAK UP',None,RED)
    elif t<c['see']:                                                # ---- its name
        a=c['called'];im=side(t,0,.8*(.6+.4*math.sin(t*8)));v,p=viewL(im,*keys(t,[(a,(320,330,1.0)),(c['see'],(330,300,1.16))]));k=ss(t,c['tia'],c['tia']+.12)
        if t>c['tia']:
            q=t-c['tia'];S_=lp(1.6,1.,ss(q,0,.14));w,h=int(150*S_),int(84*S_);x,y=135-w//2,150-h//2;v[y+5:y+h+5,x+5:x+w+5]=(8,6,14);v[y-3:y+h+3,x-3:x+w+3]=INK;v[y:y+h,x:x+w]=(206,42,56);v[y+5:y+h-5,x+5:x+w-5]=(255,246,232);v[y+8:y+h-8,x+8:x+w-8]=(206,42,56)
            b=np.zeros((40,70,3),np.uint8);txt(b,(35,20),'TIA',VT(48),(255,248,236),'mm');b=cv2.resize(b,None,fx=1.6*S_,fy=1.6*S_,interpolation=0);hh,ww=b.shape[:2];s=v[150-hh//2:150-hh//2+hh,135-ww//2:135-ww//2+ww];kk=b.sum(-1)>300;s[kk]=(255,248,236)
        LB(v,t,a,c['see']-.03,"IT'S CALLED A TIA",'',None,RED)
    elif t<c['risk']:                                               # ---- see him next month? no
        a=c['see'];im=office(FLEX[int(round(2.5-2.5*math.cos(t*5)))],t,10.,9.);v,p=viewL(im,*keys(t,[(a,(140,230,1.35)),(c['risk'],(140,214,1.5))]));b=card(v,t-a,"IT'S GONE, SEE",'HIM NEXT MONTH',300);cross(v,t-c['no'],*b)
        if t>c['no']:edge(v,(214,40,70)) if int(t*8)%2 else 0
        s_=shake(t-c['no'],5);v=np.roll(np.roll(v,int(s_[0]),1),int(s_[1]),0)
    elif t<c['today']:                                              # ---- the risk hill
        v=np.zeros((VH,VW,3),np.uint8);risk(v,t,c['risk'],t-c['first']);LB(v,t,c['first'],c['today']-.03,'HIGHEST IN THE','FIRST DAY OR TWO',None,RED)
    elif t<c['sne']:                                                # ---- brain scan
        v=np.zeros((VH,VW,3),np.uint8);mri(v,t,t-c['today'],ss(t,c['today'],c['sne']-.1));today(v,t,c['today'],(c['sbr']+.45,99,99));LB(v,t,c['sbr'],c['sne']-.03,'SCAN HIS BRAIN','',None,AMB)
    elif t<c['chk']:                                                # ---- neck scan
        v=np.zeros((VH,VW,3),np.uint8);x,y=cta(v,t,t-c['sne']);ring(v,x,y,t,(255,110,100),12,30);today(v,t,-9,(0,c['sne']+.42,99));LB(v,t,c['sne']+.02,c['chk']-.03,'SCAN HIS NECK','',None,AMB)
    elif t<c['med']:                                                # ---- heart rhythm
        a=c['chk'];im=heart(t,t-c['start']);v,p=view(im,*keys(t,[(a,(160,250,1.12)),(c['bec'],(200,236,1.35)),(c['start'],(206,232,1.7)),(c['start']+.7,(190,210,1.3)),(c['med'],(180,200,1.2))]));ecgstrip(v,t);today(v,t,-9,(0,0,a+.62));LB(v,t,a+.02,c['bec']-.03,'CHECK HIS','HEART RHYTHM',None,AMB);LB(v,t,c['bec'],c['med']-.03,'CLOTS CAN','START THERE TOO',p(246,218) if t<c['start'] else None,RED)
    elif t<c['good']:                                               # ---- medicine that fits
        v=np.zeros((VH,VW,3),np.uint8);meds(v,t,c['med']);LB(v,t,c['med']+.02,c['good']-.03,'MEDICINE THAT','FITS THE CAUSE',None,MINT,374)
    else:                                                           # ---- a second cup
        a=c['good'];l=c['now']-.05
        if t<l:im=office(FLEX[int(round(2.5-2.5*math.cos((t-a)*6)))],t,20.)
        else:
            q=ss(t,l+.10,l+.85);f=LIFT[int(round(3+5*q))] if q<1 else SHAKE[0]
            if c['fri']+.42<t<c['fri']+.72:f=SHAKE[1+int(t*16)%3]
            im=office(f,t,20. if t<DUR-.5 else 0.)
        g=DROP[0]['pt']['grip'];z=keys(t,[(a,(134,188,1.55)),(l,(134,198,1.45)),(l+.9,(134,204,1.42)),(c['fri']+.35,(g[0]+2,g[1]-40,1.62)),(DUR-.05,(g[0]+4,g[1]-40,1.75))]);v,p=viewL(im,*z);k=1. if not c['fri']+.42<t<c['fri']+.72 else .6;armchip(v,t,k,-1)
        fri(v,t,c['fri']-.02) if t<DUR-.30 else None
        LB(v,t,a+.02,l-.02,'GOOD. HIS ARM','WORKS',None,MINT);LB(v,t,l,c['fri']-.02,'NOW MAKE SURE','IT STILL DOES',None,AMB);LB(v,t,c['fri'],DUR-.22,'ON FRIDAY','',None,RED)
    return cuts(v,t,C,['ten','works','why','slept','go','clot','cells','then','woke','so','follow','rough','notb','called','see','risk','today','sne','chk','med','good'])
if __name__=='__main__':main('secondcoffee',frame,DUR,sys.argv)
