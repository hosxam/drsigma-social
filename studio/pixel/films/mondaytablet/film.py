"""A new tablet on Monday, shaking by Friday: a button that will not come up."""
import sys;sys.path.insert(0,'/home/claude/px/vid/mondaytablet')
from scen import *
import kit;os.chdir('/home/claude/px')
C,DUR=cues('mondaytablet',dict(fri=('on friday',0,-.05),shaking=('shaking hes',0,-.22),soak=('soaked',0,-.06),sure=('and hes',0,-.06),panic=('is it panic',0,-.05),prick=('prick',0,-.10),num=('2 4',0,-.05),fear=('thats not',0,-.08),notf=('fear',0,-.02),brain=('thats a',0,-.07),out=('running',0,-.05),adr=('the shaking',0,-.10),pull=('pulling',0,-.02),alarm=('alarm',0,-.10),who=('so who',0,-.09),go=('go into',0,-.06),panc=('pancreas',0,-.10),cells=('these cells',0,-.10),wait=('wait for',0,-.08),meal=('meal and',0,-.12),then=('and then',0,-.05),let=('let out',0,-.05),but=('but this',0,-.08),holds=('holds',0,-.05),down=('button down',0,-.02),called=('its called',0,-.05),food=('food or',0,-.06),keeps=('the insulin',0,-.05),lunch=('and he skipped',0,-.09),give=('so give',0,-.10),vein=('into a vein',0,-.08),drowsy=('drowsy',0,-.30),smiles=('he smiles',0,-.08),coat=('he wants',0,-.04),notyet=('not yet',0,-.04),kid=('look at',0,-.12),weak=('when theyre',0,-.06),some=('some of',0,-.10),stay=('stay in',0,-.05),runs=('the sugar you',0,-.10),still=('and the tablet',0,-.08),keep=('so keep',0,-.10),chk=('and keep',0,-.05),read=('read his',0,-.12),new=('whats new',0,-.06),newr=('new and',0,-.08),clear=('and can',0,-.09),nerves=('nothing was',0,-.10),mon=('mondays',0,-.16),work=('still at',0,-.05)),tail=1.0)
c=C;MAG=(214,50,130);AMB=(230,160,40);TEAL=(30,150,140);CY=(30,180,190)
import film3 as F3,inspect
exec(inspect.getsource(F3.label).replace("y=min(y,366) if y>200 else y","y=int(y)"),globals().update({k:v for k,v in vars(F3).items() if k not in globals() and not k.startswith('__')}) or globals())
def LB(v,t,a,b,s1,s2='',ptr=None,acc=RED,y=None):label(v,t,a,b,s1,s2,26,(374 if s2 else 398) if y is None else y,ptr,acc)
def keys1(t,K):return keys(t,[(a,(b,)) for a,b in K])[0]
def level(t):
    n=c['cells']
    if t<n:return .17
    if t<c['give']:return keys1(t,[(n,.60),(c['meal'],.60),(c['meal']+.45,.84),(c['let']+.1,.84),(c['but']-.05,.60),(c['down'],.60),(c['lunch']-.1,.26),(c['give'],.17)])
    G=[(c['give'],.17),(c['give']+.5,.18),(c['drowsy']+.4,.62),(c['runs'],.62),(c['still'],.38),(c['keep'],.18)];a=c['keep'];m=(c['read']-a)/len(GR);G+=[(a+.12+i*m*.98,g) for i,g in enumerate(GR) if i>0];return keys1(t,G)
def sway(t,x,y,z):return x+1.6*math.sin(t*1.9),y+1.3*math.cos(t*1.5),z
def frame(t):
    lv=level(t)
    if t<c['shaking']:                                  # the cup, the box, the week on the wall
        f=c['fri'];sh=lp(.55,1,ss(t,0,.12)) if t<f else 1.;td=keys1(t,[(0,0),(f,0),(f+.34,4),(f+9,4)]);im=kitchen(t,sh,td,1.,0,0,.16)
        v,p=view(im,*keys(t,[(0,(156,266,1.15)),(.95,(156,262,1.12)),(f,(154,262,1.12)),(c['shaking'],(152,262,1.14))]))
        LB(v,t,.04,f-.03,'MONDAY:','A NEW TABLET',None,MAG,26);LB(v,t,f+.03,c['shaking']+.02,'FRIDAY','',None,AMB,26)
    elif t<c['prick']:                                  # his face
        a,s,pa=c['shaking'],c['sure'],c['panic'];w=ss(t,s-.05,s+.3);z=ss(t,pa-.05,pa+.2);im=face(t,0,-24,sweat=lp(.55,1,ss(t,a,c['soak']+.3)),shk=.9,open=(1.08+.26*w,)*2,worry=1.,brow=(.45+.35*w,)*2,pale=.35+.25*w,gaze=(1.6*math.sin(t*2.6)*(1-z),0),o=.10+.16*w+.06*math.sin(t*9),pup=1.75+.8*w)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(s,(150,262,1.20)),(pa,(150,240,1.42)),(c['prick'],(150,236,1.50))]))
        LB(v,t,a+.10,c['soak']-.02,'SHAKING','',None,AMB);LB(v,t,c['soak']+.02,s-.03,'SOAKED IN SWEAT','',None,CY);LB(v,t,s+.02,pa-.04,'SURE SOMETHING','TERRIBLE IS COMING');LB(v,t,pa+.02,c['prick']-.03,'IS IT PANIC?')
        if t>s and int(t*7)%2:edge(v,(224,40,50))
    elif t<c['fear']:                                   # finger, drop, number
        a,n=c['prick'],c['num'];q=t-a;im=DARK.copy();fx,fy=150,200+1.5*math.sin(t*47);sc=1.05;on=t>n-.03;mx,my=152,fy+lp(330,162,ss(t,a+.34,a+.66));r=7*ss(t,a+.30,a+.55)
        meter(im,mx,my,.92,t,'2.4' if on else None,(255,96,90),None,True)
        if not on and t>a+.62:d=int(t*8)%4;[cv2.circle(im,(int(mx-20+i*20),int(my-34)),4,(120,220,190) if i<=d else (30,80,80),-1) for i in range(3)]
        finger(im,fx-3,fy-2,sc);blood(im,fx+3,fy+7,r)
        y=lp(-120,fy-116,ss(t,a-.05,a+.17));y=lp(y,-140,ss(t,a+.26,a+.44));putd(im,PR['lan'],fx+4,y,.95,0) if y>-130 else None
        if .16<q<.30:cv2.circle(im,(int(fx+4),int(fy)),int(8+190*(q-.16)),(255,230,200),2)
        v,p=view(im,*keys(t,[(a,(166,214,1.30)),(a+.55,(152,250,1.14)),(n-.08,(152,270,1.16)),(n+.22,(152,318,1.62)),(c['fear'],(152,320,1.68))]))
        LB(v,t,a+.03,n-.12,'PRICK HIS FINGER','',None,RED);LB(v,t,n+.10,c['fear']-.03,'BLOOD SUGAR: 2.4','',None,RED)
        if on:flash(v,t-n);edge(v,(224,40,50)) if int(t*7)%2 else None
    elif t<c['brain']:                                  # the tempting answer falls
        a=c['fear'];im=face(t,0,-6,sweat=1,shk=.9,open=(1.2,)*2,worry=1.,brow=(.7,.7),pale=.5,o=.2,pup=2.4);v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['brain'],(150,262,1.22))]));bx=card(v,t-a+.06,'IT\'S','JUST PANIC',340);cross(v,t-c['notf'],*bx) if t>c['notf'] else None
    elif t<c['adr']:
        a=c['brain'];k=lp(.05,.80,ss(t,c['out']-.2,c['adr']-.15));im=brain(t,k);v,p=view(im,*keys(t,[(a,(150,250,1.30)),(c['adr'],(150,240,1.12))]));LB(v,t,a+.05,c['adr']-.04,'A BRAIN RUNNING','OUT OF SUGAR',None,AMB)
    elif t<c['who']:
        a,pu,al=c['adr'],c['pull'],c['alarm'];pr=ss(t,pu+.05,al);on=1. if t>=al else 0.;im=alarm(t,pr,on);dx,dy=shake(t-al,9);x,y,z=keys(t,[(a,(150,250,1.12)),(pu,(150,262,1.22)),(c['who'],(150,258,1.12))]);v,p=view(im,x+dx,y+dy,z)
        LB(v,t,a+.03,pu-.03,'THE SHAKING','IS ADRENALINE',None,AMB);LB(v,t,pu+.02,c['who']-.03,'PULLING','THE FIRE ALARM')
        if on and int(t*9)%2:edge(v,(255,60,50))
    elif t<c['cells']:
        a,g,n=c['who'],c['go'],c['panc']
        if t<n+.12:
            op=ss(t,g-.02,g+.28);im=bodyv(t,op,1-ss(t,a,g-.1));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(g,(150,290,1.18)),(n+.12,(PC[0],PC[1],2.5))]));LB(v,t,a+.03,g-.03,'WHO TOOK','THE SUGAR?',None,AMB);LB(v,t,g+.05,n+.10,'GO INSIDE','',None,TEAL)
        else:
            im=bigpan(t);v,p=view(im,*keys(t,[(n+.12,(140,250,1.12)),(c['cells'],(150,240,1.9))]));LB(v,t,n+.12,c['cells']-.02,'HIS PANCREAS','',None,AMB)
    elif t<c['wait']+.02:                               # small islets in it
        a=c['cells'];im=islet(t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['wait'],(150,262,1.75))]));LB(v,t,a+.03,c['wait']+.0,'THESE CELLS','MAKE INSULIN',None,CY)
    elif t<c['but']:                                    # normal: press, a little insulin, let go
        a,m,l=c['wait'],c['meal'],c['let'];pr=ss(t,m+.22,m+.36)*(1-ss(t,c['but']-.34,c['but']-.18));fl=ss(t,l-.1,l+.25)*(1-ss(t,c['but']-.25,c['but']-.05));im=betacell(t,pr,fl,lv,None,.15+.35*fl)
        y=124;x=lp(-90,48,ss(t,m-.16,m+.10));x=lp(x,-90,ss(t,c['but']-.42,c['but']-.1))
        if t>m+.02:                                      # sugar from the meal lands on the button
            for i in range(9):
                u=(t-m-.05-i*.055)/.30
                if 0<u<1:sugar(im,lp(62,150+(i%3-1)*18,u),lp(116,122,u*u)-34*math.sin(math.pi*u),8)
                elif u>=1 and pr>.1:sugar(im,150+(i%5-2)*17,BY(pr)-3-6*(i%2),8)
        if x>-88:putd(im,PLATE['steak'],x,y,.44,0)
        v,p=view(im,*keys(t,[(a,(150,215,1.12)),(m,(150,215,1.12)),(l,(152,250,1.22)),(c['but'],(150,215,1.12))]))
        LB(v,t,a+.04,m-.02,'THEY WAIT','',None,CY);LB(v,t,m+.0,l-.03,'FOR A MEAL','',None,AMB);LB(v,t,l+.02,c['but']-.03,'THEN LET','INSULIN OUT',None,CY)
    elif t<c['lunch']:                                  # the tablet sits on the button
        a,h,d,f=c['but'],c['holds'],c['down'],c['food'];pr=ss(t,h-.02,h+.10);fl=ss(t,h+.05,d+.2);y=lp(-50,BY(0)-22,ss(t,a-.05,h)**1.6);y=y if t<h else BY(pr)-22;ro=lp(-70,-3,ss(t,a,h));im=betacell(t,pr,fl,lv,(150,y,ro),.2+.8*ss(t,h,d+1),ss(t,h,h+.2)*(.7+.3*math.sin(t*9)))
        for j in range(3):                               # it keeps pushing
            if t>h+.1:q=(t*1.6+j/3)%1;yy=int(y-46+24*q);[cv2.line(im,(150+s*54,yy-5),(150+s*(54+s2*7),yy-12),(255,220,240),2) for s in(-1,1) for s2 in(-1,1)] if q<.8 else None
        if t>f-.05:                                      # full plate, empty plate, no difference
            s=PLATE['steak'] if t<c['food']+.42 else EMPTY;x=lp(-90,46,ss(t,f-.05,f+.14)) if t<f+.42 else 46;im2=im;putd(im2,s,x,124,.46+.04*(1-ss(t,f+.42,f+.55))*(t>f+.42),0)
        dx,dy=shake(t-h,8);x,yv,z=keys(t,[(a,(150,215,1.12)),(h,(150,186,1.46)),(d+.1,(150,180,1.58)),(c['called']+.25,(150,190,1.36)),(f,(150,215,1.12)),(c['lunch'],(150,208,1.16))]);v,p=view(im,x+dx,yv+dy,z)
        LB(v,t,a+.05,h-.02,'BUT THIS TABLET','',None,MAG);LB(v,t,h+.02,c['called']-.03,'HOLDS THE','BUTTON DOWN',None,MAG);LB(v,t,c['called']+.02,f-.03,'A SULFONYLUREA','',None,MAG);LB(v,t,f+.02,c['keeps']-.02,'FOOD OR NO FOOD','',None,AMB);LB(v,t,c['keeps']+.03,c['lunch']-.03,'THE INSULIN','KEEPS COMING',None,CY)
    elif t<c['give']:                                   # he skipped lunch
        a=c['lunch'];im=TABLE.copy();putd(im,EMPTY,150,236,1.22+.02*math.sin(t*3),0);tabm(im,150,236,17,20);k=((X-150)/26)**2+((Y-240)/20)**2;x=lp(400,262,ss(t,a-.05,a+.2));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['give'],(150,238,1.34))]));LB(v,t,a+.03,c['give']-.03,'HE SKIPPED LUNCH');edge(v,(224,40,50)) if int(t*7)%2 else None
    elif t<c['vein']:
        a=c['give'];im,q=drip(t,.92);v,p=view(im,*keys(t,[(a,(150,214,1.13)),(c['vein'],(150,236,1.22))]));LB(v,t,a+.03,c['vein']-.03,'GIVE HIM SUGAR','',None,GRN)
    elif t<c['drowsy']:
        a=c['vein'];im=veinhand(t);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(c['drowsy'],(156,216,1.40))]));LB(v,t,a+.03,c['drowsy']+.0,'INTO A VEIN...','',None,GRN)
    elif t<c['smiles']:
        a=c['drowsy'];o=.42+.12*math.sin(t*6);im=face(t,0,-24+5*ss(t,a,a+.4),sweat=.7,shk=.12,open=(o,o),worry=.4,pale=.6,o=.05,shade=(.82,.86,.98));v,p=view(im,*keys(t,[(a,(150,262,1.14)),(c['smiles'],(150,262,1.20))]));LB(v,t,a+.02,c['smiles']-.03,'...IF HE\'S DROWSY','',None,GRN)
    elif t<c['kid']:                                    # he smiles, he wants his coat, not yet
        a,co,ny=c['smiles'],c['coat'],c['notyet'];s=ss(t,a-.05,a+.2);im=face(t,int(-46*ss(t,co-.02,co+.22)),-24,sweat=.18,shk=0.,open=(1.,1.),smile=1.7*s,brow=(.15,.15),pale=.25*(1-s),gaze=(3.2*ss(t,co,co+.2),0))
        if t>co-.02:
            y=lp(-200,250,ss(t,co-.02,co+.24));cv2.line(im,(236,0),(236,int(y-118)),(40,24,20),5);putd(im,PR['coat'],236,y,.86,3.5*math.sin((t-co)*7)*math.exp(-2*max(0,t-co)))
        v,p=view(im,*keys(t,[(a,(150,250,1.22)),(co,(150,256,1.14)),(c['kid'],(160,256,1.12))]))
        LB(v,t,a+.02,co-.02,'HE SMILES','',None,GRN);LB(v,t,co+.02,ny-.62,'HE WANTS HIS COAT','',None,BLU)
        if t>ny-.62:bx=card(v,t-ny+.62,'SEND HIM','HOME',300);cross(v,t-ny,*bx) if t>ny else None
        LB(v,t,ny+.04,c['kid']-.02,'NOT YET')
    elif t<c['some']:
        a,w=c['kid'],c['weak'];k=ss(t,w+.05,w+.45);im=kidneys(t,k);v,p=view(im,*keys(t,[(a,(150,250,1.60)),(a+.4,(150,250,1.22)),(c['some'],(150,236,1.40))]));LB(v,t,a+.03,w-.03,'LOOK AT','HIS KIDNEYS',None,MAG);LB(v,t,w+.02,c['some']-.03,'WHEN THEY\'RE','WEAK',None,AMB)
    elif t<c['runs']:
        a,s=c['some'],c['stay'];im=kidcut(t,a);v,p=view(im,*keys(t,[(a,(120,262,1.12)),(s,(130,258,1.22)),(c['runs'],(150,250,1.45))]));LB(v,t,a+.03,s-.03,'SOME OF THESE','TABLETS',None,MAG);LB(v,t,s+.02,c['runs']-.03,'STAY FOR','MUCH LONGER',None,MAG)
    elif t<c['still']:
        a=c['runs'];k=ss(t,a-.1,c['still']-.3);im,q=drip(t,.92*(1-k),1. if k<.96 else 0.);v,p=view(im,*keys(t,[(a,(150,216,1.13)),(c['still'],(150,214,1.20))]));LB(v,t,a+.03,c['still']-.03,'THE SUGAR','RUNS OUT',None,AMB)
    elif t<c['keep']:
        a=c['still'];im=betacell(t,1,1,lv,(150,BY(1)-22+1.2*math.sin(t*20),-3),1,.7+.3*math.sin(t*9));v,p=view(im,*keys(t,[(a,(150,184,1.5)),(a+.5,(150,215,1.12)),(c['keep'],(150,188,1.40))]));LB(v,t,a+.03,c['keep']-.03,'THE TABLET IS','STILL PRESSING',None,MAG);edge(v,(224,40,50)) if int(t*7)%2 else None
    elif t<c['read']:                                   # keep him, check, check, check
        a,b,e=c['keep'],c['chk'],c['read'];im=HOSP.copy();u=(t-a)/(e-a);n=len(GR);g=min(1,(u*n*1.02+.6)/n);ph=(u*n*1.02)%1;meter(im,118,308,.98,t,None,(0,0,0),g);cx,cy,R=54,130,30;clock(im,cx,cy,R,1+5*u)
        fx=lp(176,118,math.sin(math.pi*ph)**.7);finger(im,fx-2,146+3*math.sin(t*3),.80);blood(im,fx+2,153+3*math.sin(t*3),5)
        v,p=view(im,*keys(t,[(a,(150,244,1.12)),(e,(140,250,1.20))]));LB(v,t,a+.03,b-.02,'KEEP HIM','',None,GRN);LB(v,t,b+.02,e-.04,'KEEP CHECKING','',None,GRN)
    elif t<c['clear']:
        a,n=c['read'],c['new'];im=druglist(t,1+2.95*cl((t-a-.10)/(n-a-.2)) if t<n else 9,ss(t,c['newr']-.02,c['newr']+.25),0);v,p=view(im,*keys(t,[(a,(150,236,1.12)),(n,(150,240,1.13)),(n+.35,(150,262,1.18)),(c['clear'],(150,264,1.20))]));LB(v,t,a+.03,n-.03,'READ HIS WHOLE','DRUG LIST',None,BLU);LB(v,t,n+.02,c['clear']-.03,'WHAT\'S NEW?','',None,MAG)
    elif t<c['nerves']:
        a=c['clear'];im=kidneys(t+3,.55);v,p=view(im,*keys(t,[(a,(150,250,1.5)),(c['nerves'],(150,250,1.2))]));LB(v,t,a+.03,c['nerves']-.03,'CAN HIS KIDNEYS','CLEAR IT?',None,MAG)
    elif t<c['mon']:
        a=c['nerves'];im=face(t,0,-24,sweat=0,shk=0,open=(1.,1.) if not a+.55<t<a+.68 else (.05,.05),smile=.35,brow=(.05,.05));v,p=view(im,*keys(t,[(a,(150,250,1.30)),(c['mon'],(150,256,1.14))]));LB(v,t,a+.03,c['mon']-.03,'NOTHING WRONG','WITH HIS NERVES',None,GRN)
    else:                                               # Monday, a quiet cup, then it starts again
        a,w=c['mon'],c['work'];sh=.9*ss(t,DUR-.62,DUR-.05);im=kitchen(t,sh,0,1.,0,0,DUR-.22 if t>DUR-.25 else None);k=ss(t,a,a+.3);v,p=view(im,*keys(t,[(a,(98,200,1.75)),(a+.45,(100,206,1.62)),(w+.1,(154,262,1.14)),(DUR-.30,(154,262,1.12)),(DUR,(156,266,1.15))]));LB(v,t,a+.05,w-.04,'MONDAY\'S TABLET','',None,MAG,26);LB(v,t,w+.0,DUR-.10,'WAS STILL','AT WORK',None,MAG,26)
    if c['num']+.05<t<c['mon'] and not c['prick']<t<c['num']+.05:bar(v,t,lv,int(lp(-60,22,ss(t,c['num']+.05,c['num']+.25))) if t<c['num']+.3 else 22)
    return cuts(v,t,C,['shaking','prick','fear','brain','adr','who','cells','wait','lunch','give','vein','drowsy','smiles','kid','some','runs','still','keep','read','clear','nerves','mon']+[c['panc']+.12])
def clock(im,x,y,r,h):
    cv2.circle(im,(x+4,y+5),r+4,(10,14,34),-1);cv2.circle(im,(x,y),r+4,(16,14,26),-1);cv2.circle(im,(x,y),r+3,(230,160,50),-1);cv2.circle(im,(x,y),r,(16,14,26),-1);cv2.circle(im,(x,y),r-1,(250,244,228),-1)
    for i in range(12):a=i*math.pi/6;q=.72 if i%3==0 else .84;cv2.line(im,(int(x+r*q*math.sin(a)),int(y-r*q*math.cos(a))),(int(x+(r-3)*math.sin(a)),int(y-(r-3)*math.cos(a))),(40,30,50),2 if i%3==0 else 1)
    for a,l,w,cc in((h*math.pi/6,.48,4,(30,24,40)),(h*2*math.pi,.74,2,(210,40,50))):cv2.line(im,(x,y),(int(x+r*l*math.sin(a)),int(y-r*l*math.cos(a))),cc,w)
    cv2.circle(im,(x,y),3,(30,24,40),-1)
def _table():
    gr=noise(H,W,1.5,8,14.);v=.52+.10*gr+.05*noise(H,W,9,2,4.)-.0005*(Y-200)-.0008*(X-150);im=ramp(np.clip(v,0,.99),hx('220c08 401a0e 632c16 884220 ac5e30 cc8048 e6a66c'),.9).astype(np.uint8)
    u=Y+.42*X;k=(np.abs((u%60)-30)<18)&(X>10);im[k]=np.clip(im[k]*np.array([1.22,1.14,.86])+8,0,255).astype(np.uint8)
    for y in(130,262,396):im[y:y+2]=(im[y:y+2]*.45).astype(np.uint8)
    for x,kd in((34,0),(268,1)):                          # clean fork and knife
        for dx,cc in((6,None),(0,(20,18,30)),(0,(176,190,206))):
            w=9 if cc==(20,18,30) or cc is None else 6;P=(x+dx,390),(x+dx,250)
            if cc is None:im[150:392,x+2:x+12]=(im[150:392,x+2:x+12]*.6).astype(np.uint8);continue
            cv2.line(im,*P,cc,w)
            if kd:cv2.ellipse(im,(x-2,205),(9 if w==9 else 7,52),0,0,360,cc,-1)
            else:
                cv2.ellipse(im,(x,236),(13 if w==9 else 11,18),0,0,180,cc,-1)
                for j in range(4):cv2.line(im,(x-10+j*7,238),(x-10+j*7,182),cc,5 if w==9 else 3)
        cv2.line(im,(x-1,386),(x-1,256),(244,250,255),1)
    return im
TABLE=_table()
if __name__=='__main__':main('mondaytablet',frame,DUR,sys.argv)
