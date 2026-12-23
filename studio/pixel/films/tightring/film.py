"""A ring on a swollen finger: why nobody pushes a stuck, tender hernia back."""
import sys;sys.path[:0]=['/home/claude/px/vid/tightring','/home/claude/px']
from scen import *
C,DUR=cues('tightring',dict(ton=('tonight it',0,-.12),so=('so why',0,-.05),groin=('in his groin',0,-.08),gap=('theres a gap',0,-.02),cough=('when he coughs',0,-.10),cg=('coughs',0,-.02),loop=('a loop of',0,-.04),slips=('slips out',0,-.05),lie=('when he lies',0,-.06),slide=('it slides',0,0),her=('thats a',0,-.06),ann=('annoying',0,-.10),nu=('not urgent',0,-.04),but=('but tonight',0,-.10),lift=('lifted',0,-.05),big=('a bigger',0,-.10),grip=('and the gap',0,0),gr=('gripped',0,0),like=('like a ring',0,-.08),sw=('swollen',0,0),vein=('the veins',0,-.10),sq=('squeezed',0,-.05),swell=('so the loop',0,-.08),more=('and the more',0,-.04),tight=('the tighter',0,-.03),then=('then no',0,-.10),blood=('fresh blood',0,-.02),pink=('pink',0,-.10),dark=('dark',0,-.06),tender=('its tender',0,-.10),pain=('the pain',0,-.08),vom=('hes vomiting',0,-.08),noth=('nothing can',0,-.10),push=('push hard',0,-.08),dying=('a dying',0,-.12),back=('back inside',0,-.05),where=('where nobody',0,-.10),stuck=('stuck tender',0,-.10),t2=('tender and',0,0),t3=('and vomiting',0,.08),th=('thats',1,-.04),now=('now dont',0,-.06),scan=('let a scan',0,0),slow=('slow it',0,-.04),iff=('and if',0,-.08),still=('still goes',0,-.03),good=('good ask',0,-.05),ask=('ask about',0,-.08),wh=('while it',0,-.06)),tail=1.25)
c=C;LOOP=DUR-.42;PUR=c['pink']+.50;RD_=(255,74,66)
def col_(t):return ss(t,c['swell']+.3,c['pink'])*.12+.88*ss(t,PUR-.02,PUR+.20)+1.0*ss(t,c['dark'],c['dark']+.22) if t<c['noth'] else 2.
def add3(z,d):return [a+b for a,b in zip(z,(*d,0))]
def sine(t,a,b):return .5-.5*math.cos(math.pi*cl((t-a)/(b-a)))
# years of the same small job
YR=[(.34,1),(.98,2),(1.46,3),(1.90,4),(2.32,5),(2.74,6)]
def years(t):
    """lump size and thumb gap through the six presses"""
    A,g,n=1.,34.,1
    for i,(u,y) in enumerate(YR):
        nx=YR[i+1][0] if i<5 else 9;
        if t>=u-.14:n=y
        if u-.16<=t<u:k=ss(t,u-.16,u-.05);g=34*(1-k);A=1.-.95*ss(t,u-.07,u)
        elif u<=t<nx-.16:
            k=ss(t,u+.12,u+.24);g=34*k
            r=ss(t,nx-.27,nx-.18) if i<5 else 0.;A=.05+.95*r
        if t<nx-.16:break
    if t<.18:A,g=1.,34*(1-ss(t,-.05,.16))
    return A,g,n
def SEC(k,x,t,**kw):return sec(seq(AN[k],x),t,**kw)
def phs(t):                                                # blood keeps moving until the ring stops it
    stop=c['blood']+.5;k=min(t,stop);return k*.35+(0 if t<stop else .03*math.sin(t*9))
def frame(t):
    t=float(t);q0=None
    if t>=LOOP or t<c['ton']:                              # six years of the same press
        u=0. if t>=LOOP else t;A,g,n=years(u);im=torso(t,'A',A,(g,1-g/34),0.);dx=(1.5 if g<4 and u>.1 else 0)
        v,p=view(im,*(add3(keys(u,[(0,(140,262,1.12)),(.5,(138,268,1.20)),(c['ton'],(136,284,1.40))]),(dx,0))))
        if .30<=u<.42:edge(v,(255,240,200))
        chipy(v,t,f'YEAR {n}',20 if u>0 or t<1 else 20)
        LB(v,t,.12,c['ton']-.04,'FOR SIX YEARS','HE PUSHED IT IN',None,GRN)
    elif t<c['so']:                                        # tonight it will not go
        a=c['ton'];pr=a+.42;k=ss(t,a+.22,pr);b=ss(t,pr+.18,pr+.26);A=1.15-.42*ss(t,pr-.06,pr+.03)*(1-b);sp=b*(1+.5*math.exp(-(t-pr-.2)*9)*math.sin((t-pr)*40));im=torso(t,'A',A,(34*(1-k)+22*min(1.2,sp),1-.6*b),1.);v,p=view(im,*add3(keys(t,[(a,(138,280,1.30)),(pr,(146,292,1.66)),(c['so'],(142,288,1.50))]),shake(t-pr-.18,8)));chipy(v,t,'TONIGHT',20,26,RED,116);LB(v,t,a+.05,c['so']-.04,'TONIGHT',"IT WON'T GO")
        if t>pr+.2 and int(t*9)%2:edge(v,RD_)
    elif t<c['groin']:                                     # push harder?
        a=c['so'];k=sine(t,a+.1,a+.9);im=sinkman(t,1,k,dx=1.2*math.sin(t*37)*k,dy=0);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['groin'],(146,206,1.30))]));LB(v,t,a+.02,c['groin']-.04,"SO WHY SHOULDN'T",'HE PUSH HARDER?')
        if int(t*5)%2:edge(v,RD_)
    elif t<c['cough']:                                     # where the gap is
        a=c['groin'];b=c['gap'];m=GM['m'];im=DEEP.copy()//2+np.uint8([8,4,16]);im[m]=GM['im'][m];x,y=GM['hole'];kk=np.hypot((X_-x)/1.2,Y_-y);pu=(t*1.5)%1;z=keys(t,[(a,(150,262,1.12)),(b,(140,262,1.20)),(b+.55,(x+14,y-20,1.75)),(c['cough']-.18,(x+6,y-6,2.0)),(c['cough'],(x,y,3.4))]);v,p=view(im,*z);X0,Y0=p(x,y)
        if t<c['cough']-.25:cv2.ellipse(v,(X0,Y0),(int((14+16*pu)*z[2]*.8),int((12+14*pu)*z[2]*.8)),0,0,360,(255,226,130),2)
        LB(v,t,a+.03,b-.03,'IN HIS GROIN','');LB(v,t,b+.02,c['cough']-.05,'A GAP IN','THE MUSCLE WALL',(X0,Y0+8),GOLD)
    elif t<c['ann']:                                       # out with a cough, home lying down
        a=c['cough'];g=c['cg'];o1=c['slips'];l=c['lie'];s=c['slide'];h=c['her']
        x=0.
        for i,(u,am) in enumerate(((g,.24),(g+.42,.40))):x=max(x,am*math.exp(-max(0,t-u-.09)*6)*ss(t,u,u+.09))
        x=max(x,ss(t,o1-.35,o1+.28));x*=1-ss(t,s+.02,s+.62)
        if t>h:x=max(x,.62*math.sin(math.pi*cl((t-h-.05)/.9)))
        im=SEC('A',x+.012*math.sin(t*5)*(x>.5),t,fa=phs(t),fv=t*.3);dx,dy=0,0
        for u in(g,g+.42):
            if 0<=t-u<.3:dy=5*math.exp(-(t-u)*12)*math.sin((t-u)*60)
        v,p=view(im,*add3(keys(t,[(a,(150,190,1.7)),(a+.35,(150,236,1.22)),(l,(150,250,1.16)),(s,(150,230,1.22)),(h,(150,226,1.26)),(c['ann'],(150,240,1.16))]),(dx,dy)))
        if t<l:pipbox(v,t,a+.1,'cough' if t>g-.05 else 'c')
        elif t<h:pipbox(v,t,l-.02,'lie')
        LB(v,t,a+.05,c['loop']-.03,'WHEN HE COUGHS','');LB(v,t,c['loop']+.02,l-.04,'A LOOP OF BOWEL','SLIPS OUT');LB(v,t,l+.02,s-.04,'LYING DOWN','',None,GRN);LB(v,t,s,h-.04,'IT SLIDES HOME','',None,GRN);LB(v,t,h+.02,c['ann']-.04,"THAT'S A HERNIA",'',None,GOLD)
    elif t<c['but']:                                       # a nuisance
        a=c['ann'];im=sinkman(t,0,.0);v,p=view(im,*keys(t,[(a,(150,214,1.24)),(c['but'],(150,224,1.14))]));LB(v,t,a+.03,c['but']-.04,'ANNOYING','NOT URGENT',None,GRN);tick(v,206,360,cl((t-c['nu'])/.2)) if t>c['nu'] else 0
    elif t<c['big']:                                       # the fridge
        a=c['but'];l=c['lift'];k=ss(t,l-.05,l+.62)*.86;w=(t>l)*(1.6*math.sin(t*46)*(1-.4*k));im=ROOM[1].copy();lamp(im,t);im[388:]=ramp(np.clip(.42+.08*np.sin(X_*.02+Y_*.09)-.12*((Y_%34)<2)+.05*noi(H,W,4,3),0,.99),mix(WOOD,np.uint8([16,24,44]),.35),.9)[388:];im[384:388]=(20,14,18);e=((X_-150)/110)**2+((Y_-436)/14)**2<1-.5*BB[:H,:W];im[e]=(im[e]*.45).astype(np.uint8);d=seq(FRI,k);put(im,d['im'],d['m'],150+w,250,1.0);v,p=view(im,*add3(keys(t,[(a,(158,300,1.30)),(l,(156,286,1.22)),(c['big'],(146,246,1.14))]),shake(t-l,4)));LB(v,t,a+.03,c['big']-.04,'TONIGHT HE','LIFTED A FRIDGE',None,GOLD)
        if l+.45<t:rings(v,*p(116,246),t,RD_,18)
    elif t<c['like']:                                      # a bigger loop, gripped
        a=c['big'];g=c['gr'];k=ss(t,a+.12,a+.95);fr=AN['A'][0] if k<.06 else seq(AN['B'],k) ;im=sec(fr,t,c=0,fa=phs(t),fv=t*.3);R=ringpos(AN['B'][-1]);v,p=view(im,*add3(keys(t,[(a,(150,214,1.30)),(c['grip'],(150,252,1.14)),(g+.12,(154,226,1.62)),(c['like'],(154,226,1.72))]),shake(t-g,7)));hud(v,t,0.,a+.1)
        if t>g:
            X0,Y0=p(*R)
            for sg in(-1,1):arrow(v,X0+sg*(66-8*math.sin(t*14)),Y0+3+sg*8,-sg,-sg*.12)
        LB(v,t,a+.05,c['grip']-.02,'A BIGGER LOOP','CAME THROUGH',None,GOLD);LB(v,t,c['grip']+.02,c['like']-.05,'THE GAP','GRIPPED IT')
    elif t<c['vein']:                                      # ring on a finger
        a=c['like'];k=ss(t,a+.25,c['sw']+.35);d=seq(FG,k);im=ramp(np.clip(.42+.10*noi(H,W,24,6)+.25*np.exp(-((X_-90)**2+(Y_-170)**2)/(2*100**2)),0,.99),hx('0c1420 14242e 1e3a40 2c5452 40706a'),.9);sh=np.roll(np.roll(d['m'],9,0),8,1);im[sh]=(im[sh]*.55).astype(np.uint8);im[d['m']]=d['im'][d['m']];cx,cy=d['c'];v,p=view(im,*keys(t,[(a,(150,250,1.14)),(c['vein'],(cx+18,cy+18,1.72))]));LB(v,t,a+.03,c['vein']-.04,'LIKE A RING ON','A SWOLLEN FINGER',None,GOLD)
        if t>c['sw']+.1:rings(v,*p(cx-16,cy-46),t,RD_,20)
    elif t<c['swell']:                                     # looking through the ring
        a=c['vein'];g=ss(t,c['sq']-.10,c['sq']+.45)*.96+.03*math.sin(t*8)*(t>c['sq']+.4);im,V,A,R=xsec(t,cl(g));v,p=view(im,*add3(keys(t,[(a,(150,250,1.14)),(c['swell'],(142,250,1.22))]),shake(t-c['sq']-.05,4)))
        if t>c['sq']-.1:
            for an in(.8,2.35,3.93,5.5):X0,Y0=p(150+math.cos(an)*(R+34),250+math.sin(an)*(R+34));arrow(v,X0,Y0,-math.cos(an),-math.sin(an))
        LB(v,t,a+.03,c['swell']-.04,'THE VEINS GET','SQUEEZED FIRST',p(V[0],V[1]+int(lp(18,4,g))),(90,140,240))
    elif t<c['then']:                                      # swelling feeds the grip
        a=c['swell'];k=.62*ss(t,a+.05,c['more'])+.38*ss(t,c['more']+.15,c['then']-.1);k=cl(k+.02*math.sin(t*9));m=c['more']
        if t<m-.0:fr=seq(AN['C'],k);z=keys(t,[(a,(150,250,1.14)),(m,(150,270,1.22))]);key='C'
        else:fr=seq(AN['CC'],k);z=keys(t,[(m,(150,240,1.12)),(c['tight'],(150,220,1.18)),(c['then'],(152,176,1.55))]);key='CC'
        im=sec(fr,t,c=col_(t),fa=phs(t),fv=t*.05);v,p=view(im,*z);hud(v,t,col_(t),a-1);X0,Y0=p(*ringpos(AN[key][-1]))
        if t>c['tight']:
            for sg in(-1,1):arrow(v,X0+sg*(74-8*math.sin(t*14)),Y0+3+sg*8,-sg,-sg*.12,(255,92,70),1.2)
        LB(v,t,a+.03,m-.04,'SO THE LOOP','SWELLS',None,GOLD,300 if False else 366);LB(v,t,m+.02,c['tight']-.03,'MORE SWELLING','');LB(v,t,c['tight'],c['then']-.04,'TIGHTER RING','')
    elif t<c['blood']+.42:                                 # now the artery too
        a=c['then'];im,V,A,R=xsec(t,.97,ss(t,a+.15,a+.62));v,p=view(im,*keys(t,[(a,(156,250,1.22)),(c['blood']+.42,(172,250,1.55))]));LB(v,t,a+.03,c['blood']+.40,'THEN NO FRESH','BLOOD GETS IN',p(A[0],A[1]+13));rings(v,*p(*A),t,RD_,26)
    elif t<c['tender']:                                    # pink, purple, dark
        a=c['blood']+.42;q=col_(t);b=0
        for u in(c['pink']+.05,PUR+.05,c['dark']+.05):b=max(b,math.exp(-max(0,t-u)*9)*(t>=u))
        im=sec(AN['CC'][-1] if int(t*3)%5 else AN['CC'][-2],t,c=q,fa=phs(t),fv=0.);v,p=view(im,*add3(keys(t,[(a,(152,186,1.5)),(c['pink']-.05,(150,246,1.14)),(c['tender'],(150,262,1.20))]),(0,-4*b)));hud(v,t,q,a-1)
        X0,Y0=p(*ringpos(AN['CC'][-1]))
        if t<c['pink']-.1:cv2.line(v,(X0-34,Y0-22),(X0+34,Y0-22),(255,70,60),4)
        LB(v,t,a+.02,c['pink']-.03,'NO FRESH BLOOD','');LB(v,t,c['pink']+.02,PUR-.03,'PINK','',None,(230,120,110));LB(v,t,PUR,c['dark']-.02,'PURPLE','',None,(150,78,152));LB(v,t,c['dark'],c['tender']-.03,'DARK','',None,(60,44,70))
    elif t<c['pain']:                                      # tender
        a=c['tender'];h=a+.34;k=ss(t,a,h);r=ss(t,h+.02,h+.14);im=torso(t,'A',1.15,(40-38*k+44*r,.2+.5*k*(1-r)),1.,jit=1.5*math.sin(t*50)*r);v,p=view(im,*add3(keys(t,[(a,(146,280,1.45)),(c['pain'],(150,284,1.60))]),shake(t-h,9)));LB(v,t,a+.03,c['pain']-.04,"IT'S TENDER",'NOW')
        if t>h:rings(v,*p(LX,LY),t,RD_,34);edge(v,RD_) if int(t*9)%2 else 0
    elif t<c['vom']:                                       # the pain rises
        a=c['pain'];k=ss(t,a,a+.75);bl=.12 if int(t*30)%28<3 else lp(.75,.42,k);im=BUST.face(open=(bl,bl),pup=(2.,2.),brow=.1,pain=round(lp(.55,1.,k),1),mouth=round(lp(.05,.30,k),1),pale=round(.25*k,1));m=BUST.m;bg=tback(1).copy();a_=nightc(im,.35);bg[m]=a_[m];v,p=view(bg,*add3(keys(t,[(a,(150,166,1.22)),(c['vom'],(150,176,1.42))]),(1.2*math.sin(t*43)*k,0)));sweat(v,p,t);pain(v,t,lp(.45,1.,k),a+.02);LB(v,t,a+.03,c['vom']-.04,'THE PAIN','KEEPS RISING')
    elif t<c['noth']:                                      # sick at the sink
        a=c['vom'];k=ss(t,a,a+.35);h=.5-.5*math.cos((t-a)*13);im=sinkman(t,1,0,vom=lp(.15,.62,k)+.36*h*k);v,p=view(im,*keys(t,[(a,(156,250,1.14)),(c['noth'],(172,270,1.32))]));LB(v,t,a+.03,c['noth']-.04,"HE'S VOMITING",'',None,GOLD)
    elif t<c['push']:                                      # nothing can pass
        a=c['noth'];im=sec(CR,t,c=2.,fa=0.,fv=0.,flow=False);beads(im,t,a);v,p=view(im,*keys(t,[(a,(140,210,1.14)),(c['push'],(140,262,1.42))]));hud(v,t,2.,a-1);LB(v,t,a+.03,c['push']-.04,'NOTHING','CAN PASS')
    elif t<c['dying']:                                     # the tempting answer
        a=c['push'];k=sine(t,a,a+.4);im=torso(t,'A',1.15-.4*k,(8*(1-k),1.),1.,jit=1.4*math.sin(t*52));v,p=view(im,*add3(keys(t,[(a,(146,276,1.50)),(c['dying'],(150,282,1.72))]),(0,0)));q=card(v,t-a-.02,'JUST PUSH','HARDER',60);cross(v,t-a-.62,*q);edge(v,RD_) if int(t*8)%2 else 0
    elif t<c['where']:                                     # what that would do
        a=c['dying'];x=ss(t,a+.25,c['where']-.10);im=sec(seq(AN['D'],x),t,c=2.,thr=-8.19*round(x*8)/8+.12,flow=False);v,p=view(im,*keys(t,[(a,(150,272,1.16)),(c['back'],(150,240,1.20)),(c['where'],(150,170,1.36))]));hud(v,t,2.,a-1);X0,Y0=p(150,lp(440,300,x))
        if x<.97:arrow(v,X0-40,min(Y0,340),0,-1,(255,92,70),1.5);arrow(v,X0+44,min(Y0,340),0,-1,(255,92,70),1.5)
        LB(v,t,a+.03,c['back']-.03,'A DYING PIECE','OF BOWEL');LB(v,t,c['back'],c['where']-.04,'BACK INSIDE HIM','')
    elif t<c['stuck']:                                     # smooth shirt, hidden loop
        a=c['where'];im=torso(t,'A',0.,None,1.);d=AN['D'][-1];g=.5+.5*math.sin(t*6);m=(d['pid']==4)&(d['a']>-7.0);sub=pal3(2.)[np.clip(np.floor(d['v']/256*9+1.4+Bz[:H,:W]*.8),0,8).astype(int)];cx,cy=LX+12,LY-34;s=.56;A_=np.float32([[s,0,cx-150*s],[0,s,cy-120*s]]);mm=cv2.warpAffine(m.astype(np.uint8),A_,(W,H),flags=0)>0;ee=cv2.warpAffine((d['e']&m).astype(np.uint8),A_,(W,H),flags=0)>0;aa=cv2.warpAffine(np.clip(sub,0,255).astype(np.uint8),A_,(W,H),flags=0);r=np.hypot(X_-cx,Y_-cy);dk=r<66;im[dk]=(im[dk]*.42+np.array([10,6,26])).astype(np.uint8);k=mm&dk&(BB[:H,:W]<.55+.45*g);im[k]=aa[k];im[ee&dk]=(200,150,220);k=np.abs(r-66)<1.6;im[k&(((np.arctan2(Y_-cy,X_-cx)*9+t*3)%2)<1.3)]=(240,226,200)
        v,p=view(im,*keys(t,[(a,(146,262,1.30)),(c['stuck'],(150,252,1.50))]));LB(v,t,a+.03,c['stuck']-.04,'WHERE NOBODY','CAN SEE IT')
    elif t<c['now']:                                       # three lamps, two doors
        a=c['stuck'];th=c['th'];on=(t>a+.12,t>c['t2']+.02,t>c['t3']+.02);op=ss(t,th+.05,th+.42);im=CW.copy();door(im,op,t)
        if op>.1:e=((np.abs(X_-150)<108*op+20)&(Y_>176));q=e&(BB[:H,:W]<.16*op);im[q]=(240,255,248)
        lamps(im,t,on);sign(im,t>th);trolley(im,lp(560,420,ss(t,a,a+.5))-30*ss(t,th,c['now']),t);v,p=view(im,*keys(t,[(a,(150,238,1.10)),(th+.42,(150,240,1.13)),(c['now'],(150,290,1.75))]));LB(v,t,th+.03,c['now']-.03,"THAT'S THEATRE",'NOW')
        if t<th and any(0<=t-u<.09 for u in(a+.12,c['t2']+.02,c['t3']+.02)):v[:]=np.clip(v.astype(int)+np.array([46,10,8]),0,255)
    elif t<c['iff']:                                       # the ring is opened; no waiting for a scan
        a=c['now'];x=ss(t,a+.25,a+.75);q=lp(2.,1.0,ss(t,a+.7,c['iff']));im=sec(seq(AN['F'],x),t,c=q,fa=(t-a)*.5*x,fv=(t-a)*.45*x);v,p=view(im,*add3(keys(t,[(a,(152,206,1.6)),(c['scan'],(150,232,1.30)),(c['iff'],(150,222,1.18))]),shake(t-a-.3,5)));X0,Y0=p(*ringpos(AN['F'][0]))
        if a+.18<t<a+.9:
            for sg in(-1,1):arrow(v,X0+sg*(44+26*x),Y0+2,sg,0,(80,226,190))
        if t>=c['scan']-.05:z=card(v,t-c['scan']+.05,'WAIT FOR','A SCAN',330);cross(v,t-c['slow'],*z)
        hud(v,t,q,a-1)
    else:                                                  # another man, another morning
        a=c['iff'];s=c['still'];gd=c['good'];ak=c['ask'];w=c['wh'];k=ss(t,s-.25,s-.05);A=.8*(1-ss(t,s-.08,s+.28));g=34*(1-k)+30*ss(t,s+.55,s+.8)
        if t>w:p2=w+.62;A=.8*ss(t,w-.05,w+.12)*(1-ss(t,p2-.06,p2+.12));g=34*(1-ss(t,p2-.2,p2-.04))
        im=torso(t,'B',A,(g,1-g/34),0.);v,p=view(im,*keys(t,[(a,(140,272,1.34)),(s+.3,(146,280,1.50)),(ak,(150,268,1.30)),(DUR,(140,262,1.12))]))
        if ak<=t<w:v,p=view(sinkman(t,0,0,who='B'),*keys(t,[(ak,(160,226,1.16)),(w,(156,214,1.26))]))
        if t<ak:LB(v,t,a+.03,gd-.04,'YOUR LUMP STILL','GOES BACK?',None,GRN);LB(v,t,gd,ak-.03,'GOOD','',None,GRN);tick(v,120,384,cl((t-gd)/.2),15) if gd<t else 0
        else:cal(v,138,22,ss(t,ak,ak+.18),t,(t-ak-.35)/.4);LB(v,t,ak+.03,w-.03,'ASK ABOUT','FIXING IT',None,GRN);LB(v,t,w,LOOP-.03,'WHILE IT','STILL GOES BACK',None,GRN)
    return cuts(v,t,C,['ton','so','groin','cough','ann','but','big','like','vein','swell','more','then',c['blood']+.42,'tender','pain','vom','noth','push','dying','where','stuck','now','iff','ask','wh',LOOP])
if __name__=='__main__':main('tightring',frame,DUR,sys.argv)
