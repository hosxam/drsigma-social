import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/hcm')
from hscen import *
C,DUR=cues('hcm',dict(fit=('hes the fittest',0,-.03),why=('so why',0,-.02),look=('look inside',0,-.06),wall=('this wall',0,-.08),thick=('too thick',0,0.),born=('he was born',0,-.08),grew=('and it grew',0,-.08),way=('the way out',0,0.),rest=('at rest',0,-.08),blood=('the blood gets',0,-.05),now=('now he runs',0,-.08),sqz=('the heart squeezes',0,-.08),fast=('it beats',0,-.05),less=('so theres less',0,-.05),lessb=('and with less',0,-.08),walls=('the walls',0,-.02),valve=('the valve',0,-.08),suck=('sucked',0,-.05),door=('and the door',0,-.04),shut=('shuts',0,.05),
  hard=('the harder',0,-.08),small=('the smaller',0,-.04),scar=('and that thick',0,-.08),badly=('and badly',0,-.02),one=('so one bad',0,.38),beat=('beat is',0,-.02),en=('enough',0,-.04),faint=('he fainted last',0,-.06),said=('they said',0,-.04),but=('but he',0,.30),wrun=('running',0,-.02),nota=('not after',0,-.05),heat=('thats not the heat',0,-.08),hrt=('thats the heart',0,-.08),until=('until you',0,-.04),
  uncle=('his uncle',0,-.06),nob=('nobody asked',0,-.04),ask=('so ask',0,-.06),listen=('listen',0,-.08),scan=('and scan',0,-.08),plays=('before he',0,-.02),fam=('and his family',0,-.08),end=('the fittest',1,-.08),last=('nobody looked',0,-.05)),tail=1.05)
c=C;RUN,FALL,TOR=[pickle.load(open(HERE+f'a_{n}.pkl','rb')) for n in('run','fall','torso')]
HND=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'));WH=(246,241,226);CYN=(50,150,220)
def warm(d):return dict(im=np.clip(d['im']*np.array([.86,.76,.70]),0,255).astype(np.uint8),m=d['m'],tip=d['tip'])
HND={k:warm(d) for k,d in HND.items()}
def recol(d,h,s=1.):
    q=cv2.cvtColor(d['im'],cv2.COLOR_RGB2HSV).astype(int);k=(q[...,0]>118)&(q[...,0]<150)&(q[...,1]>60);q[...,0][k]=h;q[...,1][k]=np.clip(q[...,1][k]*s,0,255);k=(q[...,0]>28)&(q[...,0]<45)&(q[...,1]>90);q[...,0][k]=8;return dict(im=cv2.cvtColor(q.astype(np.uint8),cv2.COLOR_HSV2RGB),m=d['m'],hp=d['hp'])
def flipd(d):return dict(im=d['im'][:,::-1],m=d['m'][:,::-1],hp=(430-d['hp'][0],d['hp'][1]))
MATE=[flipd(d) for d in RUN];RIV=[recol(d,20,.9) for d in RUN]
run=lambda t,f=28.:RUN[int(t*f)%14]
# ---------- the two gauges: heart rate and how open the exit is
def stopped(t):return .62<=t<c['look'] or c['beat']+.35<=t<c['faint'] 
def hr(t):
    K=[(0,186),(.5,188),(c['look'],178),(c['wall']-.02,178),(c['wall'],62),(c['now']+.1,62),(c['now']+1.0,118),(c['less'],156),(c['valve'],172),(c['hard'],178),(c['scar'],184),(c['beat'],186),(c['end']-.02,150),(c['end'],174),(DUR+1,184)];return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def bps(t):       # visual beats per second (slowed so the eye can follow)
    K=[(0,2.6),(c['look'],2.6),(c['wall'],1.02),(c['now'],1.02),(c['sqz'],1.35),(c['fast'],1.5),(c['fast']+.5,2.3),(c['valve'],2.3),(c['hard'],2.6),(DUR+1,2.6)];return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
_T=np.arange(0,DUR+2,.01);_B=np.cumsum([bps(x) for x in _T])*.01;_B-=np.interp(c['rest']+.12,_T,_B)-20.;PHB=lambda t:float(np.interp(t,_T,_B))
def beat(t):
    """phase -> squeeze, mitral open, aortic open"""
    p=PHB(t)%1;sq=ss(p,0,.16)*(1-ss(p,.44,.62));return sq,ss(p,.60,.74)*(1-ss(p,.94,1.)),ss(p,.05,.12)*(1-ss(p,.42,.50)),p
sev=lambda t:float(np.interp(t,[c['sqz'],c['fast'],c['lessb'],c['walls']+.4,c['valve']],[.0,.18,.34,.70,.80]))
def heart_state(t):
    sq,mo,ao,p=beat(t);th=1.;fl=0.;sam=0.
    if t<c['wall']+.9 and t>=c['wall']:pass
    if c['grew']<=t<c['rest']:th=ss(t,c['grew']+.20,c['way']+.25)
    if t<c['sqz']:sq*=.62;sam=.10*sq*th
    elif t<c['valve']:s=sev(t);fl=s;sq*=.70+.3*s;sam=sq*(.12+.62*s)
    elif t<c['hard']:                                    # one long slow beat
        a=c['valve'];sq=lp(.55,1.,ss(t,a,c['suck']));mo=0;fl=.85;sam=lp(.25,.80,ss(t,c['suck']-.02,c['suck']+.45))+.20*ss(t,c['shut']-.16,c['shut']+.02);ao=1-.55*sam
    elif t<c['scar']:
        s=ss(t,c['hard'],c['small']+.5);fl=.6+.4*s;p=beat(t)[3];sam=max(sq*(.6+.4*s),.86*s);sq=max(sq,.5*s);mo*=1-s
    return sq,th,fl,mo,sam,ao
def flowrate(t):
    if t>=c['valve']:return .30*(1-ss(t,c['suck'],c['shut']))+.012
    sq,mo,ao,p=beat(t);return (.05+.62*max(sq*ao,mo*.8))*(bps(t)/1.02)**.6
_F=np.cumsum([flowrate(x) for x in _T])*.01*.62
_pt=np.array([(250,150),(236,186),(214,232),(214,286),(204,330),(188,352),(176,320),(0,268),(152,214),(150,180),(150,110),(146,-20)],float)
def rbcs(im,t,sq,th,fl,sam,sx,lx,ly,n=58):
    P=_pt.copy();P[7]=((sx+lx)/2,ly);half=np.array([24,22,20,13,14,12,14,max(0,(lx-sx)/2-6),13,16,16,15]);C_=spl(P,240,False);hw=np.interp(np.linspace(0,11,240),np.arange(12),half);base=float(np.interp(t,_T,_F));r=np.random.default_rng(7);sh=(lx-sx)<10;q=[]
    for i in range(int(n*(1-.42*fl))):
        u=(r.random()+base*r.uniform(.94,1.06))%1;o=r.uniform(-1,1);ph=r.uniform(0,6.3)
        if sh and .52<u<.74:u=.40+.12*r.random()
        j=min(239,int(u*239));a=C_[j];b=C_[min(239,j+1)]-C_[max(0,j-1)];b/=np.linalg.norm(b)+1e-6;x=a[0]-b[1]*o*hw[j]+1.2*math.sin(t*5+ph);y=a[1]+b[0]*o*hw[j]+1.2*math.cos(t*4+ph);q.append((x,y,ph))
    for x,y,ph in q:
        x,y=int(x),int(y)
        if not(4<x<W-5 and 4<y<H-5):continue
        w=4 if math.sin(ph+t*3)>-.3 else 3;cv2.ellipse(im,(x,y),(w+1,5),0,0,360,(44,4,14),-1);cv2.ellipse(im,(x,y),(w,4),0,0,360,(222,44,48),-1);cv2.ellipse(im,(x,y),(max(1,w-2),2),0,0,360,(150,18,34),-1);im[y-3:y-1,x-2:x]=(255,168,146)
def section(t,st=None,cells_=True,glow=0.):
    sq,th,fl,mo,sam,ao=st or heart_state(t);im=wall(sq,th,fl).copy();hx_=float(sept(262,sq,th,fl))
    J=im.copy();g,sx,lx,ly=valve(J,sq,th,fl,mo,sam,ao);
    if cells_:rbcs(im,t,sq,th,fl,sam,sx,lx,ly)
    g,sx,lx,ly=valve(im,sq,th,fl,mo,sam,ao)
    if glow>0:
        k=(X_>np.interp(Y_[:,0],[205,300,420],[100,108,160])[:,None])&(X_<sept(Y_[:,0],sq,th,fl)[:,None]-1)&(Y_>212)&(Y_<392)&(TL<.36*glow);im[k]=np.clip(im[k]*.6+np.array([255,220,130])*.45,0,255)
    return im,g,sx,lx,ly
GMAX=27.
def exitv(t):
    """0..1, the narrowest the way out gets on this beat (smoothed so the gauge can be read)"""
    if t<c['rest']:
        return lp(1.,.78,ss(t,c['grew']+.2,c['way']+.25)) if t>=c['grew'] else .78
    K=[(c['rest'],.78),(c['now'],.78),(c['sqz'],.76),(c['fast'],.62),(c['lessb'],.50),(c['valve'],.34),(c['suck'],.28),(c['suck']+.45,.12),(c['shut']-.1,.10),(c['shut']+.02,0.),(c['hard'],0.),(c['hard']+.03,.46),(c['small'],.30),(c['small']+.9,.06),(DUR,.06)];return float(np.interp(t,[a for a,_ in K],[b for _,b in K]))
def box(v,x0,y,w,h,col):
    v[y+3:y+h+3,x0+3:x0+w+3]=(6,6,10);v[y-2:y+h+2,x0-2:x0+w+2]=(18,16,24);v[y:y+h,x0:x0+w]=(8,20,28);v[y:y+2,x0:x0+w]=col
def hud(v,t,ex=True,y=26):
    st=stopped(t);col=(255,74,88) if st or hr(t)>150 else (255,190,70) if hr(t)>100 else (70,240,170);x0,w=(140,116) if ex else (14,242);h=42;box(v,x0,y,w,h,col);txt(v,(x0+6,y+4),'HEART RATE',SK,(170,216,216));n='---' if st else str(int(hr(t)));fl=st and int(t*6)%2;txt(v,(x0+w-6,y+h//2+5),n,VT(32),(255,214,214) if fl else col,'rm')
    a,b=x0+5,x0+w-52;p=[]
    for i in range(a,b):
        T=t-(b-i)*.016;z=0.
        if stopped(T) and T>0:z=.42*math.sin(T*41)*math.sin(T*5.3+1)+.32*math.sin(T*29+2)
        else:q=(PHB(max(0,T)) if T>c['look'] else T*2.6)%1;z=math.exp(-((q-.10)/.03)**2)-.25*math.exp(-((q-.17)/.03)**2)+.22*math.exp(-((q-.45)/.07)**2)
        p.append((i,int(y+h-12-15*z)))
    p=[np.array(p,np.int32)];cv2.polylines(v,p,False,tuple(int(q*.4) for q in col),3);cv2.polylines(v,p,False,col,1)
    if ex:
        g=exitv(t);n=int(math.ceil(g*10-.05));col=(255,74,88) if n<=2 else (255,190,70) if n<=5 else (70,240,170);box(v,14,y,118,h,col);txt(v,(20,y+4),'WAY OUT',SK,(170,216,216));fl=n<=1 and int(t*6)%2
        for i in range(10):
            x=20+i*11;v[y+18:y+35,x:x+9]=(24,44,54) if not fl else (70,16,26)
            if i<n:v[y+18:y+35,x:x+9]=col;v[y+18:y+20,x:x+9]=tuple(min(255,q+70) for q in col)
        if n==0:txt(v,(74,y+27),'SHUT',VT(32),(255,220,214),'mm',(90,6,18))
def streaks(im,t,n=26,seed=3,y0=120,y1=500,col=(214,236,240)):
    r=np.random.default_rng(seed)
    for i in range(n):
        x=int((1-(t*r.uniform(2.6,4.4)+r.random())%1)*420-60);y=int(r.uniform(y0,y1));L=int(r.uniform(18,64));cv2.line(im,(x,y),(x+L,y),col,1)
SPD=760.
def scroll(t):     # ground speed dies as he falls
    u=max(0,t-.50);return 300+SPD*min(t,.50)+SPD*(.30)*(1-math.exp(-u/.30))*(1 if u>0 else 0)
SEND=scroll(9.);AED=SEND*.35+232
def man(im,d,x,y,sc,**k):return put(im,d['im'],d['m'],x,y,sc,**k)
def turf(im,q,x,y,n=26,seed=4):
    if not 0<=q<.8:return
    r=np.random.default_rng(seed)
    for i in range(n):
        a=r.uniform(-2.8,-.35);s=r.uniform(60,210);X,Y=int(x+r.uniform(-50,50)+math.cos(a)*s*q),int(y+math.sin(a)*s*q+300*q*q)
        if 2<X<W-3 and 2<Y<H-3 and Y<y+30:cv2.line(im,(X,Y),(X+2,Y-3),[(120,200,90),(40,120,50),(90,60,36)][i%3],1)
def pitch(t,noman=False):
    """the hook: full sprint, then down"""
    s=scroll(t);mv=1-ss(t,.5,1.0);im=stadium(t,s,1. if t<.95 else 0.,AED,line=SEND+330)
    if t<1.0:streaks(im,t,int(26*mv))
    # rivals and team-mates
    for i,(dx,y,sc,L_) in enumerate(((-70,262,.40,RIV),(118,256,.36,RUN))):
        x=150+dx+(s-SEND)*-.10*(1 if i else -1)-(0 if t<.8 else (t-.8)*(30 if i else -34)*(1 if t<2. else 1));d=L_[int(t*24+i*5)%14]
        if t<1.6:shadow(im,x,y+66*sc/.4,26*sc/.4,4);man(im,d,int(x),y,sc)
    fq=(t-.50)/1.0
    if fq<0:d=run(t+.08);shadow(im,158,426,54,9)
    else:d=FALL[min(23,int(fq*24))];shadow(im,158+16*ss(fq,.4,.9),lp(426,414,ss(fq,.3,.9)),54+52*ss(fq,.3,.9),10+4*ss(fq,.3,.9))
    if t>1.75:                      # they turn and run to him
        for i,(x0,x1,t0) in enumerate(((330,214,1.75),(362,250,2.0))):
            q=min(1,(t-t0)/1.5);
            if q>0:x=lp(x0,x1,q);y=290-5*i;shadow(im,x,y+61,22,4);man(im,MATE[int(t*26+i*6)%14] if q<1 else MATE[4],int(x),y,.36)
    man(im,d,154,290,.80);turf(im,t-1.16,176,424);turf(im,t-.90,140,424,14,9)
    if t>1.3:                       # the heart under the shirt goes quiet
        X=154+(d['hp'][0]-215)*.8;Y=290+(d['hp'][1]-185)*.8;g=.55*(1-ss(t,2.6,3.6))+.15+.12*math.sin(t*37)*math.sin(t*23);q=(TLG<g*np.exp(-np.hypot(X_-X,(Y_-Y)*1.2)/34.));im[q]=np.clip(im[q]*.5+np.array([255,50,60])*.6,0,255)
    return im
def hook(t):
    dx,dy=shake(t-1.17,9);im=pitch(t);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(166,268,1.12)),(.45,(162,270,1.14)),(1.2,(156,300,1.16)),(c['why'],(160,302,1.20)),(c['look']+.1,(166,304,1.25))]),(dx,dy,0))]);return v,p
def glass(t,bgk=.62,x=150,y=282,sc=.80,sweep=None,hrr=2.6,s=None,hot=1.,big=.17):
    im=night(stadium(t,s if s is not None else SPD*t,1.),bgk);k=((Y_.astype(int)%16==0)|(X_.astype(int)%16==0))&(TL<.22);im[k]=(60,130,170);streaks(im,t,14,col=(70,150,190));shadow(im,x+4,y+136*sc/.8,54,9)
    if sweep is not None:man(im,run(t),x,y,sc)
    hp=ghost(im,run(t),x,y,sc,t,1.,hrr,big,hot,sweep);return im,hp
def arrow(v,x,y,dx,col=(255,226,110)):
    P=np.array([(0,-3),(12,-3),(12,-9),(24,0),(12,9),(12,3),(0,3)],float)*[1 if dx>0 else -1,1]+[x,y];P=[np.round(P).astype(np.int32)];cv2.fillPoly(v,P,col);cv2.polylines(v,P,True,(30,14,10),2)
BOT=None
def bottle(im,x,y):
    I,d=ID_(im);ol=(16,22,40);d.rounded_rectangle((x-19,y-34,x+19,y+44),7,fill=(96,176,220),outline=ol,width=2);d.rectangle((x-15,y-10,x+15,y+40),fill=(44,130,196));d.rectangle((x-15,y-10,x+15,y-7),fill=(190,236,250));d.rectangle((x-14,y-30,x-10,y+38),fill=(206,240,252));d.rectangle((x-9,y-48,x+9,y-34),fill=(236,240,244),outline=ol,width=2);d.rectangle((x-5,y-56,x+5,y-48),fill=(214,72,66),outline=ol);im[:]=np.array(I)
def old(t):return min(1.,.0)
def fieldrun(t,d,x=150,y=292,sc=.80,s=0.):
    im=np.roll(FIELD,-int(s)%W,1);shadow(im,x+6,y+134,54,9);man(im,d,x,y,sc);return im
def strip(v,t,t0):
    """when did he faint: while running, or after"""
    u=ss(t,t0,t0+.15);y=int(lp(-60,28,u));
    if y<0:return
    box(v,14,y,242,50,(230,220,200));v[y+20:y+42,20:178]=(60,190,130);v[y+20:y+22,20:178]=(150,240,196);v[y+20:y+42,180:250]=(66,78,96);v[y+20:y+22,180:250]=(120,134,156);txt(v,(22,y+5),'RUNNING',SK,(150,240,196));txt(v,(182,y+5),'AFTER',SK,(170,184,206))
    q=t-c['wrun']
    if q>-.02:r=int(lp(26,9,ss(q,-.02,.10)));cx,cy=140,y+31;[cv2.line(v,(cx-r,cy-r*sg),(cx+r,cy+r*sg),(70,6,16),7) for sg in(1,-1)];[cv2.line(v,(cx-r,cy-r*sg),(cx+r,cy+r*sg),(236,40,56),4) for sg in(1,-1)]
    if t>c['nota']+.12:cv2.line(v,(178,y+31),(int(lp(178,254,ss(t,c['nota']+.12,c['nota']+.26))),y+31),(236,40,56),3)
def steth(v,x,y):
    P=bez([(x,y),(x+30,y+56),(x+84,y+60),(VW+20,y+150)],16).round().astype(np.int32);cv2.polylines(v,[P],False,(10,12,20),9);cv2.polylines(v,[P],False,(112,40,60),6);cv2.polylines(v,[P-np.array([1,2])],False,(214,110,126),1)
    for r,q in((21,(12,14,24)),(19,(150,162,178)),(16,(214,224,234)),(12,(120,134,154)),(10,(236,242,248))):cv2.circle(v,(x,y),r,q,-1)
    cv2.circle(v,(x-3,y-4),3,(255,255,255),-1)
def phono(v,t,y=28):
    """first sound, crescendo-decrescendo murmur, second sound"""
    box(v,14,y,242,56,(255,190,70));txt(v,(20,y+5),'HEART SOUNDS',SK,(170,216,216));r=np.random.default_rng(1).uniform(-1,1,400);g=[]
    for i in range(234):T=t-(234-i)*.0072;p=(T*1.25)%1;e=math.exp(-((p-.10)/.022)**2)+.9*math.exp(-((p-.48)/.022)**2)+.62*max(0,1-abs(p-.32)/.13)**1.0;n=int(19*e*abs(r[int(T*150)%400]));cv2.line(v,(18+i,y+34-n),(18+i,y+34+n),(255,190,70) if .18<p<.46 else (70,240,170),1)
def chest(t):
    im=bgd2.copy();d=TOR[int(t*4)%6];q=np.roll(np.roll(d['m'],8,1),6,0)&~d['m'];im[q]=(im[q]*.5).astype(np.uint8);im[d['m']]=d['im'][d['m']];return im
bgd2=bgd('0c1a22 14303a 1e4a54 2c6a72 46929a',6,(90,200,150))
def handat(v,k,x,y,sc=1.,rot=0.):
    d=HND[k];h,w=d['m'].shape;a=math.radians(-rot);tx,ty=(d['tip'][0]-w/2)*sc,(d['tip'][1]-h/2)*sc;put2(v,d,x-(tx*math.cos(a)-ty*math.sin(a)),y-(tx*math.sin(a)+ty*math.cos(a)),sc,rot)
def put2(v,d,x,y,sc,rot):
    A=cv2.getRotationMatrix2D((150,150),rot,sc);A[0,2]+=x-150;A[1,2]+=y-150;a=cv2.warpAffine(d['im'],A,(VW,VH),flags=0);m=cv2.warpAffine(d['m'].astype(np.uint8),A,(VW,VH),flags=0)>0;o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;s=np.roll(np.roll(m,8,0),4,1);v[s&~o]=(v[s&~o]*.55).astype(np.uint8);v[o]=(24,8,14);v[m]=a[m]
def probe(v,x,y):
    P=bez([(x+10,y-62),(x+30,y-130),(x+110,y-110),(VW+30,y-190)],16).round().astype(np.int32);cv2.polylines(v,[P],False,(10,12,20),9);cv2.polylines(v,[P],False,(200,206,214),6)
    B=np.array([(-20,0),(-20,-14),(-11,-30),(-9,-64),(9,-66),(13,-30),(22,-14),(22,0)])+[x,y];cv2.fillPoly(v,[B.astype(np.int32)],(232,236,240));cv2.fillPoly(v,[(np.array([(-20,0),(-20,-14),(-11,-30),(-9,-64),(-3,-64),(-4,-28),(-10,-12),(-10,0)])+[x,y]).astype(np.int32)],(255,255,255));cv2.polylines(v,[B.astype(np.int32)],True,(18,20,34),2);v[y-6:y+3,x-19:x+22]=(70,90,120);v[y-6:y-4,x-19:x+22]=(130,156,190)
    k=(((np.arange(VW)-x-1)/34.)**2)[None]+(((np.arange(VH)-y-5)/9.)**2)[:,None]<1;k&=np.arange(VH)[:,None]>y+2;v[k]=np.clip(v[k]*.55+np.array([130,200,230])*.45,0,255)
_z=cv2.GaussianBlur(((TPD<0)&(TIS.sum(-1)>330)).astype(np.float32),(0,0),22)[170:380,90:210];SCY,SCX=[int(a)+b for a,b in zip(np.unravel_index(_z.argmax(),_z.shape),(170,90))]
def frame(t):
    t=float(t)
    if t<c['look']:
        v,p=hook(t);hud(v,t,False)
        LB(v,t,.04,c['fit']-.06,"HE'S 22",'',None,GOLD,80);LB(v,t,c['fit'],c['why']-.05,'FITTEST MAN','ON THE PITCH',None,GOLD,80);LB(v,t,c['why'],c['look']-.04,'SO WHY DID','HIS HEART STOP?',None,RED,80)
        if .62<t<c['why'] and int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['wall']:                       # scan him
        a=c['look'];im,(hx_,hy)=glass(t,.62,sweep=lp(60,470,cl((t-a)/.42)));v,p=view(im,*keys(t,[(a,(150,266,1.12)),(a+.34,(150,266,1.12)),(c['wall'],(hx_,hy,4.2))]));hud(v,t,False);LB(v,t,a+.04,c['wall']-.05,'LOOK INSIDE','',None,CYN)
    elif t<c['born']:                       # the wall
        a=c['wall'];im,g,sx,lx,ly=section(t,None,True,(.5+.5*math.sin(t*9))*ss(t,a+.3,a+.6));v,p=view(im,*keys(t,[(a,(160,262,1.12)),(a+.35,(160,262,1.12)),(c['born'],(146,282,1.45))]));LB(v,t,a+.05,c['born']-.05,'THIS WALL','IS TOO THICK',p(134,262))
    elif t<c['grew']:                       # the gene
        a=c['born'];im=dna(-1.1+1.0*(t-a),ss(t,a+.45,a+.8),t);v,p=view(im,*keys(t,[(a,(150,270,1.12)),(a+.4,(150,270,1.15)),(c['grew'],(150,278,1.95))]));LB(v,t,a+.05,c['grew']-.05,'BORN WITH','THE GENE',None)
    elif t<c['now']:                        # it grows / at rest
        a=c['grew'];r=c['rest'];b=c['blood'];im,g,sx,lx,ly=section(t);v,p=view(im,*keys(t,[(a,(150,262,1.55)),(r-.2,(154,250,1.75)),(r+.25,(158,262,1.12)),(b,(158,262,1.12)),(c['now'],(158,206,1.42))]))
        if a+.25<t<r-.05:
            for i,yy in enumerate((236,262,288)):q=((t*2.2+i*.2)%1);arrow(v,*p(100+22*q+16*ss(t,a,r),yy),1)
        LB(v,t,a+.05,r-.05,'IT GREW BESIDE','THE WAY OUT',p((sx+lx)/2,ly) if t>c['way']-.1 else None);LB(v,t,r+.03,b-.04,'AT REST',"THERE'S ROOM",p((sx+lx)/2,ly),GRN);LB(v,t,b,c['now']-.05,'BLOOD','GETS THROUGH',None,GRN);hud(v,t)
    elif t<c['sqz']:                        # now he runs
        a=c['now'];im=stadium(t,SPD*t,1.);streaks(im,t,34);shadow(im,154,418,54,9);d=run(t);man(im,d,150,282,.80);X=150+(d['hp'][0]-215)*.8;Y=282+(d['hp'][1]-185)*.8;q=(TLG<.45*np.exp(-np.hypot(X_-X,Y_-Y)/26.));im[q]=np.clip(im[q]*.5+np.array([255,50,60])*.6,0,255);v,p=view(im,*keys(t,[(a,(150,268,1.12)),(c['sqz'],(156,216,1.75))]));LB(v,t,a+.04,c['sqz']-.05,'NOW HE RUNS','',None,GOLD);hud(v,t)
    elif t<c['valve']:                      # squeeze, speed, emptier, closer
        a,f,l,b,w=c['sqz'],c['fast'],c['less'],c['lessb'],c['walls'];im,g,sx,lx,ly=section(t);z=.025*beat(t)[0];v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(160,300,1.14)),(f,(160,300,1.24)),(l-.1,(160,290,1.14)),(l+.25,(204,216,1.62)),(b-.05,(206,220,1.70)),(b+.3,(176,310,1.50)),(c['valve'],(172,300,1.72))]),(0,0,z))])
        if t>w-.05:
            s=8*beat(t)[0];arrow(v,*p(118+s,322),1);arrow(v,*p(247-s,322),-1)
        LB(v,t,a+.05,f-.04,'IT SQUEEZES','HARDER');LB(v,t,f,l-.04,'IT BEATS','FASTER');LB(v,t,l,b-.04,'LESS TIME','TO FILL',None,GOLD);LB(v,t,b+.02,w-.04,'LESS BLOOD','INSIDE',None,GOLD);LB(v,t,w,c['valve']-.05,'THE WALLS','COME CLOSER');hud(v,t)
    elif t<c['hard']:                       # the door shuts
        a,k,d_,s=c['valve'],c['suck'],c['door'],c['shut'];im,g,sx,lx,ly=section(t);h=t-s;dx,dy=shake(h,8);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(172,262,1.75)),(k,(172,252,2.05)),(c['hard'],(172,250,2.35))]),(dx,dy,0))])
        if k-.05<t<s-.1:
            for i in range(3):q=(t*2.4+i/3)%1;arrow(v,*p(214-24*q,238+i*16),-1,(255,240,190))
        if h>=0:
            x,y=p((sx+lx)/2,ly-4);r=int(10+60*min(1,h/.35))
            if h<.35:cv2.circle(v,(x,y),r,(255,236,190),3)
            if h<.5:
                for j in range(9):g_=j*.7+.3;cv2.line(v,(int(x+math.cos(g_)*r),int(y+math.sin(g_)*r)),(int(x+math.cos(g_)*(r+12)),int(y+math.sin(g_)*(r+12))),(255,220,140),2)
            if int(t*7)%2==0:edge(v,(224,30,50))
        LB(v,t,a+.05,d_-.04,'THE VALVE GETS','SUCKED ACROSS',p(lx,ly) if t<k+.3 else None);LB(v,t,d_,c['hard']-.05,'THE DOOR','SHUTS');hud(v,t)
    elif t<c['scar']:                       # runner above, exit below
        a=c['hard'];im,hp=glass(t,.40,150,320,.42,hrr=2.6,big=.19);v1,_=view(im,150,306,1.12);im2,g,sx,lx,ly=section(t);v2,p=view(im2,*keys(t,[(a,(172,268,1.9)),(c['scar'],(170,262,2.35))]))
        v=v2.copy();o=v1[20:250];n=230;b_=(np.arange(VH)[:,None]<236+np.round(10*np.sin(np.arange(VW)/VW*3.14+1.57)));b_=np.broadcast_to(b_,(VH,VW));up_=np.roll(v1,-110,0);v[b_]=up_[b_];lo=np.roll(v2,58,0);v[~b_]=lo[~b_];e=b_^np.roll(b_,3,0);e[:20]=False;v[e]=(18,16,24);e=b_^np.roll(b_,1,0);e[:20]=False;v[e]=(246,241,226)
        LB(v,t,a+.05,c['small']-.04,'THE HARDER','HE PUSHES',None,GOLD);LB(v,t,c['small'],c['scar']-.05,'THE SMALLER','THE EXIT');hud(v,t)
    elif t<c['faint']:                      # scarred, badly wired, one bad beat
        a,b,o,k=c['scar'],c['badly'],c['one'],c['beat']+.42
        if t<k:
            im=tissue(t,'bad',c['beat']-.05) if t>=c['beat']-.05 else tissue(t,'wave',a-.1);dx,dy=shake(t-c['beat'],5);v,p=view(im,*[i+j for i,j in zip(keys(t,[(a,(150,250,1.12)),(b,(SCX,SCY,1.6)),(o-.1,(160,250,1.4)),(o+.2,(150,250,1.75)),(k,(150,250,1.3))]),(dx,dy,0))])
        else:
            im=CH.copy();M_=heart(im,t,'fib');spark(im,M_,t,30);v,p=view(im,*keys(t,[(k,(150,250,1.12)),(c['faint'],(150,256,1.26))]));
            if int(t*8)%2==0:edge(v,(224,30,50))
            flash(v,t-k)
        LB(v,t,a+.05,b-.04,'THICK MUSCLE','IS SCARRED');LB(v,t,b,o-.05,'AND BADLY','WIRED');LB(v,t,o,c['faint']-.05,'ONE BAD BEAT','IS ENOUGH');hud(v,t,False)
    elif t<c['hrt']:                        # last month, on old film
        a,s_,b,n,h=c['faint'],c['said'],c['but'],c['nota'],c['heat'];fr=lambda q:FALL[int(cl(q,0,23))]
        if t<s_:u=t-a;d=run(t) if u<.22 else fr((u-.22)*30);im=fieldrun(t,d,s=500*min(u,.22)+90*(1-math.exp(-max(0,u-.22)*4)));zc=keys(t,[(a,(150,286,1.12)),(s_,(156,320,1.22))])
        elif t<b:im=fieldrun(t,FALL[23]);zc=keys(t,[(s_,(160,300,1.16)),(b,(160,306,1.24))])
        elif t<h:
            w=c['wrun'];u=t-b
            if u<.30:d=fr(23-u/.30*23)
            elif t<w-.10:d=run(t)
            else:d=fr((t-w+.10)*26)
            im=fieldrun(t,d,s=520*max(0,min(t,w-.1)-b-.30));zc=keys(t,[(b,(150,286,1.12)),(w,(150,286,1.16)),(h,(158,310,1.30))])
        else:im=fieldrun(t,RUN[4],150,300,.80);zc=(150,268,1.12)
        v,p=view(im,*zc);v=film(v)
        if b<t<b+.30:
            for i in range(3):y=int((t*900+i*170)%VH);v[y:y+5]=np.roll(v[y:y+5],22,1);v[y+5:y+6]=(250,246,230)
        v=perf(v,t);r=np.random.default_rng(int(t*24));x=int(r.integers(30,240));v[:,x]=np.clip(v[:,x].astype(int)+40,0,255)
        if s_<=t<b+.30:bottle(v,212,int(lp(-60,290,ss(t,s_+.05,s_+.35)))+int(4*math.sin(t*9)))
        if s_<=t<b+.36:
            if t<b+.30:x=card(v,t-s_-.02,'DRINK MORE','WATER',150);cross(v,t-b+.02,*x)
        LB(v,t,a+.05,s_-.04,'HE FAINTED','LAST MONTH',None,GOLD)
        if t>=b+.32:strip(v,t,b+.32)
        LB(v,t,b+.34,n-.04,'HE FAINTED','WHILE RUNNING');LB(v,t,n,h-.04,'NOT AFTER','')
        if t>=h:
            sx_,sy=76,136;R_=36;ang=np.arange(12)*.5236+t
            for g_ in ang:cv2.line(v,(int(sx_+math.cos(g_)*(R_+7)),int(sy+math.sin(g_)*(R_+7))),(int(sx_+math.cos(g_)*(R_+18+3*math.sin(t*9))),int(sy+math.sin(g_)*(R_+18+3*math.sin(t*9)))),(255,190,60),4)
            cv2.circle(v,(sx_,sy),R_+2,(60,30,8),-1);cv2.circle(v,(sx_,sy),R_,(255,196,60),-1);cv2.circle(v,(sx_-6,sy-6),R_-12,(255,232,140),-1);cross(v,t-h-.38,sx_-44,sy-44,88,88);LB(v,t,h+.03,c['hrt']-.05,"THAT'S NOT",'THE HEAT')
    elif t<c['uncle']:                      # the heart, until you prove it isn't
        a=c['hrt'];im,(hx_,hy)=glass(t,.70,s=SPD*c['hrt']+90*t,hrr=2.6,big=.19);v,p=view(im,*keys(t,[(a,(150,270,1.14)),(a+.35,(hx_,hy+44,1.9)),(c['uncle'],(hx_,hy+36,2.3))]));LB(v,t,a+.04,c['until']-.04,"THAT'S",'THE HEART');LB(v,t,c['until'],c['uncle']-.05,'UNTIL YOU PROVE',"IT ISN'T")
    elif t<c['listen']:                     # the wall of photos
        a,n,k=c['uncle'],c['nob'],c['ask'];im=WALL.copy();l=1-ss(t,a+.55,a+.85)*(1-.0);fk=.35*(int(t*22)%2) if a+.50<t<a+.80 else 0
        if t>=k:l=ss(t,k,k+.15)
        frames(im,t,dict(uncle=max(0.,l-fk)));v,p=view(im,*keys(t,[(a,(150,246,1.12)),(a+.25,(150,246,1.12)),(n-.15,(92,190,1.95)),(k-.05,(92,190,2.05)),(k+.3,(130,222,1.34)),(c['listen'],(132,224,1.40))]))
        LB(v,t,a+.05,n-.04,'HIS UNCLE','DIED YOUNG TOO',None);LB(v,t,n,k-.04,'NOBODY ASKED','');LB(v,t,k,c['listen']-.03,'1. ASK','',None,GRN)
        if t>k:
            for i,q in enumerate(('uncle','dad','mum')):
                u=ss(t,k+.06*i,k+.06*i+.1)
                if u>0:x,y=p(SL[q][0]+20,SL[q][1]-44);y=int(y-6*math.sin(u*3.1));cv2.circle(v,(x,y),14,(18,16,24),-1);cv2.circle(v,(x,y),12,(246,241,226),-1);txt(v,(x+1,y),'?',VT(32),(20,120,110),'mm')
    elif t<c['scan']:                       # listen
        a=c['listen'];im=chest(t);v,p=view(im,*keys(t,[(a,(156,300,1.5)),(c['scan'],(158,304,1.75))]));x,y=p(166,300);u=ss(t,a,a+.20);x2,y2=int(lp(VW+60,x,u)),int(lp(y+120,y,u))
        if u>=1:
            for i in range(3):r=int(20+((t*1.5+i/3)%1)*50);cv2.circle(v,(x,y),r,(255,226,150),1)
        steth(v,x2,y2);handat(v,'point',x2+6,y2+2,.95,-14);phono(v,t);LB(v,t,a+.02,c['scan']-.04,'2. LISTEN','',None,GRN)
    elif t<c['fam']:                        # scan
        a=c['scan'];b=c['scan']+.52;pl=c['plays']
        if t<b:im=chest(t);v,p=view(im,*keys(t,[(a,(160,318,1.5)),(b,(176,330,1.8))]));x,y=p(190,318);u=ss(t,a,a+.18);x2=int(lp(x+120,x,u));y2=int(lp(y-120,y,u))+int(2*math.sin(t*8));handat(v,'flat',x2-30,y2-44,.95,14);probe(v,x2,y2)
        else:
            sq,mo,ao,pz=beat(t*.0+c['rest']+(t-b)*1.25);a_=wall(sq*.8,1.,.2).copy();valve(a_,sq*.8,1.,.2,mo,.55*sq,ao);im=echo(a_,t);v,p=view(im,*keys(t,[(b,(150,262,1.12)),(b+.4,(150,262,1.12)),(c['fam'],(146,244,1.34))]))
            yy=519-36-262;x0,x1=p(103,yy),p(float(sept(262,sq*.8,1.,.2)),yy);q=ss(t,b+.35,b+.6)
            if q>0:
                xe=int(lp(x0[0],x1[0],q));cv2.line(v,x0,(xe,x0[1]),(20,16,4),4);[cv2.line(v,(i,x0[1]),(i+3,x0[1]),(255,214,70),2) for i in range(x0[0],xe,6)]
                for X in(x0[0],xe):cv2.line(v,(X,x0[1]-8),(X,x0[1]+8),(20,16,4),4);cv2.line(v,(X,x0[1]-7),(X,x0[1]+7),(255,214,70),2)
            if q>=1:bx=min(x0[0],140);box(v,bx,x0[1]-44,122,28,(255,214,70));txt(v,(bx+62,x0[1]-29),'TOO THICK',VT(32),(255,226,110),'mm')
        LB(v,t,a+.03,pl-.04,'3. SCAN','HIS HEART',None,GRN);LB(v,t,pl,c['fam']-.04,'BEFORE HE','PLAYS AGAIN',None,GRN)
    elif t<c['end']:                        # the family too
        a=c['fam'];im=WALL.copy();frames(im,t,{'uncle':.25},{n:cl((t-a-.05-.08*i)/.34) for i,n in enumerate(('him','bro','dad','mum'))}|{'uncle':0});g=PO['uncle'];
        v,p=view(im,*keys(t,[(a,(150,246,1.12)),(c['end'],(156,250,1.20))]));LB(v,t,a+.04,c['end']-.04,'AND HIS FAMILY','TOO',None,GRN)
    else:                                   # one look would have shown it, then loop
        a=c['end'];e=DUR-.24
        if t<e:
            q=ss(t,c['last']-.05,c['last']+.35);im,(hx_,hy)=glass(t,.10+.52*q,150,284,.80,sweep=lp(40,470,q) if q>0 else 0.,s=SPD*(t-DUR)+300);v,p=view(im,*keys(t,[(a,(150,268,1.12)),(c['last'],(152,262,1.2)),(c['last']+.7,(158,250,1.5)),(e,(162,266,1.14))]));hud(v,t,False);LB(v,t,a+.05,c['last']-.04,'THE FITTEST MAN','ON THE PITCH',None,GOLD);LB(v,t,c['last'],e-.02,'NOBODY','LOOKED INSIDE')
        else:v,p=hook(t-DUR+.0 if False else 0.);hud(v,0.,False);w=(t-e)/(DUR-e);im,_=glass(t,.62*(1-w),154,290,.80,s=SPD*(t-DUR)+300);v2,_=view(im,166,268,1.12);v=mosaic(v2 if w<.5 else v,1-abs(2*w-1))
    return cuts(v,t,C,['look','wall','born','grew','now','sqz','valve','hard','scar','faint','hrt','uncle','listen','scan',c['scan']+.52,'fam','end'])
if __name__=='__main__':main('hcm',frame,DUR,sys.argv)
