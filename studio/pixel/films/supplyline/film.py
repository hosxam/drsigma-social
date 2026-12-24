"""Twenty cigarettes to five: why her baby still isn't growing. One line feeds him."""
import sys;sys.path[:0]=['/home/claude/px/vid/supplyline','/home/claude/px']
from scen import *
import scen
C,DUR=cues('supplyline',dict(five=('down to',0,0),hard=('that was',0,-.06),proud=('and shes',0,-.05),why=('so why',0,-.08),every=('everything he',0,-.02),line=('comes down',0,-.05),food=('food',0,-.05),oxy=('and oxygen',0,-.0),now=('now one',0,-.10),puff=('one puff',0,-.05),nic=('nicotine tightens',0,-.08),ves=('the vessels',0,-.05),co=('and carbon',0,-.08),takes=('takes the',0,-.05),less=('so less',0,-.08),carr=('and it carries',0,-.05),heart=('his heart',0,-.08),but=('but there',0,-.08),better=('so thats better',0,-.05),look=('look at',0,-.06),deep=('deeper',0,-.04),long=('longer',0,-.04),body=('her body',0,-.08),finds=('and it finds',0,-.05),fewer=('fewer cigarettes',0,-.08),often=('often',0,-.05),nearly=('nearly as',0,-.04),cut=('so cutting',0,.34),isnt=('isnt the goal',0,-.06),stop=('stopping is',0,-.10),quick=('and quickly',0,-.08),fill=('and the seats',0,-.05),dont=('dont scold',0,-.08),help=('help her',0,-.05),real=('real support',0,-.05),visit=('every visit',0,-.05),ifs=('and if',0,-.08),patch=('a nicotine patch',0,-.05),wo=('nicotine without',0,-.05),tab=('not the quit',0,-.08),notnow=('not now',0,-.05),early=('early is',0,-.08),late=('late still',0,-.05),frm=('from twenty',0,-.08),zero=('from five',0,-.06),feels=('he feels',0,-.08)),1.05)
c=C;LOOP=DUR-.34
def SUP(t):
    k=[(0,1.),(c['nic']+.4,1.),(c['co'],.70),(c['takes'],.68),(c['less'],.50),(c['carr'],.42),(c['heart'],.32),(c['but'],.32),(c['quick'],.32),(c['fill'],.62),(c['dont'],.90),(c['early'],.90),(c['early']+.5,1.),(c['late']-.06,1.),(c['late']-.05,.36),(c['late']+.55,.86),(c['zero']-.05,.86),(c['zero'],.36),(c['feels'],.45),(c['feels']+.6,1.),(99,1.)]
    for (a,p),(b,q) in zip(k,k[1:]):
        if t<=b:return lp(p,q,cl((t-a)/max(b-a,1e-3)))
    return 1.
_T=np.arange(0,DUR+1,1/30);_PH=np.cumsum([lp(.45,2.0,SUP(x)) for x in _T])/30
FL=lambda t:float(np.interp(t,_T,_PH));scen.FLOWT=FL
bar=lambda v,t,a=-9:hud(v,t,SUP(t),ss(t,a,a+.2))
# ------------------------------------------------ her balcony
def hook(t):
    q=t-.05;im=balcony(t);crowd(im,q);n=20 if q<0 else max(5,20-sum(q>.055*i+.12 for i in range(15)));z=ss(t,c['hard']-.15,c['why']);sh=shake(q-.25,2.5)
    v,p=view(im,lp(150,150,z)+sh[0],lp(262,226,z)+sh[1],lp(1.12,1.34,z));hit=1 if q>0 and n>5 and int(t*30)%4<2 else 0
    if t<c['hard']-.02:plate(v,str(n),'A DAY',hit=hit,col=HOT if n>5 else MINT);LB(v,t,-.12,c['five']-.03,'20 CIGARETTES','A DAY',None,RED);LB(v,t,c['five'],c['hard']-.02,'DOWN TO','FIVE',None,GRN)
    LB(v,t,c['hard'],c['proud']-.03,'THAT WAS HARD','',None,GO);LB(v,t,c['proud'],c['why']-.02,"SHE'S PROUD",'',None,GRN,34);return v
def growth(t):
    q=t-c['why'];im=BAL.copy();wash(im,t);im[:]=u8(im*.80);n=min(7,q*7.2);chart(im,150,214+300*(1-ss(q,-.12,.12)),n,-2+.8*math.sin(t*2),1.04);v,p=view(im,150,250,1.12+.05*q)
    LB(v,t,c['why']+.04,c['every']-.02,"SO WHY ISN'T","BABY GROWING?",None,RED);return v
# ------------------------------------------------ inside
def inside(t):
    q=t-c['every'];im=womb(t,SUP(t));P=CORDS['F'];v,p=view(im,*keys(t,[(c['every'],(150,215,1.13)),(c['line'],(158,205,1.24)),(c['food'],(196,150,1.75)),(c['now'],(196,176,1.75))]));bar(v,t,c['every']+.15)
    LB(v,t,c['every']+.05,c['line']-.03,'EVERYTHING','HE GETS',None,GRN);LB(v,t,c['line'],c['food']-.03,'COMES DOWN','ONE LINE',None,GO);LB(v,t,c['food'],c['oxy']-.02,'FOOD','',None,(90,200,90));LB(v,t,c['oxy'],c['now']-.02,'AND OXYGEN','',None,BLU);return v
def puff(t):
    q=t-c['now'];im=NIGHT.copy();k=ss(t,c['puff']-.1,c['puff']+.3);g=.35+.65*k*(.8+.2*math.sin(t*19));ex,ey=tray(im,158,356,1.,g,t);D=np.zeros((H,W),np.float32);curl(D,ex,ey-6,t,240,cl(.35+q*1.2),.8+.7*k,0.,.9,40);paintsmoke(im,D,t);v,p=view(im,lp(150,136,k),lp(268,278,k),lp(1.12,1.36,k));bar(v,t);LB(v,t,c['puff'],c['nic']-.02,'ONE PUFF','',None,GO);return v
def vessels(t):
    k=ss(t,c['nic']+.62,c['ves']+.45);im=pool(t,FL(t),lp(1.,.55,k),k,0.,cl((t-c['nic']+.1)/.9));z=ss(t,c['nic']+.1,c['ves']);v,p=view(im,150,lp(280,372,z),lp(1.12,1.42,z));bar(v,t)
    if t>c['nic']+.5:
        for x in ART[1:2]:
            for s in(-1,1):b=4*math.sin(t*10);a=p(x+s*(27+b*.6),410);arr(v,a[0],a[1],-s,0,1.25)
    LB(v,t,c['nic']+.05,c['ves']-.02,'NICOTINE','TIGHTENS',None,GO,300 if 0 else 62);LB(v,t,c['ves'],c['co']-.02,'THE VESSELS THAT','FEED THAT LINE',None,RED,62);return v
OUT=[1,3,5]                                       # seats that are lost
def taken(t):
    st=['o']*6;fl=[]
    for j,i in enumerate(OUT):
        a=c['takes']-.42+j*.30;q=t-a;x,y=SEAT[i];x0,y0=(-20,60+70*j) if j<2 else (320,110)
        if q>.36:st[i]='g'
        elif q>-.35:u=ss(q,-.35,.36);fl.append(('g',lp(x0,x,u),lp(y0,y,u)-30*math.sin(u*3.14),t*3+j))
        if q>.26:
            st[i]='g' if q>.36 else None;e=q-.26
            if e<.9:fl.append(('o',x+(150*e if i!=3 else -150*e),y-190*e+150*e*e,e*6))
    for j in range(4):u=((t*.5+j*.27)%1);fl.append(('g',lp(-20,330,u),40+j*118+10*math.sin(u*9),t*2+j))
    return seats(t,st,fl)
def gas(t):
    q=t-c['co'];im=taken(t);v,p=view(im,150,lp(250,240,ss(q,0,1.6)),lp(1.12,1.24,ss(q,0,1.8)));bar(v,t);LB(v,t,c['co']+.05,c['takes']-.02,'CARBON MONOXIDE','',None,(120,128,140));LB(v,t,c['takes'],c['less']-.02,'TAKES THE SEATS','MEANT FOR OXYGEN',None,BLU);return v
def lessb(t):
    q=t-c['less'];g=.5*ss(q,0,.2);im=pool(t,FL(t),.42,1.,g);z=ss(t,c['carr']-.1,c['carr']+.3);v,p=view(im,150,lp(300,262,z),lp(1.16,1.5,z));bar(v,t);LB(v,t,c['less']+.04,c['carr']-.02,'SO LESS BLOOD','ARRIVES',None,RED);LB(v,t,c['carr'],c['heart']-.02,'AND IT CARRIES','LESS',None,BLU);return v
CH_=(150,232)
def pulse(t):return (t*2.45)%1
def strip(v,t,y=62):
    x0,x1=10,260;h=44;v[y+3:y+h+3,x0+3:x1+3]=(6,6,12);v[y-2:y+h+2,x0-2:x1+2]=INK;v[y:y+h,x0:x1]=(22,14,40);P=[]
    for i in range(0,250,2):
        tt=t-(250-i)/250*1.8;u=pulse(tt);A=lp(8,17,ss(tt,c['heart']-.2,c['heart']+.7));e=math.exp(-((u-.2)/.035)**2)-.35*math.exp(-((u-.29)/.03)**2)+.22*math.exp(-((u-.55)/.07)**2);P.append((x0+i,int(y+h*.62-A*e*1.4)))
    P=[np.array(P,np.int32)];cv2.polylines(v,P,False,(110,20,40),4);cv2.polylines(v,P,False,(255,110,110),2)
_nb=None
def heartsc(t):
    q=t-c['heart'];im=WO['bg'].copy();b=WO['back'][...,:3];im[:]=ramp(np.clip(.34+.10*nz2+.2*np.exp(-(((X-90)/120)**2+((Y-120)/150)**2)),0,.99),hx('140a2c 22143f 362258 503474 6e4c94 8e6ab2'),.95);a,m,_=WO['near'][[0,3][int(t*1.5)%2]];im[m]=a[m];im[m&(BB<.35)]=u8(im[m&(BB<.35)]*np.array([.7,.68,.92]))
    u=pulse(t);s=1+.14*math.exp(-u*5)*(1+.5*ss(q,0,.6));x,y=HX,HY;g=np.hypot(X-x,(Y-y));k=(g<46+16*math.exp(-u*4))&(BB<.62-.008*g);im[k]=u8(im[k]*.45+np.array([255,120,90])*.55);h,hm=HB[int(((t*2.45)%1)*24)%24];put(im,h,hm,x,y,.19*s,188)
    r=34+60*u
    if u<.7:cv2.circle(im,(int(x),int(y)),int(r),(255,190,150),1)
    v,p=view(im,lp(150,HX+8,ss(q,0,1)),lp(250,HY+6,ss(q,0,1)),lp(1.12,1.36,ss(q,0,1.)));bar(v,t);strip(v,t);LB(v,t,c['heart']+.04,c['but']-.02,'HIS HEART HAS','TO BEAT HARDER',None,RED);return v
nz2=nz(26,5);HX,HY=120,226
def only(t):
    q=t-c['but'];k=ss(t,c['better']-.1,c['better']+.12)
    if t<c['better']:
        im=balcony(t);crowd(im,9.);v,p=view(im,150,lp(262,258,ss(q,0,1.2)),lp(1.12,1.14,ss(q,0,1.2)));LB(v,t,c['but']+.04,c['better']-.02,'BUT ONLY','FIVE NOW',None,GRN);return v
    q=t-c['better'];im=u8(cv2.resize(cv2.resize(BAL[40:300,60:230],(30,52),interpolation=cv2.INTER_AREA),(W,H),interpolation=0)*.95);a,m=FACE[2 if q<.62 or q>.74 else 3];put(im,a,m,150,276,1.);v,p=view(im,150,262,1.13+.07*ss(q,0,.9));bar(v,t);LB(v,t,c['better']+.03,c['look']-.02,"THAT'S BETTER,","ISN'T IT?",None,GO);return v
def how(t):
    """one puff, then the same puff deeper and longer"""
    q=t-c['look'];d=ss(t,c['deep']-.03,c['deep']+.30);l=ss(t,c['long']-.03,c['long']+.35);im=NIGHT.copy();g=.35+.65*max(d*.8,l);ex,ey=tray(im,158,372,lp(1,.45,.35*d+.65*l),g,t);D=np.zeros((H,W),np.float32);curl(D,ex,ey-6,t,250,1.,.7+.7*d+.9*l,0.,.9,40)
    if d>0:curl(D,ex+4,ey-8,t+2,240,d,.8+.8*l,2.,.7*d,70)
    paintsmoke(im,D,t);v,p=view(im,150,268,1.12+.05*ss(q,0,2));x0,y0,w,h=10,66,250,128;v[y0+3:y0+h+3,x0+3:x0+w+3]=u8(v[y0+3:y0+h+3,x0+3:x0+w+3]*.4);v[y0-2:y0+h+2,x0-2:x0+w+2]=INK;v[y0:y0+h,x0:x0+w]=(255,248,226);v[y0+28:y0+h:14,x0:x0+w]=(232,220,206);txt(v,(x0+8,y0+15),'ONE PUFF',VT(32),(34,20,48),'lm');base=y0+44
    f=lambda x,dp,wd,sm:base+dp*np.clip((1+np.tanh((x-30)/7))*(1-np.tanh((x-30-wd)/9))/4,0,1)
    xs=np.arange(0,w-6);old=f(xs,26,34,1);new=f(xs,lp(26,72,d),lp(34,146,l),1);K=ss(q,.02,.5);n=int(len(xs)*K)
    for x in range(n):
        if new[x]>base+1:v[base:int(new[x]),x0+3+x]=(206,190,222) if (x+int(t*20))%6<4 else (184,166,206)
    if d>0:
        for x in range(0,len(xs)-3,8):cv2.line(v,(x0+3+x,int(old[x])),(x0+3+x+3,int(old[x+3])),(120,96,130),2)
    if n>2:cv2.polylines(v,[np.stack([x0+3+xs[:n],new[:n]],1).round().astype(np.int32)],False,(222,60,70),3)
    LB(v,t,c['look']+.04,c['deep']-.02,'LOOK HOW SHE','SMOKES THEM',None,GO);LB(v,t,c['deep'],c['long']-.02,'DEEPER','',None,RED);LB(v,t,c['long'],c['body']-.02,'LONGER','',None,RED);return v
def _ghost(i):
    a,m=FACE[i];g=(a@np.array([.3,.59,.11]))/255.;h,w=m.shape;b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];return ramp_c(np.clip(g*.85,0,.99),hx('0c1440 162464 24408c 3862b0 5a8ad0 8ab6e8 c4e0fa'),b),m
GH=_ghost(0),_ghost(1);BRF=asset('brain_front')
def want(t):
    q=t-c['body'];im=NIGHT.copy();im[:]=ramp(np.clip(.16+.08*nz2+.26*np.exp(-(((X-150)/110)**2+((Y-190)/130)**2)),0,.99),hx('080a24 10143c 1a2458 2c3e80 4862a8'),.95);a,m=GH[1 if .9<q<1.02 else 0];put(im,a,m,150,292,1.)
    lv=lp(.92,.22,ss(q,.05,.75)) if t<c['finds'] else lp(.22,.86,ss(t,c['finds'],c['fewer']-.2));bx,by=140,146;k=put(im,BRF['im'],BRF['m'],bx,by,.40);z=k&(BB<.55*lv);im[z]=u8(im[z]*.4+np.array([255,196,70])*.6)
    for i in range(20):
        u=(i/20+t*.55)%1
        if ((i*7)%20)/20<lv*1.1:x=140+16*math.sin(i*2.1)*(1.6-u)+3*math.sin(t*4+i);y=lp(470,166,u);ball(im,x,y,5,NIC)
    v,p=view(im,150,lp(262,240,ss(q,0,1.5)),lp(1.12,1.20,ss(q,0,1.6)));bar(v,t);x0,y0,h=218,74,206;v[y0-2:y0+h+2,x0-2:x0+34]=INK;v[y0:y0+h,x0:x0+32]=(26,22,56);yy=int(y0+h-4-(h-8)*lv);v[yy:y0+h-4,x0+4:x0+28]=(244,186,50);v[yy:yy+3,x0+4:x0+28]=(255,240,170);v[yy:y0+h-4,x0+4:x0+9]=(255,220,120);yl=int(y0+h-4-(h-8)*.86);v[yl-1:yl+2,x0-8:x0+38]=(255,250,232)
    LB(v,t,c['body']+.04,c['finds']-.02,'HER BODY WANTS','ITS NICOTINE',None,GO);LB(v,t,c['finds'],c['fewer']-.02,'IT FINDS','A WAY',None,GO);return v
def jars(t):
    q=t-c['fewer'];im=np.concatenate([BAL[34:],BAL[-34:]]);im=u8(im*np.array([.55,.60,.78]));k=ss(q,.1,.9);a=.90*k;b=.80*ss(t,c['often']-.15,c['nearly']+.45);y0=220;jar(im,88,y0,a,t);jar(im,212,y0,b,t+3)
    for i in range(20):put(im,CGt[0],CGt[1],44+(i%10)*9.8,328+(i//10)*29,1.)
    for i in range(5):put(im,CGt[0],CGt[1],192+i*9.8,328,1.)
    if t>c['nearly']-.1:
        y=int(y0-85+162-.90*128)
        for x in range(30,274,12):im[y:y+2,x:x+7]=(255,214,90)
    v,p=view(im,150,262,1.12+.02*q);bar(v,t)
    for x,s in((88,'20'),(212,'5')):
        P=p(x,0)[0];txt(v,(P,78),s,F64,(255,250,232),'mm')
    LB(v,t,c['fewer']+.04,c['often']-.02,'FEWER','CIGARETTES',None,GRN);LB(v,t,c['often'],c['cut']-.02,'OFTEN NEARLY','AS MUCH SMOKE',None,RED);return v
def goal(t):
    q=t-c['cut'];im=balcony(t,look=False);kq=t-c['stop']-.10;crowd(im,9.,kq);v,p=view(im,150,lp(262,258,ss(q,0,1.4)),1.13)
    if t<c['stop']+.02:
        B=card(v,q,'THE GOAL:','CUT DOWN',176)
        if t>c['isnt']:cross(v,t-c['isnt'],*B)
    else:n=5-sum(kq>.06*i+.10 for i in range(5));plate(v,str(n),'A DAY',hit=int(n>0),col=HOT if n else MINT);LB(v,t,c['stop']+.04,c['quick']-.02,'STOPPING IS','',None,GRN)
    return v
def clear(t):
    st=['o','g','o','g','o','g'];fl=[]
    for j,i in enumerate(OUT):
        x,y=SEAT[i];a=c['quick']+.45+j*.22;q=t-a
        if q>0:
            st[i]=None
            if q<1.4:fl.append(('g',x+(-1)**j*70*q,y-60*q-150*q*q,q*5))
        b=c['fill']+.10+j*.20;u=ss(t,b-.4,b+.05)
        if t>b+.05:st[i]='o'
        elif u>0:fl.append(('o',lp((-20,320,150)[j],x,u),lp((420,400,480)[j],y,u),u*6))
    q=t-c['quick'];im=seats(t,st,fl)
    if t>c['fill']+.6:
        z=t-c['fill']-.6
        for i,(x,y) in enumerate(SEAT):cv2.circle(im,(x,int(y+3*math.sin(t*1.6))),int(22+16*z),(170,240,255),1)
    v,p=view(im,150,lp(240,234,ss(q,0,2)),lp(1.12,1.22,ss(q,0,2.4)));bar(v,t);LB(v,t,c['quick']+.04,c['fill']-.02,'THAT GAS LEAVES','HER BLOOD FAST' if 0 else 'QUICKLY',None,(120,128,140));LB(v,t,c['fill'],c['dont']-.02,'THE SEATS FILL','UP AGAIN',None,BLU);return v
# ------------------------------------------------ help
def pages(v,t,x=18,y=62):
    for i in range(4):
        a=c['real']+.05+i*.24;k=ss(t,a,a+.12)
        if k<=0:continue
        X0=x+i*60;Y0=int(y-40*(1-k));w,h=52,50;v[Y0+3:Y0+h+3,X0+3:X0+w+3]=(40,60,60);v[Y0-2:Y0+h+2,X0-2:X0+w+2]=INK;v[Y0:Y0+h,X0:X0+w]=(255,250,236);v[Y0:Y0+13,X0:X0+w]=(212,72,120)
        for q in(12,38):v[Y0-4:Y0+5,X0+q:X0+q+3]=(60,50,80)
        tick(v,X0+15,Y0+26,cl((t-a-.12)/.14),(24,176,130),1.1)
def helpher(t):
    q=t-c['dont'];b=(0,1,2,1)[int(t*1.9)%4];b=3 if 1.2<q<1.32 else b;im=CLIN['fr'][b].copy();v,p=view(im,*keys(t,[(c['dont'],(100,170,1.95)),(c['help']-.1,(104,172,1.95)),(c['help']+.35,(150,262,1.62)),(c['real'],(150,262,1.62)),(c['real']+.4,(150,211,1.14)),(c['ifs'],(150,212,1.17))]));bar(v,t)
    pages(v,t);LB(v,t,c['dont']+.04,c['help']-.02,"DON'T SCOLD HER",'',None,RED);LB(v,t,c['help'],c['real']-.02,'HELP HER','',None,GRN);LB(v,t,c['real'],c['ifs']-.02,'REAL SUPPORT','EVERY VISIT',None,GRN);return v
PT_=[cv2.resize(PR['patch'][0],None,fx=1,fy=.62,interpolation=0),cv2.resize(PR['patch'][1].astype(np.uint8),None,fx=1,fy=.62,interpolation=0)>0]
def patch(t):
    q=t-c['ifs'];im=SKN.copy();k=ss(t,c['patch']-.45,c['patch']+.05);skinvessel(im,t,0.);y=lp(60,190,k)
    if k>.95:oval(im,150,214,70,8,.6)
    put(im,PT_[0],PT_[1],150,y+4,1.45,lp(-14,0,k))
    if t>c['patch']+.1:
        for i in range(26):
            z=t-c['patch']-.1-i*.07
            if z<0:continue
            u=z*.62%1;e=along(VSK,.42+.12*((i*5)%7)/7+.10*max(0,u-.7));x=lp(112+((i*37)%78),e[0],ss(u,.1,.75));yy=lp(208,e[1],min(1,u/.72));ball(im,x,yy,5,NIC)
    v,p=view(im,150,lp(238,262,ss(q,0,1.4)),lp(1.36,1.14,ss(q,0,1.6)));bar(v,t)
    if t>c['wo']+.1:
        z=ss(t,c['wo']+.1,c['wo']+.3);D=np.zeros((VH,VW),np.float32);r=(np.hypot(*(np.mgrid[0:VH,0:VW]-np.array([110,212])[:,None,None]))) if 0 else np.hypot(np.mgrid[0:VH,0:VW][1]-210,np.mgrid[0:VH,0:VW][0]-108);dk=(r<38*z);v[dk]=(236,240,246);D[:]=0
        for i in range(3):cx,cy=int(196+i*14),int(118-i*4);[cv2.circle(v,(cx+dx,cy-dy-int(3*math.sin(t*3+i))),rr,cc,-1) for rr,cc,dx,dy in((13,(120,112,140),1,1),(12,(176,168,194),0,0),(7,(214,208,226),-3,3))] if z>.9 else None
        cv2.circle(v,(210,108),int(38*z),INK,8);cv2.circle(v,(210,108),int(38*z),(226,44,58),5)
        if z>.9:cv2.line(v,(184,82),(236,134),INK,9);cv2.line(v,(184,82),(236,134),(226,44,58),5)
    LB(v,t,c['ifs']+.04,c['patch']-.02,'IF SHE NEEDS IT','',None,GRN);LB(v,t,c['patch'],c['wo']-.02,'A NICOTINE','PATCH',None,GO);LB(v,t,c['wo'],c['tab']-.02,'NICOTINE WITHOUT','THE SMOKE',None,GO);return v
TBG=ramp(np.clip(.46+.10*nz2+.25*np.exp(-(((X-90)/130)**2+((Y-160)/140)**2)),0,.99),hx('4c1840 702858 984070 c06088 de8aa4 f4b8c0'),.95).astype(np.uint8);TBG[330:]=BAL[306:496]
def tablets(t):
    q=t-c['tab'];im=TBG.copy();y=lp(-80,258,ss(q,-.1,.18)**1.3);oval(im,162,338,120,16,.5);put(im,PR['box'][0],PR['box'][1],150,y,1.)
    for i in range(5):spr(im,PR['pill'],54+i*48,356+6*(i%2)+2*math.sin(t*2+i))
    v,p=view(im,150,264,1.12+.05*ss(q,0,1.4));bar(v,t);k=ss(q,.42,.58)
    if k>0:
        x,y=135,226;r=int(lp(150,96,k));cv2.circle(v,(x,y),r,INK,17);cv2.circle(v,(x,y),r,(226,44,58),12);cv2.circle(v,(x-1,y-2),r+3,(255,130,120),2)
        if k>.8:d=int(r*.70);cv2.line(v,(x-d,y-d),(x+d,y+d),INK,17);cv2.line(v,(x-d,y-d),(x+d,y+d),(226,44,58),12)
    LB(v,t,c['tab']+.04,c['notnow']-.02,'NOT THE','QUIT TABLETS',None,RED);LB(v,t,c['notnow'],c['early']-.02,'NOT NOW','',None,RED);return v
def when(t):
    lt=t>=c['late']-.05;im=womb(t,SUP(t),'big' if lt else 'early',kick=1);q=t-(c['late']-.05 if lt else c['early']);v,p=view(im,150,lp(218,212,ss(q,0,1)),1.13+.05*ss(q,0,1.2));bar(v,t);x0,x1,y=26,244,92;v[y-30:y+16,10:260]=INK;v[y-28:y+14,12:258]=(30,22,52);txt(v,(20,y-14),'EARLY',VT(32),(255,250,232) if not lt else (150,140,180),'lm');txt(v,(252,y-14),'LATE',VT(32),(255,250,232) if lt else (150,140,180),'rm');v[y+4:y+8,x0:x1]=(120,100,170);x=int(lp(x0+16,x1-16,ss(t,c['late']-.25,c['late']+.1)));cv2.circle(v,(x,y+5),8,INK,-1);cv2.circle(v,(x,y+5),6,MINT,-1)
    LB(v,t,c['early']+.04,c['late']-.07,'EARLY IS BEST','',None,GRN);LB(v,t,c['late'],c['frm']-.02,'LATE STILL','COUNTS',None,GRN);return v
def fromto(t):
    q=t-c['frm'];kq=t-c['zero']-.05;im=balcony(t,look=True if t<c['zero'] else False);crowd(im,9.,kq);n=5 if kq<0 else 5-sum(kq>.06*i+.10 for i in range(5));v,p=view(im,150,262,lp(1.17,1.14,ss(t,c['zero']-.3,c['zero']+.1)))
    if t>=c['zero']-.1:plate(v,str(n),'A DAY',col=HOT if n else MINT,hit=int(kq>0 and n>0))
    LB(v,t,c['frm']+.04,c['zero']-.02,'TWENTY TO FIVE','WAS FOR HER',None,GO);LB(v,t,c['zero'],c['feels']-.02,'FIVE TO ZERO','',None,GRN);return v
def feels(t):
    q=t-c['feels'];im=womb(t,SUP(t),'big',kick=1);v,p=view(im,150,lp(205,215,ss(q,0,.8)),lp(1.5,1.13,ss(q,0,.9)));k=ss(q,.12,.34)
    z=np.zeros((H,W,3),np.uint8);z[:]=(1,2,3);chart(z,72,392+160*(1-k),6,-4,.56,ss(q,.30,.75),t);m=(z!=(1,2,3)).any(-1);d=z[20:20+0] if 0 else None;zz=z[30:30+VH,10:10+VW];mm=m[30:30+VH,10:10+VW]&(np.arange(VH)[:,None]<440);v[mm]=zz[mm];bar(v,t);LB(v,t,c['feels']+.04,LOOP+.02,'HE FEELS IT','',None,GRN,62);return v
SC=[('0',hook),('why',growth),('every',inside),('now',puff),('nic',vessels),('co',gas),('less',lessb),('heart',heartsc),('but',only),('look',how),('body',want),('fewer',jars),('cut',goal),('quick',clear),('dont',helpher),('ifs',patch),('tab',tablets),('early',when),('frm',fromto),('feels',feels)]
def frame(t):
    if t>=LOOP:im=balcony(t-DUR);crowd(im,-1);v,p=view(im,150,262,1.12);plate(v,'20','A DAY')
    else:v=[g for n,g in SC if n=='0' or t>=c[n]][-1](t)
    return cuts(v,t,C,[n for n,_ in SC[1:]]+[c['late']-.05,c['better'],LOOP])
if __name__=='__main__':main('supplyline',frame,DUR,sys.argv)
