import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/greyhairs')
from scen import *
C,DUR=cues('greyhairs',dict(bulg=('a bulging disc',0,-.03),back=('his back hurts',0,-.10),case=('case closed',0,-.06),first=('first scan',0,-.10),feel=('feel fine',0,-.45),post=('the postman',0,-.10),teach=('the teacher',0,-.08),runr=('the runner',0,-.08),look=('look at their',0,-.08),that1=('that one bulges',0,-.40),so2=('so does that',0,-.08),worn=('this one is',0,-.08),none1=('not one of',0,-.10),betw=('between your bones',0,-.10),soft=('soft cushions',0,-.05),years=('over the years',0,-.08),dry=('they dry',0,-.04),flat=('flatten',0,-.04),spread=('and spread',0,-.02),hair=('like hair',0,-.08),hurt=('it doesnt have',0,-.06),
  found=('so the scan found',0,-.10),didnt=('it didnt find',0,-.05),most=('most back pain',0,-.10),point=('no single cause',0,-.06),settle=('and it settles',0,.02),ask=('so ask first',0,-.10),weak=('new weakness',0,-.14),numb=('or numbness',0,-.03),fever=('fever',0,-.08),wl=('weight loss',0,-.07),canc=('cancer before',0,-.07),fall=('a bad fall',0,-.08),night=('severe pain at',0,-.08),yes=('then yes',0,-.08),quick=('and quickly',0,-.05),urine=('trouble passing',0,-.12),nleg=('or numb between',0,-.05),emer=('thats an emergency',0,-.06),
  none=('none of that',0,-.10),noscan=('he doesnt need',0,-.08),nobed=('and he doesnt need',0,-.08),move=('he needs to',0,-.10),treat=('treat the man',0,-.10),notpic=('not the picture',0,-.08)),tail=1.05)
c=C;FT=[c[k]+.04 for k in('weak','fever','wl','canc','fall','night')]
wi=lambda t,per,n=12:int((t/per)%1*n)
def shoulder(t):return int(t*3)%4
def boxshot(t,fy=0.,rot=0.,circ=0.,flick=1.,film=True,sc=1.12):
    im=PANEL.copy()
    if film:x,y=film_at(im,150,256+fy,sc,rot,circ)
    else:x,y=113,295
    clips(im)
    if flick<1:im=(im*np.array([.38+.62*flick,.42+.58*flick,.52+.48*flick])).astype(np.uint8)
    return im,x,y
def pen(v,x,y):
    a=np.array([x,y]);u=np.array([.62,.78]);n=np.array([-.78,.62]);q=lambda s,w:a+u*s+n*w
    for P,co in(([q(0,0),q(9,-4),q(9,4)],(210,30,44)),([q(9,-5),q(9,5),q(20,8),q(20,-8)],(30,24,44)),([q(20,-8),q(20,8),q(120,8),q(120,-8)],(226,44,58)),([q(24,-7),q(24,-3),q(120,-3),q(120,-7)],(255,140,140)),([q(84,-9),q(84,9),q(132,9),q(132,-9)],(150,16,34))):
        P=np.array(P).round().astype(np.int32);cv2.fillPoly(v,[P],co);cv2.polylines(v,[P],True,(24,8,20),1)
def medroom(t,circ=1.,happy=False,dim=1.):
    im=ROOM['med']['im'][:,18:318].copy();cl_=_medfilm(im);d=(OKB if happy else ACHE)[shoulder(t)];s=np.zeros((H,W),bool);put(im,d['im'],d['m'],178,300,1.02);return im,cl_,d
def _medfilm(im):
    a=film_at(im,78,196,.80,0.,1.,True);
    for x in(30,126):im[78:94,x-11:x+11]=(12,60,80);im[79:93,x-10:x+10]=(24,140,150);im[79:83,x-10:x+10]=(120,224,220)
    return a
def painspots(im,x,y,t,k=1.):
    for j in range(3):
        p=((t*1.5+j/3)%1);D=np.hypot(X-x,(Y-y)*1.05);q=(np.abs(D-6-p*42)<2.4)&(TL<(1-p)*k);im[q]=(255,70,60)
    D=np.hypot(X-x,Y-y);q=(D<17)&(TL<(.75+.2*math.sin(t*10))*k*(1.1-D/17));im[q]=(255,96,70)
def scan3(t,o,frame_=None,mood=0):
    im=lane(o);r=wi(t,.62);w=wi(t,1.0);L=[('post',POST[w],56),('her',HER[(w+5)%12],138),('run',RUN[r],247)];g=None
    if frame_ is not None:x0,y0,x1,y1=frame_;g=(X>x0)&(X<x1)&(Y>y0)&(Y<y1)
    people(im,L,g,t)
    if frame_ is not None:scanframe(im,x0,y0,x1,y1,t)
    return im,L
def solo(t,k,spr_,o,per,z=(150,276,1.30)):
    im=lane(o);walker(im,spr_[wi(t,per)],150)
    if k=='run':
        for j in range(7):r=np.random.default_rng(j);x=int(((t*r.uniform(2.,3.4)+r.random())%1)*380-60);y=int(r.uniform(180,440));cv2.line(im,(x,y),(x+int(r.uniform(18,46)),y),(255,248,226),1)
    return im
def bodyview(k,t,a,b,s1,s2,scroll,acc,last=1.17):
    q=t-a;im=torso(k,t,scroll);x,y=dq(k);yy=60+((q*1.1)%1)*420
    if q<.5:
        z_=(np.abs(Y-(40+q*980))<5)&(TL<.8);im[z_]=(120,240,255)
    bob=1.6*math.sin(t*2*math.pi/(.31 if k=='run' else .5));v,p=view(im,*keys(t,[(a,(150,262+bob,1.12)),(a+.30,(150,270+bob,1.13)),(a+.62,(148,y-14+bob,last)),(b,(148,y-10+bob,last+.05))]));e=p(x,y)
    if q>.34:ring(v,e[0],e[1],lp(60,31,ss(q,.34,.52))*(1+.05*math.sin(t*12)),t,k=ss(q,.30,.55))
    r=46*ss(q,.44,.62)
    if r>6:
        L=(58,298);u=np.array([L[0]-e[0],L[1]-e[1]]);u=u/np.hypot(*u);A=(int(e[0]+u[0]*30),int(e[1]+u[1]*22));B_=(int(L[0]-u[0]*r),int(L[1]-u[1]*r))
        for w_,cc in((5,(30,12,30)),(2,(255,214,90))):cv2.line(v,A,B_,cc,w_)
        lens(v,k,L[0],L[1],r,t,(255,214,90))
    pain(v,t,0);LB(v,t,a+.05 if k!='post' else c['that1']+.06,b-.05,s1,s2,None,acc);return v
def vg(t,a,b,im,s1,s2='',z0=(150,250,1.12),z1=(150,250,1.24),acc=RED,sh=7):
    q=t-a;dx,dy=shake(q-.04,sh);z=keys(t,[(a,z0),(b,z1)]);v,p=view(im,z[0]+dx,z[1]+dy,z[2]);flags(v,t,FT);LB(v,t,a+.05,b-.04,s1,s2,None,acc);return v,p
def redcard(v,t,ta,tb,tc):
    w,h=236,150;x=(VW-w)//2;y=int(lp(-150,40,ss(t,ta,ta+.14)))
    J=np.pad(v,((160,0),(0,0),(0,0)));yy=y+160;J[yy+5:yy+h+5,x+5:x+w+5]=(10,4,14);J[yy-3:yy+h+3,x-3:x+w+3]=(255,214,214);J[yy-1:yy+h+1,x-1:x+w+1]=(60,4,16);J[yy:yy+h,x:x+w]=(196,20,40);k=(np.tile(B8+.5,(100,60))[yy:yy+h,x:x+w]<.35);J[yy:yy+h,x:x+w][k]=(174,12,34)
    I=[('TROUBLE PASSING',ta+.05,20),('URINE',ta+.30,42),('OR NUMB BETWEEN',tb,68),('THE LEGS',tb+.25,90)]
    for s,t0,o in I:
        if t>t0:txt(J,(VW//2,yy+o),s[:max(1,int((t-t0)*60))],VT(32),(255,240,232),'mm')
    if t>tc:
        f=int((t-tc)*6)%2==0;J[yy+106:yy+142,x+8:x+w-8]=(255,240,226) if f else (255,206,70);txt(J,(VW//2,yy+125),'EMERGENCY',VT(48),(176,10,30),'mm')
    v[:]=J[160:]
def pelscene(t,k,dead):
    d=PEL[min(5,int(k*5.99))];im=BCAU.copy();y0=6;put(im,d['im'],d['m'],150,262,.97);f=lambda q:(150+(q[0]-150)*.97,262+(q[1]-260)*.97)
    C_=[f(q) for q in d['can']];i0=min(range(len(C_)),key=lambda i:abs(C_[i][1]-182))          # the squeeze
    for j in range(6):
        u=(t*1.0+j/6)%1;i=u*(i0-1);a,b=C_[int(i)],C_[int(i)+1];x,y=lp(a[0],b[0],i%1),lp(a[1],b[1],i%1);cv2.circle(im,(int(x),int(y)),3,(255,250,190),-1)
        if u>.9:cv2.circle(im,(int(x)+2,int(y)),int(4+60*(u-.9)),(255,120,60),1)
    for P in d['nv']:
        Q=np.array([f(q) for q in bez(P,24)] if 0 else [f(q) for q in P]);Q=np.round(Q).astype(np.int32)
        s=np.zeros((H,W),np.uint8);cv2.polylines(s,[Q],False,1,9);g=(s>0)&(np.abs(im[...,0].astype(int)-im[...,2])>28)&(im[...,0]>im[...,2])&(im[...,1]>.62*im[...,0]);im[g&(TL<dead)]=(np.array([120,116,140])*(im[g&(TL<dead)].mean(-1,keepdims=True)/190.+.2)).clip(0,255).astype(np.uint8)
    return im,f(d['bl']),C_[i0]
def moverun(t):return max(0,(t-c['move']))*64
def frame(t):
    t=float(t)
    if t<c['back']:                                              # the film slaps on the light box
        q=t;y=-330*(1-cl(q/.11))**1.4 if q<.11 else 7*math.exp(-(q-.11)*16)*math.sin((q-.11)*60);rot=lp(-7,0,ss(q,0,.13))+2.2*math.exp(-max(0,q-.11)*13)*math.cos(q*52)*(q>.11);fk=lp(.45,1.,ss(q,.08,.62));ci=cl((q-.38)/.42)
        im,x,y_=boxshot(t,y,rot,ci,fk);dx,dy=shake(q-.10,9);z=keys(t,[(0,(150,256,1.12)),(.38,(150,258,1.12)),(.8,(138,272,1.40)),(c['bulg'],(134,278,1.48)),(c['back'],(122,290,1.95))]);v,p=view(im,z[0]+dx,z[1]+dy,z[2])
        if 0<ci<1 or (q<1.05 and q>.2):
            a=math.radians(-60+385*ci);s=1.12;e=(FQ[1][0]+10-FLM.shape[1]/2+36*math.cos(a)*math.cos(-.314)-25*math.sin(a)*math.sin(-.314))*s+150,(FQ[1][1]-FLM.shape[0]/2+36*math.cos(a)*math.sin(-.314)+25*math.sin(a)*math.cos(-.314))*s+256;w_=p(*e);o=260*(1-ss(q,.2,.38))+300*ss(q,.84,1.05);pen(v,w_[0]+o*.6,w_[1]+o)
        LB(v,t,.14,c['bulg']-.05,'THERE IT IS','ON THE SCAN');LB(v,t,c['bulg'],c['back']-.05,'A BULGING DISC','',None)
    elif t<c['first']:                                           # his back hurts
        im,e,d=medroom(t);hx_,hy=178+(d['pts']['navel'][0]-150)*1.02+60,300+(d['pts']['navel'][1]-260)*1.02-36;painspots(im,hx_,hy,t);a,b=c['back'],c['case'];v,p=view(im,*keys(t,[(a,(172,238,1.12)),(b-.1,(184,262,1.32)),(b+.25,(150,240,1.10)),(c['first'],(140,232,1.18))]));pain(v,t,8,x=108)
        LB(v,t,a+.03,b-.05,'HIS BACK HURTS','');LB(v,t,b,c['first']-.05,'CASE CLOSED?','',None,GOLD)
    elif t<c['post']:                                            # the sunny lane, the scanner rolls over everybody
        a=c['first'];q=t-a;k=ss(q,.30,1.9);x0=lp(330,24,k);im,L=scan3(t,1010-q*34,(x0,128,x0+84,392));v,p=view(im,*keys(t,[(a,(150,276,1.24)),(a+.5,(150,268,1.12)),(c['post'],(150,266,1.14))]));pain(v,t,0);LB(v,t,a+.06,c['feel']-.04,'FIRST, SCAN','SOME PEOPLE',None,GRN,392);LB(v,t,c['feel'],c['post']-.05,'WHO FEEL FINE','',None,GRN,392)
    elif t<c['look']:
        T=[c['post'],c['teach'],c['runr'],c['look']];i=0 if t<T[1] else 1 if t<T[2] else 2;q=t-T[i];im=solo(t,('post','her','run')[i],(POST,HER,RUN)[i],(700,330,1000)[i]-q*(70,60,190)[i],(1.0,1.0,.62)[i]);v,p=view(im,*keys(t,[(T[i],(150,262,1.22)),(T[i+1],(150,250,1.40))]));pain(v,t,0);LB(v,t,T[i]+.02,T[i+1]-.03,('THE POSTMAN','THE TEACHER','THE RUNNER')[i],'',None,GRN,392)
    elif t<c['none1']:                                           # look inside
        a=c['look'];m=a+.42
        if t<m:
            q=t-a;k=ss(q,0,.34);im,L=scan3(t,640-q*34,(lp(120,8,k),lp(200,110,k),lp(180,292,k),lp(260,432,k)));v,p=view(im,*keys(t,[(a,(150,266,1.12)),(m-.12,(150,264,1.16)),(m,(66,262,3.0))]));pain(v,t,0);LB(v,t,a+.03,m-.02,'LOOK AT','THEIR DISCS',None,BLU,392)
        elif t<c['so2']:v=bodyview('post',t,m,c['so2'],'THAT ONE BULGES','',(700-(t-m)*70),GOLD)
        elif t<c['worn']:v=bodyview('her',t,c['so2'],c['worn'],'SO DOES','THAT ONE',(330-(t-c['so2'])*60),GOLD)
        else:v=bodyview('run',t,c['worn'],c['none1'],'THIS ONE','IS WORN DOWN',(1000-(t-c['worn'])*150),GOLD)
    elif t<c['betw']:                                            # exactly the same three, no pain
        a=c['none1'];q=t-a;im,L=scan3(t,1060-q*34);v,p=view(im,*keys(t,[(a,(150,268,1.10)),(c['betw'],(150,262,1.13))]))
        for i,(k,d,x) in enumerate(L):
            s=ss(q,.06+i*.10,.22+i*.10);e=p(x-4,120);lens(v,k,max(41,min(229,e[0])),102,33*s,t,(255,214,90) if q<.55+i*.2 else (60,214,150))
            if q>.55+i*.2:tick(v,max(41,min(229,e[0]))+22,128,13*min(1,(q-.55-i*.2)/.1+.3))
        pain(v,t,0);LB(v,t,a+.05,c['betw']-.05,'NOT ONE OF THEM','IS IN PAIN',None,GRN,392)
    elif t<c['found']:v=discs(t)
    elif t<c['most']:                                            # back to the light box
        a,b=c['found'],c['didnt'];im,e,d=medroom(t);hx_,hy=178+(d['pts']['navel'][0]-150)*1.02+60,300+(d['pts']['navel'][1]-260)*1.02-36;painspots(im,hx_,hy,t);v,p=view(im,*keys(t,[(a,(90,214,1.56)),(b-.1,(94,216,1.46)),(b+.25,(172,244,1.14)),(c['most'],(180,252,1.22))]));pain(v,t,8,x=108)
        LB(v,t,a+.05,b-.04,'THE SCAN','FOUND A BULGE');LB(v,t,b+.02,c['most']-.05,"IT DIDN'T FIND",'HIS PAIN',None,GOLD)
        if t>b-.55 and 1:
            x=card(v,t-b+.55,'THE SCAN','EXPLAINS IT',268);cross(v,t-b-.12,*x)
    elif t<c['ask']:                                             # no single cause; it settles
        a,s=c['most'],c['settle'];g=1-ss(t,s+.05,s+.80);im=torso('pat',t,120-(t-a)*8,.95*g+.0);v,p=view(im,*keys(t,[(a,(160,262,1.14)),(c['point'],(176,268,1.36)),(s,(182,268,1.46)),(c['ask'],(160,264,1.16))]))
        S_=[(152,286),(196,250),(180,304),(214,276),(158,248),(186,340),(204,222),(170,268),(196,312),(176,236)]
        if t<s+.05:
            i=int((t-a-.25)/.21);q=((t-a-.25)/.21)%1
            if t>a+.25:
                A,B_=p(*S_[i%10]),p(*S_[(i+1)%10]);k=ss(q,.55,1.);x,y=lp(A[0],B_[0],k),lp(A[1],B_[1],k)
                for r_,cc,w_ in((19,(24,8,30),6),(19,(255,240,214),3)):
                    cv2.circle(v,(int(x),int(y)),r_,cc,w_)
                    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):cv2.line(v,(int(x+dx*12),int(y+dy*12)),(int(x+dx*27),int(y+dy*27)),cc,w_)
                if k==0:txt(v,(int(x)+1,int(y)+1),'?',VT(32),(24,8,30),'mm');txt(v,(int(x),int(y)),'?',VT(32),(255,226,110),'mm')
        pain(v,t,lp(1,8,1-ss(t,s+.05,s+.85)));LB(v,t,a+.05,c['point']-.04,'MOST BACK PAIN','');LB(v,t,c['point'],s-.04,'NO SINGLE CAUSE','YOU CAN POINT AT');LB(v,t,s,c['ask']-.05,'IT SETTLES','BY ITSELF',None,GRN)
    elif t<c['weak']:                                            # ask him
        a=c['ask'];im=ROOM['wide']['im'][:,230:530].copy();im=blurdark2(im);d=FRONT[shoulder(t)];put(im,d['im'],d['m'],150,306,1.);v,p=view(im,*keys(t,[(a,(150,262,1.12)),(c['weak'],(150,244,1.30))]));flags(v,t,FT);LB(v,t,a+.05,c['weak']-.05,'SO ASK FIRST','',None,GOLD)
    elif t<c['fever']:                                           # weak or numb
        a,n=c['weak'],c['numb'];im=dusk(700);k=ss(t,a+.10,a+.42);k-=.25*math.exp(-max(0,t-a-.42)*6)*math.sin(max(0,t-a-.42)*22)*(t>a+.42);d=WEAK[int(cl(k)*7.9)];M_,y=walker(im,d,150)
        if t>n:
            lx,ly=150+(d['pts']['foL'][0]-150)*PS,y+(d['pts']['foL'][1]-180)*PS;kx,ky=150+(d['pts']['knL'][0]-150)*PS,y+(d['pts']['knL'][1]-180)*PS;q=ss(t,n,n+.35);ax=np.array([lx-kx,ly-ky]);u=np.clip(((X-kx)*ax[0]+(Y-ky)*ax[1])/(ax@ax),0,1.2);D=np.hypot(X-kx-u*ax[0],Y-ky-u*ax[1]);z=M_&(D<20)&(u>1.15*(1-q))&(TL<.75);im[z]=np.clip(im[z]*.3+np.array([120,190,235])*.6,0,255);r=np.random.default_rng(int(t*14))
            for i in range(26):
                g=r.uniform(1-q,1.1);x,y_=kx+g*ax[0]+r.uniform(-15,15),ky+g*ax[1]+r.uniform(-6,6);im[int(y_)%520,int(x)%300]=(255,255,255)
        v,p=vg(t,a,c['fever'],im,'NEW WEAKNESS' if t<n else 'NEW WEAKNESS','OR NUMBNESS',(150,270,1.12),(150,330,1.62))
    elif t<c['wl']:
        a=c['fever'];im=BFEV.copy();d=FRONT[shoulder(t)];M_=put(im,d['im'],d['m'],126,312,1.);z=M_&(Y<250)&(im[...,0]>im[...,1]+20)&(im[...,1]>40);im[z]=np.clip(im[z]*np.array([1.10,.80,.76])+np.array([14,0,0]),0,255);thermo(im,236,240,ss(t,a+.02,a+.34)*.95+.05,t)
        for i in range(8):r=np.random.default_rng(i);x=126+r.uniform(-44,44);y=130+((t*60*r.uniform(.6,1.2)+r.uniform(0,90))%90);cv2.circle(im,(int(x),int(y)),2,(170,226,250),-1)
        v,p=vg(t,a,c['wl'],im,'FEVER','',(150,226,1.20),(150,220,1.32))
    elif t<c['canc']:
        a=c['wl'];im=BWEI.copy();d=SCALE[0];put(im,d['im'],d['m'],150,250,1.);k=ss(t,a+.08,a+.60);cen=np.array(d['dial'][0])+[0,-10];n=np.array([d['dial'][21:42][i] for i in range(21)])+[0,-10];n=n[::-1]
        for i in range(21):
            u=(n[i]-cen);cv2.line(im,tuple((cen+u*(.84 if i%5 else .72)).astype(int)),tuple(n[i].astype(int)),(40,30,70),2 if i%5==0 else 1)
        f=lp(16.5,5.,k)+.5*math.sin(t*40)*(k<1);i=int(f);e=n[i]*(1-f%1)+n[min(20,i+1)]*(f%1);cv2.line(im,tuple(cen.astype(int)),tuple((cen+(e-cen)*.94).astype(int)),(60,6,20),5);cv2.line(im,tuple(cen.astype(int)),tuple((cen+(e-cen)*.94).astype(int)),(232,36,54),3);cv2.circle(im,tuple(cen.astype(int)),5,(40,20,50),-1)
        v,p=vg(t,a,c['canc'],im,'WEIGHT LOSS','',(150,300,1.16),(146,322,1.30))
    elif t<c['fall']:
        a=c['canc'];im=BDES.copy();q=t-a;m=np.ones((236,214),bool)
        for i,(x,y,r) in enumerate(((112,300,-7),(196,288,5))):
            put(im,(FOLD[0]*np.array([.72,.78,.86])).astype(np.uint8),FOLD[1],x,y,.96,r)
        y=lp(560,250,1-(1-cl(q/.20))**2);s=np.zeros_like(im);k=put(s,FOLD[0],FOLD[1],158,y+9,1.02,-3);im[k]=(im[k]*.45).astype(np.uint8);put(im,FOLD[0],FOLD[1],150,y,1.02,-3);v,p=vg(t,a,c['fall'],im,'CANCER BEFORE','',(150,256,1.12),(150,270,1.34))
    elif t<c['night']:
        a=c['fall'];q=t-a;im=lane(180);h=FALL[0]['m'];tl=lp(0,16,ss(q,.05,.5));put(im,FALL[0]['im'],h,190+tl*.6,262,.80,-tl*.7);k=cl(q/.46);x=lp(196,176,k);y=lp(150,390,k*k);ro=lp(0,78,k)
        if q>.46:y=390-10*math.sin(min(1,(q-.46)/.18)*math.pi);ro=78
        floorsh(im,x,428,30+30*k,8);d=FALL[1+(int(t*9)%3 if k<1 else 0)];put(im,d['im'],d['m'],x,y,.80,ro)
        if .46<q<.85:
            r=np.random.default_rng(4)
            for i in range(26):
                g=r.uniform(-3.1,0);s=r.uniform(50,190);u=q-.46;X0_,Y0_=x+r.uniform(-50,50)+math.cos(g)*s*u,418+math.sin(g)*s*.5*u+200*u*u;cv2.circle(im,(int(X0_),int(min(434,Y0_))),int(r.integers(2,6)*(1-u*2)+1),[(250,236,214),(220,196,180)][i%2],-1)
        dx,dy=shake(q-.46,12);v,p=vg(t,a,c['night'],im,'A BAD FALL','',(150+dx,262+dy,1.12),(150+dx,290+dy,1.20),sh=0)
    elif t<c['yes']:
        a=c['night'];im=BNIG.copy();o=1 if (t-a)%.9>.78 else 0;d=BED[o];put(im,d['im'],d['m'],118,300,1.);painspots(im,194,318,t,.9);k=(np.hypot(X-98,Y-96)>200)&(TL<.10);im[k]=(im[k]*.6).astype(np.uint8);v,p=vg(t,a,c['yes'],im,'SEVERE PAIN','AT NIGHT',(150,250,1.12),(176,282,1.34))
    elif t<c['urine']:                                           # then yes, look, quickly
        a,b=c['yes'],c['quick'];im=BSCN.copy();k=ss(t,a+.15,a+1.25);d=SCAN[int(k*7.9)];floorsh(im,150,414,150,26);put(im,d['im'],d['m'],150,262,1.);u=t*7
        for j in range(3):
            g=u+j*2.1;e=np.array([172+66*math.cos(g)*.86,224+66*math.sin(g)])
            cv2.circle(im,(int(e[0]),int(e[1])),4,(150,250,255),-1);cv2.circle(im,(int(e[0]),int(e[1])),2,(255,255,255),-1)
        dx,dy=shake(t-b,5);v,p=view(im,*[m_+n_ for m_,n_ in zip(keys(t,[(a,(150,250,1.12)),(b,(156,240,1.24)),(b+.2,(166,232,1.52)),(c['urine'],(168,230,1.60))]),(dx,dy,0))]);flags(v,t,FT);LB(v,t,a+.05,b-.04,'THEN YES, LOOK','FOR THE CAUSE',None,GRN);LB(v,t,b,c['urine']-.05,'AND QUICKLY','',None)
    elif t<c['none']:                                            # the emergency
        a,b,e=c['urine'],c['nleg'],c['emer'];m=a+.62
        if t<m:im=BCAU.copy();d=CAU[int(ss(t,a+.05,a+.45)*8.9)];put(im,d['im'],d['m'],150,260,1.);dx,dy=shake(t-a-.42,7);v,p=view(im,*[m_+n_ for m_,n_ in zip(keys(t,[(a,(150,250,1.12)),(a+.4,(146,238,1.44)),(m,(146,236,1.52))]),(dx,dy,0))])
        elif t<e:im,bl,sq=pelscene(t,ss(t,m,m+1.1),ss(t,b,b+.6));v,p=view(im,*keys(t,[(m,(150,238,1.10)),(b,(140,250,1.16)),(b+.4,(176,272,1.34)),(e,(178,274,1.38))]))
        else:im=BCAU.copy();d=CAU[8];put(im,d['im'],d['m'],150,260,1.);v,p=view(im,*keys(t,[(e,(148,206,1.32)),(c['none'],(148,204,1.52))]));flash(v,(t-e)*1.2)
        if int(t*7)%2 or t>e:edge(v,(236,26,46))
        if t>m-.05:redcard(v,t,m-.05,b+.02,e+.02)
        LB(v,t,a+.05,m-.06,'NERVES SQUEEZED','',None);None
    elif t<c['noscan']:
        a=c['none'];im=blurdark2(ROOM['wide']['im'][:,230:530].copy());d=(FROK if t>a+.25 else FRONT)[shoulder(t)];put(im,d['im'],d['m'],150,306,1.);v,p=view(im,*keys(t,[(a,(150,250,1.24)),(c['noscan'],(150,256,1.14))]));flags(v,t,[0]*6,a+.10);LB(v,t,a+.05,c['noscan']-.04,'NONE OF THAT?','',None,GRN)
    elif t<c['nobed']:
        a=c['noscan'];im=BSCN.copy();d=SCAN[0];floorsh(im,150,414,150,26);put(im,d['im'],d['m'],150,250,1.);v,p=view(im,*keys(t,[(a,(150,238,1.12)),(c['nobed'],(150,238,1.18))]));cross(v,t-a-.42,40,96,190,210);LB(v,t,a+.05,c['nobed']-.05,"HE DOESN'T NEED",'A SCAN',None,GRN)
    elif t<c['move']:
        a=c['nobed'];im=BNIG.copy();d=BED[1];put(im,d['im'],d['m'],122,300,1.);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(c['move'],(150,254,1.18))]));cross(v,t-a-.36,34,150,202,190);LB(v,t,a+.05,c['move']-.05,"HE DOESN'T NEED",'HIS BED',None,GRN)
    elif t<c['treat']:
        a=c['move'];q=t-a;im=lane(1080-q*66);walker(im,PAT[wi(t,1.0)],150);v,p=view(im,*keys(t,[(a,(150,250,1.34)),(a+.5,(150,268,1.14)),(c['treat'],(150,266,1.12))]));pain(v,t,lp(4,1,ss(t,a+.1,a+.9)));LB(v,t,a+.05,c['treat']-.05,'HE NEEDS TO','KEEP MOVING',None,GRN,392)
    else:v=ending(t)
    return cuts(v,t,C,['back','first','post','teach','runr',c['look']+.42,'so2','worn','none1','betw','hair','hurt','found','most','ask','weak','fever','wl','canc','fall','night','yes','urine',c['urine']+.62,'emer','none','noscan','nobed','move','treat',LAST])
def blurdark2(im):a=cv2.resize(cv2.resize(im,None,fx=1/6,fy=1/6,interpolation=cv2.INTER_AREA),(W,H),interpolation=0);return np.clip(a*np.array([.8,.85,.95]),0,255).astype(np.uint8)
def discs(t):
    """into the spine: young disc, then the years; the same thing in his hair"""
    a,s,y,d_,f,sp,h,u=[c[k] for k in('betw','soft','years','dry','flat','spread','hair','hurt')]
    if t<y:
        q=t-s-.10;w=.5-.5*math.cos(max(0,q)*2*math.pi/.62) if q>0 else 0;d=SQ[1+int(round(w*3))];im=deep(d,t);e=d['Q'][1];z=keys(t,[(a,(e[0]+10,e[1],3.0)),(a+.42,(150,262,1.12)),(s,(140,262,1.16)),(s+.3,(116,264,1.52)),(y,(118,264,1.58))]);v,p=view(im,*z)
        if q>0:x=p(76,0)[0];up,dn=p(0,212),p(0,316);o=10*w;arrow(v,int(x),int(up[1]-52+o),40);arrow(v,int(x),int(dn[1]+56-o),-40)
        pain(v,t,0);LB(v,t,a+.05,s-.05,'BETWEEN','YOUR BONES',p(100,196),BLU);LB(v,t,s,y-.05,'SOFT CUSHIONS','',p(e[0],e[1]),BLU);return v
    if t<h or t>=u:
        k=np.interp(t,[y,d_,d_+.55,f,f+.42,sp+.05,sp+.62],[0,.6,6,6.3,11,11.4,16]) if t<h else 16;i=int(k);d=AGE[i];im=deep(d,t);e=d['Q'][1];w=1.5*math.sin(t*2)
        z=keys(t,[(y,(118,262,1.50)),(d_,(116,264,1.44)),(f,(118,266,1.40)),(sp,(136,268,1.46)),(sp+.3,(150,262,1.72)),(h,(152,262,1.76))]) if t<h else keys(t,[(u,(140,262,1.50)),(c['found'],(150,262,1.14))]);v,p=view(im,z[0],z[1]+w,z[2]);pain(v,t,0)
        if t<h:years(v,cl((t-y)/(sp+.62-y)),t)
        LB(v,t,y+.03,d_-.04,'OVER THE YEARS','');LB(v,t,d_,f-.04,'THEY DRY','',p(e[0]+6,e[1]) if t>d_+.1 else None,GOLD);LB(v,t,f,sp-.03,'FLATTEN','',p(e[0]+6,e[1]) if t>f+.1 else None,GOLD);LB(v,t,sp,h-.05,'AND SPREAD','AT THE EDGES',p(e[0]+66,e[1]-22) if t>sp+.32 else None,GOLD);LB(v,t,u,c['found']-.05,"IT DOESN'T",'HAVE TO HURT',None,GRN)
        if t>u+.25:tick(v,186,43,15)
        return v
    q=ss(t,h+.05,h+.90);im=bgd('04222a 0a3c46 126068 2a8c8c 62b8b0',6,(180,120,90)) if not hasattr(discs,'b') else discs.b.copy();discs.b=im.copy();d=HEAD[int(q*9.9)];put(im,d['im'],d['m'],150,218,.90);g=deep(AGE[int(q*16.9)],t);cv=cv2.warpAffine(g,np.float32([[1.62,0,150-96*1.62],[0,1.62,356-264*1.62]]),(W,H),flags=0);k=Y>258;im[k]=cv[k];im[256:262]=(250,226,140);im[255]=im[262]=(30,14,40)
    v,p=view(im,*keys(t,[(h,(150,258,1.10)),(u,(150,256,1.14))]));years(v,q,t,x=14,y=26);pain(v,t,0,x=106,y=26);LB(v,t,h+.04,u-.05,'LIKE HAIR','GOING GREY',None,GOLD,392);return v
LAST=DUR-.22
def ending(t):
    """he walks in past the light box; the film comes off the wall"""
    a,b=c['treat'],c['notpic'];R=ROOM['wide'];(x0,y0),(x1,y1)=R['box'];full=R['im'].copy()
    if t>=LAST:im,_,_=boxshot(t,-330-(DUR-t)*1500,-7,0.,lp(1.,.45,ss(t,LAST,DUR-.03)));v,p=view(im,150,256,1.12);return v
    sc=.50;cx,cy=(x0+x1)/2,(y0+y1)/2;q=t-b-.50;fy=0 if q<0 else 900*q*q;ro=0 if q<0 else 60*q
    if fy<340:
        s=full.copy();m=np.ones(FLM.shape[:2],bool);A=FLM.copy();cv2.ellipse(A,(int(FQ[1][0])+10,int(FQ[1][1])),(36,25),-18,0,360,(255,48,58),6);h,w=m.shape;M_=cv2.getRotationMatrix2D((w/2,h/2),-ro,sc);M_[0,2]+=cx-w/2;M_[1,2]+=cy+2+fy-h/2;aa=cv2.warpAffine(A,M_,(560,520),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),M_,(560,520),flags=0)>0;yy=np.mgrid[0:520,0:560][0];mm&=yy<430;full[mm]=aa[mm]
    for x in(cx-48,cx+48):yy_=int(y0);full[yy_-3:yy_+8,int(x)-9:int(x)+9]=(24,140,150)
    k=(t-a)/(LAST-a);wx=lp(420,196,min(1,k*1.02));sw=.92;d=WALKB[wi(t,1.02)];foot=452
    ox=int(np.interp(t,[a,b-.35,b+.25,LAST],[236,176,52,20]));im=full[:,ox:ox+300].copy();xx=wx-ox;floorsh(im,xx,foot-6,50,9);s=PS*1.0
    dd=PAT[wi(t,1.02)];put(im,dd['im'],dd['m'],xx,foot-(345.7-180)*.95,.95)
    v,p=view(im,*keys(t,[(a,(150,262,1.12)),(b,(150,250,1.16)),(LAST,(140,250,1.16))]));LB(v,t,a+.05,b-.05,'TREAT THE MAN','WHO WALKED IN',None,GRN,392);LB(v,t,b,LAST-.06,'NOT THE PICTURE','HE BROUGHT',None,RED,392);return v
if __name__=='__main__':main('greyhairs',frame,DUR,sys.argv)
