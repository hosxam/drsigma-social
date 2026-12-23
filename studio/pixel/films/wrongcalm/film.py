import sys;sys.path.insert(0,'/home/claude/px/vid/wrongcalm')
from scen import *
import scen;_b=scen._b
C,DUR=cues('wrongcalm',dict(sweat=('hes sweating',0,-.06),shout=('and hes',0,-.04),inj=('one injection',0,-.08),him=('him quiet',0,-.10),why=('why could',0,-.08),
 last=('his last',0,-.10),twelve=('12 hours',0,-.10),years=('for years',0,-.12),leaned=('leaned on',0,-.06),calm=('calm switch',0,-.05),now=('now nobody',0,-.06),cells=('and the',0,-.08),fire=('fire',0,-.02),fast=('faster',0,-.04),
 some=('somebody',0,-.10),halo=('haloperidol',0,-.06),look=('look',0,-.10),relax=('relaxes',0,-.30),room=('the room',0,-.08),quiet=('quiet',1,-.05),back=('but go',0,-.08),inside=('inside',0,-.10),press=('it pressed',0,-.10),diff=('different',0,-.02),
 storm=('the storm',0,-.08),wall=('and the',1,-.06),seiz=('seizure',0,-.10),lower=('lower',0,-.26),like=('its like',0,-.10),cut=('cutting',0,.10),noise=('the noise',0,-.06),stops=('stops',0,-.03),kit=('the kitchen',0,-.06),burn=('burning',0,-.05),
 so=('so in',0,-.12),gets=('he gets',0,-.10),fits=('that fits',0,-.08),empty=('empty',0,-.04),benzo=('abenzodiazepine',0,-.10),presses=('it presses',0,-.06),used=('used to',0,-.05),shake=('the shaking',0,-.10),settle=('settles',0,-.05),risk=('and the',2,-.08),down=('comes down',0,-.05),
 thia=('then thiamine',0,-.10),vit=('vitamin',0,-.40),before=('before the',0,-.06),sugar=('sugar',0,-.08),keep=('if he',0,-.10),things=('things',0,-.06),halo2=('haloperidol',1,-.10),join=('join',0,-.10),never=('never',0,-.08),alone=('its own',0,-.02),
 easy=('quiet is',0,-.10),safe=('quiet and',0,-.08),job=('thats the',0,-.04)),tail=1.10)
c=C
MAN=Man('b0');BU=ld('bust');BRN=BU['brain'];WD=ld('ward');RL=ld('rail');TR=ld('tray')
for k in('wide','mid','fit'):
    d=WD[k];d['R']=[np.where(m[...,None],a,d['room']['im']).astype(np.uint8) for a,m in d['F']]
BGR=np.roll((WD['mid']['room']['im']*.62).astype(np.uint8),60,1)
def flat_(a,m):b=BGR.copy();o=cv2.dilate(m.astype(np.uint8),K3)>0;b[o]=OL;b[m]=a[m];k=(b.sum(-1)<90)&(Y_<130)&(X_>205);b[k]=BGR[k];return b
RC,RT,RR=[[flat_(a,m) for a,m,_ in RL[k]] for k in('clamp','trem','rest')];TIP=RL['rest'][0][2]
# ------------------------------------------------ score
STK=[(0,.95),(c['years'],.55),(c['leaned']+.4,.55),(c['calm']+.4,.14),(c['now']+.1,.14),(c['cells'],.45),(c['fast'],.72),(c['some'],.95),(c['benzo']+.45,.95)]
def level(t):
    b=c['benzo']+.45
    if t<b:return float(np.interp(t,[a for a,_ in STK],[v for _,v in STK]))
    if t>c['easy']-.05:return .12+.05*ss(t,DUR-.5,DUR)
    n=(t-b)/(c['risk']+.9-b)*5;return lp(.95,.14,cl((math.floor(n)+ss(n%1,0,.45))/5))
def wallv(t):
    if t<c['lower']:return 1.
    if t<c['down']-.1:return 1-.42*ss(t,c['lower'],c['lower']+.25)
    return .58+.42*ss(t,c['down']-.1,c['down']+.55)
def hud(v,t,t0):
    y=int(lp(-60,24,ss(t,t0,t0+.18)));l=level(t);w=wallv(t);x0,x1,h=12,258,44
    if y<-50:return
    st,col=('CALM',(90,226,200)) if l<.35 else ('HIGH',(255,190,80)) if l<.8 else ('STORM',(255,86,70));Z=np.zeros((h,x1-x0,3),np.uint8);Z[:]=(150,152,176);Z[1:-1,1:-1]=(12,12,28)
    txt(Z,(7,4),'INSIDE HIS BRAIN',SK,(168,164,204));on=l<.8 or int(t*5)%2==0;txt(Z,(7,10),st,VT(32),col if on else tuple(int(q*.7) for q in col))
    X0,X1=83,152;Z[15:38,X0:X1]=(6,6,16);n=X1-X0;i=np.arange(n);T=t-(n-i)/60;A=np.array([level(max(0,q)) for q in T[::6]]).repeat(6)[:n];p=26-(10*A**1.3)*(np.sin(T*(8+26*A))*.6+np.sin(T*(17+37*A)+1)*.45);p=[np.stack([X0+i,np.clip(p,16,36)],1).astype(np.int32)];cv2.polylines(Z,p,False,tuple(int(q*.4) for q in col),3);cv2.polylines(Z,p,False,col,1)
    # the seizure wall, five courses
    txt(Z,(160,4),'SEIZURE WALL',SK,(168,164,204));B=w*5
    for j in range(4):
        for q in range(-1,6):
            x=160+q*14+(7 if j%2 else 0);a,b=max(160,x),min(236,x+12);yy=33-j*6.3
            if b-a<3:continue
            k=(j+1)*1.25<=B+.05+(q%3)*.12*(w<.99);Z[int(yy):int(yy)+5,a:b]=((206,116,88) if k else (34,30,50));
            if k:Z[int(yy),a:b]=(244,176,140)
    v[max(0,y)+3:y+h+3,x0+3:x1+3]=(v[max(0,y)+3:y+h+3,x0+3:x1+3]*.35).astype(np.uint8);v[max(0,y):y+h,x0:x1]=Z[max(0,-y):]
# ------------------------------------------------ people
def sweat(im,t,x,y,sc,n=16,k=1.):
    m=MAN
    for i in range(n):
        r=np.random.default_rng(i+2);tm=i%2==0;bx=(-1)**(i//2)*(r.uniform(55,64) if tm else r.uniform(4,50));y0=r.uniform(795,830) if tm else r.uniform(848,868);p=(t*r.uniform(.35,.7)+r.uniform())%1;by=y0-(max(0,p-.3)/.7)**1.5*(95 if tm else 22);px,py=m.px(bx,by);px=x+(px-m.w/2)*sc;py=y+(py-m.h/2)*sc;s=int(round((2+1.6*min(1,p*3))*k));px,py=int(px),int(py)
        if p>.35:cv2.line(im,(px,py-s*3-int(8*p)),(px,py),tuple(int(q) for q in np.clip(im[int(cl(py-s*3-6,0,H-1)),int(cl(px,0,W-1))].astype(int)+30,0,255)),1)
        cv2.ellipse(im,(px+1,py+1),(s,int(s*1.6)),0,0,360,(110,54,44),-1);cv2.ellipse(im,(px,py),(max(1,s-1),int(s*1.5)),0,0,360,(182,216,238),-1);cv2.circle(im,(px-1,py-1),1,(255,255,255),-1)
PIL=ramp(np.clip(.62-.0010*(X_-120)-.0006*Y_+.08*np.sin((X_*.6+Y_)*.05+noise(H,W,16,4)*1.5)-.30*np.exp(-(((X_-150)/110)**2+((Y_-230)/170)**2)),0,.99),hx('241c3c 3c3458 5c5478 827a9c aca6c0 d4d0e0 f4f2f8'),.9)
CURT=(WD['mid']['room']['im'][:, :110]).copy();CU=np.zeros((H,W,3),np.uint8)
for i in range(6):CU[:,i*50:(i+1)*50]=CURT[:,8:58]
CU=(CU*.78).astype(np.uint8);PM=((X_-150)/150)**4+((Y_-330)/210)**4<1
def bust(t,dy=0,sc=.86,x=150,y=296,bg='pil',tremor=0.,**f):
    im=CU.copy() if bg!='none' else None
    if bg=='shadow':shadows(im,t)
    sh_=84 if bg=='shadow' else 0;o=((X_-154)/153)**4+((Y_-336-sh_)/213)**4<1;im[o]=OL;q_=((X_-150)/150)**4+((Y_-330-sh_)/210)**4<1;im[q_]=PIL[q_];j=(tremor*1.6*math.sin(t*51),tremor*1.1*math.cos(t*43));a=MAN.face(**f);oput(im,a,MAN.m,x+j[0],y+dy+j[1],sc);return im,(x+j[0],y+dy+j[1])
def shadows(im,t):
    """drifting shapes on the curtain: what only he can see"""
    for i in range(9):
        r=np.random.default_rng(i+31);x=(r.uniform(0,W)+t*r.uniform(16,34)*(1 if i%2 else -1))%340-20;y=70+r.uniform(0,120)+12*math.sin(t*2.1+i);s=r.uniform(15,24);w=s*(.35+.65*abs(math.sin(t*7+i)))
        k=np.zeros((H,W),np.uint8)
        for sd in(-1,1):cv2.ellipse(k,(int(x+sd*w*.9),int(y-3)),(int(w),int(s*.62)),-24*sd,0,360,1,-1);cv2.ellipse(k,(int(x+sd*w*.7),int(y+s*.5)),(int(w*.7),int(s*.45)),24*sd,0,360,1,-1)
        cv2.ellipse(k,(int(x),int(y+2)),(3,int(s*.7)),0,0,360,1,-1);z=(k>0)&(BT<.86);im[z]=(im[z]*.30).astype(np.uint8)
def arcs(im,t,x,y,a0,n=4,col=(255,226,120)):
    for i in range(n):
        p=(t*1.7+i/n)%1;R=int(22+118*p);sp=int(30+8*p)
        for w,cc in((5,(44,14,30)),(3 if p<.65 else 2,col if p<.6 else tuple(int(u*.75) for u in col))):cv2.ellipse(im,(int(x),int(y)),(R,R),a0,-sp,sp,cc,w)
def loudf(k,t):return WD[k]['R'][int(t*11)%6].copy()
def quietf(k,t):return WD[k]['R'][6+int(round(1+math.sin(t*1.7)))].copy()
def hand_on(t,mode,q=0.):
    """mode clamp q 0..1 | trem | rest"""
    return (RC[int(round(cl(q)*4))] if mode=='clamp' else RT[int(t*21)%6] if mode=='trem' else RR[int(round(1+math.sin(t*1.7)))]).copy()
def tray(t,a,kind,grab):
    """hand comes in, takes one syringe, lifts it at `grab`"""
    q=t-grab;d=TR[kind];z=d['z'];base='both' if q<0 else('nogrey' if kind=='grey' else 'nogreen');im=TR[base].copy()
    if q<0:
        k=cl((q+.42)/.42);im0,m=d['open'][0 if k<.75 else 1];dy=int(190*(1-ss(k,0,.9)));dx=int(24*(1-k))
    else:im0,m=d['hold'];k=cl(q/.5);dy=-int(24*ss(q,.02,.4)+(150*ss(q,.6,1.4)));dx=int(5*math.sin(q*3))
    M_=np.float32([[1,0,dx],[0,1,dy]]);a_=cv2.warpAffine(im0,M_,(W,H),flags=0);m_=cv2.warpAffine(m.astype(np.uint8),M_,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE if dy<0 else cv2.BORDER_CONSTANT)>0
    if dy<0:m2=cv2.warpAffine(im0,M_,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);a_=m2
    lf=10 if q<0 else 6+int(20*ss(q,0,.4));sh=np.roll(np.roll(m_,lf,0),lf//2,1);sh[:lf]=False;im[sh&~m_]=(im[sh&~m_]*.52).astype(np.uint8);o=cv2.dilate(m_.astype(np.uint8),K3)>0;im[o]=OL;im[m_]=a_[m_];return im
def glint(im,t,x0,x1,y0,y1):
    p=(t*.8)%1.6;k=(np.abs(X_+(Y_-y0)*.4-lp(x0,x1,p))<5)&(X_>x0)&(X_<x1)&(Y_>y0)&(Y_<y1)&(BT<.5);im[k]=np.clip(im[k].astype(int)+80,0,255).astype(np.uint8)
def brainwin(im,pos,sc,op,t,l):
    """a round window opens on his forehead; the cortex is still firing"""
    x,y=pos;bx,by=x+3,y-126*sc;R=op*88;d=np.hypot((X_-bx)/1.08,Y_-by);k=d<R;im[k]=ramp(np.clip(.3+.08*P1[1][:H],0,.99),hx('0c0618 1a0c2c 2c1442'),.9)[k];a,m=BRN;s2=sc*1.0;t2=im.copy();b=put(t2,a,m,x,y,s2);pl=plasma(t,l);lm=(t2.mean(-1)/255);z=b&k;im[z]=t2[z];h=z&(BT<l*(.36+.30*np.sin(d*.18-t*13)));im[h]=np.clip(t2[h]*.45+pl[h]*.75,0,255).astype(np.uint8)
    r=np.random.default_rng(int(t*9))
    for i in range(int(5*l*op)):
        a_=r.uniform(0,6.28);q=[(bx+r.uniform(-.6,.6)*R,by+r.uniform(-.5,.5)*R)]
        for s in range(6):a_+=r.normal(0,.7);q.append((q[-1][0]+9*math.cos(a_),q[-1][1]+8*math.sin(a_)))
        q=[np.array(q,np.int32)];cv2.polylines(im,q,False,(255,170,70),3);cv2.polylines(im,q,False,(255,255,236),1)
    e=np.abs(d-R)<2.4;im[e]=(255,226,170);im[np.abs(d-R-3)<1]=OL;return bx,by
_PH=np.cumsum([(.7+4.4*max(0,level(i/60)-.12)**1.3)/60 for i in range(int(DUR*60)+60)])
phase=lambda t:float(_PH[int(t*60)])
def fall(t,a,k,d=.5):return cl((t-a)/d)**.8*k
def frame(t):
    HK=.17
    if t<c['sweat']:
        q=t-HK
        if t<HK:im=hand_on(t,'clamp',(t+.03)/HK)
        elif q<.12:im=hand_on(t,'clamp',1)
        else:im=hand_on(t,'trem')
        dx,dy=shake(q,8);a=1.7*min(1,max(0,q)*8);v,p=view(im,150+dx+a*math.sin(t*67),268+dy+a*math.cos(t*59),1.14+.05*t)
        if 0<=q<.3:
            for i in range(8):
                g=i*math.pi/4+.2;r0,r1=30+150*q,42+230*q;x,y=p(138,272);cv2.line(v,(int(x+r0*math.cos(g)),int(y+r0*.7*math.sin(g))),(int(x+r1*math.cos(g)),int(y+r1*.7*math.sin(g))),(255,240,180),2)
        LB(v,t,.10,c['sweat']-.03,"HE'S SHAKING",'',None,RED)
    elif t<c['shout']:
        a=c['sweat'];im,ps=bust(t,tremor=1.,open=(1.05,1.05),pup=(2.7,2.7),gaze=(1.4*math.sin(t*5),-.4),brow=.7,pain=.6,mouth=.12,pale=.12);sweat(im,t+1.3,*ps,.86,18,1.25);v,p=view(im,150,226,lp(1.18,1.34,cl((t-a)/.8)));LB(v,t,a+.02,c['shout']-.03,"HE'S SWEATING",'',None,BLU)
    elif t<c['inj']:
        a=c['shout'];im=loudf('mid',t);hx_,hy=WD['mid']['head'][0];arcs(im,t,hx_-36,hy+22,196);dx=1.4*math.sin(t*55);v,p=view(im,150+dx,238,lp(1.12,1.18,cl((t-a)/.8)));LB(v,t,a+.02,c['inj']-.03,"HE'S SHOUTING",'',None,GOLD,40)
    elif t<c['why']:
        a=c['inj'];g=c['him'];im=tray(t,a,'grey',g);glint(im,t,60,230,140,200) if t<g-.3 else 0;v,p=view(im,*keys(t,[(a,(150,232,1.12)),(g,(150,250,1.20)),(c['why'],(150,240,1.24))]));LB(v,t,a+.02,c['why']-.04,'ONE INJECTION','MAKES HIM QUIET',None,GRN)
    elif t<c['last']:
        a=c['why'];im=(loudf('mid',t)*.62).astype(np.uint8);hx_,hy=WD['mid']['head'][0];arcs(im,t,hx_-36,hy+22,196,4,(200,160,90));k=ss(t,a-.05,a+.25);d,m=TR['grey']['hold'];oput(im,d,m,150+3*math.sin(t*2),lp(430,246,k)+2*math.sin(t*3.1),1.04,8);v,p=view(im,150,262,lp(1.12,1.20,cl((t-a)/1.1)));LB(v,t,a+.02,c['last']-.04,'WHY COULD IT BE','THE WRONG ONE?')
    elif t<c['years']:
        a=c['last'];k=ss(t,a+.15,c['twelve']+.35);im=shelf(t,3.1+12*k,k);v,p=view(im,*keys(t,[(a,(140,262,1.16)),(c['twelve'],(140,262,1.14)),(c['years'],(146,262,1.10))]));LB(v,t,a+.03,c['twelve']-.03,'HIS LAST DRINK','',p(118,345),GOLD,258);LB(v,t,c['twelve'],c['years']-.04,'12 HOURS AGO','',None,RED,258)
    elif t<c['leaned']:
        a=c['years'];im,ps=bust(t,tremor=.6,open=(.9,.9),pup=(2.5,2.5),gaze=(0,-1.5),brow=.6,pain=.5,mouth=.05);sweat(im,t,*ps,.86,12,1.1);b=brainwin(im,ps,.86,ss(t,a+.05,a+.45),t,.55);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(a+.45,(150,210,1.3)),(c['leaned'],(152,b[1],2.6))]));LB(v,t,a+.03,c['leaned']-.04,'INSIDE HIS BRAIN','',None,BLU)
    elif t<c['cells']:
        a=c['leaned'];n=c['now'];k=fall(t,a+.32,.96,.55) if t<n+.15 else max(0,.96*math.exp(-(t-n-.15)*7)*math.cos((t-n-.15)*18));im,p0,p1=inside(t,level(t),k,0,[(AMB,a+.16,n+.05,14)],(),(a+.8<t<n+.2,0));v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['calm'],(116,240,1.34)),(n,(116,244,1.36)),(c['cells'],(118,232,1.24))]))
        LB(v,t,a+.02,n-.04,'ALCOHOL PRESSED',"HIS 'CALM' SWITCH",None,GOLD);LB(v,t,n+.02,c['cells']-.04,'NOW NOBODY','IS ON IT',p(p0[0],p0[1]) if t>n+.5 else None,BLU)
    elif t<c['some']:
        a=c['cells'];im=cells_(t,level(t),phase(t));v,p=view(im,*[z+(1.5*math.sin(t*47)*(t>c['fast']) if i<2 else 0) for i,z in enumerate(keys(t,[(a,(100,300,1.9)),(c['fast'],(130,270,1.45)),(c['some'],(150,262,1.12))]))]);LB(v,t,a+.02,c['fast']-.04,'THE CELLS FIRE','',None,GOLD);LB(v,t,c['fast'],c['some']-.04,'FASTER','AND FASTER')
        if t>c['fast']+.4 and int(t*5)%2==0:edge(v,(224,40,50))
    elif t<c['look']:
        a=c['some'];g=a+.55;im=tray(t,a,'grey',g);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(g,(150,262,1.26)),(c['look'],(150,250,1.30))]));LB(v,t,a+.03,c['halo']-.04,'SOMEBODY','REACHES FOR',None,RED);LB(v,t,c['halo'],c['look']-.04,'HALOPERIDOL','',None,RED)
    elif t<c['room']:
        a=c['look'];k=ss(t,a+.40,c['relax']+.45);im,ps=bust(t,dy=1.5*math.sin(t*1.8)*k,tremor=1-k,open=(lp(1.05,.42,k),)*2,pup=(2.5,2.5),gaze=(lp(1.2*math.sin(t*5),0,k),lp(-.4,-1.8,k)),brow=lp(.8,-.2,k),pain=lp(.75,0,k),mouth=lp(.16,0,k),pale=.12);sweat(im,t,*ps,.86,int(18-8*k),1.2);v,p=view(im,150,222,lp(1.16,1.36,cl((t-a)/1.6)));LB(v,t,a+.02,c['relax']-.02,'LOOK','',None,GRN);LB(v,t,c['relax'],c['room']-.04,'HIS FACE','RELAXES',None,GRN)
    elif t<c['back']:
        a=c['room'];im=quietf('wide',t);v,p=view(im,*keys(t,[(a,(172,240,1.34)),(c['back'],(150,250,1.12))]));LB(v,t,a+.02,c['back']-.04,'THE ROOM','GOES QUIET',None,GRN)
    elif t<c['press']:
        a=c['back'];im,ps=bust(t,dy=1.2*math.sin(t*1.8),open=(.30,.30),pup=(2.4,2.4),gaze=(0,-2),brow=-.2,pale=.12);sweat(im,t,*ps,.86,10,1.1);b=brainwin(im,ps,.86,ss(t,a+.10,a+.5),t,.95);v,p=view(im,*keys(t,[(a,(150,240,1.14)),(a+.5,(150,206,1.30)),(c['press'],(152,b[1],3.0))]));LB(v,t,a+.02,c['press']-.04,'BUT GO BACK','INSIDE')
    elif t<c['storm']:
        a=c['press'];k=fall(t,a+.42,1,.35);im,p0,p1=inside(t,level(t),0,k,(),[('cube',a+.26,None,10)],(0,t>a+.7),1.);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['diff'],(186,238,1.40)),(c['storm'],(180,244,1.34))]));LB(v,t,a+.02,c['storm']-.04,'IT PRESSED','ANOTHER SWITCH',None,(190,80,210))
    elif t<c['wall']:
        a=c['storm'];im,p0,p1=inside(t,level(t),0,1,(),[('cube',-9,None,10)],(0,1),1.);v,p=view(im,*keys(t,[(a,(140,300,1.2)),(c['wall'],(110,340,1.5))]));LB(v,t,a+.02,c['wall']-.04,'THE STORM','IS STILL THERE',None,RED,78)
    elif t<c['like']:
        a=c['wall'];f=c['lower'];im,top=dam(t,.95,20 if t<f else 15,(f,15),lp(250,232,ss(t,f,f+.4)));dx,dy=shake(t-f-.05,6);v,p=view(im,*[z+(dx if i==0 else dy if i==1 else 0) for i,z in enumerate(keys(t,[(a,(150,250,1.12)),(f,(158,226,1.24)),(c['like'],(158,232,1.27))]))])
        LB(v,t,a+.02,f-.04,'THE WALL AGAINST','A SEIZURE',p(186,300),GOLD);LB(v,t,f,c['like']-.04,'JUST GOT LOWER')if 0 else LB(v,t,f,c['like']-.04,'JUST GOT','LOWER')
        s=c['seiz']+.30
        if t>s:   # inset: a short fit under the blanket, no face
            k=ss(t,s,s+.12);w,h=112,118;j=WD['fit']['R'][int(t*13)%4];o=3+int(3*math.sin(t*50));cr=cv2.resize(j[150:450,o:o+285],(w,h),interpolation=0);x0,y0=12,int(lp(-h,84,k));Y0=max(0,y0)
            if y0+h>4:v[Y0:y0+h+4,x0-2:x0+w+4]=(16,10,20);v[Y0:y0+h,x0:x0+w]=(cr[Y0-y0:]*np.array([1.25,1.25,1.35])).clip(0,255).astype(np.uint8);cv2.rectangle(v,(x0-2,y0-2),(x0+w+1,y0+h+1),(244,238,220),2)
    elif t<c['so']:
        a=c['like'];s=c['cut'];x=t-s;on=t<s;im=hall(t,max(0,x),on=on)
        if t<c['noise']+.5:
            i=0 if x<-.12 else int(cl((x+.12)/.12)*5);dx=lp(330,150,ss(t,a+.02,s-.14))+(170*ss(t,s+.5,s+1.0));F=AL['cut'][i];oput(im,F[0],F[1],dx-F[2][0]*.8,224-F[2][1]*.8,.8)
        sd=shake(x,5);v,p=view(im,*[z+(sd[i] if i<2 else 0) for i,z in enumerate(keys(t,[(a,(150,190,1.35)),(s,(150,200,1.5)),(c['noise'],(150,190,1.42)),(c['stops']+.15,(150,170,1.36)),(c['kit']+.15,(150,392,1.36)),(c['so'],(150,396,1.60))]))])
        if 0<=x<.16:q=p(150,224);[cv2.line(v,q,(int(q[0]+34*math.cos(g)),int(q[1]+34*math.sin(g))),(255,240,160),2) for g in np.arange(0,6.28,.8)]
        LB(v,t,a+.02,c['noise']-.04,'LIKE CUTTING A','SMOKE ALARM WIRE');LB(v,t,c['noise'],c['kit']-.04,'THE NOISE STOPS','',None,GRN);LB(v,t,c['kit'],c['so']-.04,'THE KITCHEN','IS STILL BURNING',None,RED)
    elif t<c['gets']:
        a=c['so'];im=quietf('mid',t);v,p=view(im,150,236,1.14);v=film(v);v=np.roll(v,int(18*math.sin(t*40))*(t<a+.2),0);perf(v,-t*2);q=card(v,t-a-.04,'SEDATE HIM','WITH ANYTHING',306);cross(v,t-a-.40,*q)
    elif t<c['fits']+.12:
        a=c['gets'];g=a+.42;im=tray(t,a,'green',g);v,p=view(im,*keys(t,[(a,(150,240,1.12)),(g,(150,190,1.26)),(c['fits']+.12,(150,180,1.30))]));LB(v,t,a+.03,c['fits']+.08,'IN HOSPITAL','HE GETS THE DRUG',None,GRN)
    elif t<c['shake']:
        a=c['fits']+.12;b=c['benzo'];k=fall(t,b+.42,1,.5);im,p0,p1=inside(t,level(t),k,0,[(GRNP,b+.18,None,14)],(),(t>b+.8,0),level(t))
        if t<b+.2:   # the green beads hover over the empty cup, an outline shows the fit
            for i,(sx,sy) in enumerate(SLc):
                y=lp(-30,86,ss(t,a+.02*i,a+.45+.02*i))+4*math.sin(t*3+i)
                if t<b+.18+i*.045-.30:_b(im,p0[0]+sx*1.0,y+sy,9,GRNP,(1,18,13))
            if int(t*4)%2:
                for i in range(18):g=i*math.pi/9;cv2.circle(im,(int(p0[0]+58*math.cos(g)),int(p0[1]-24+17*math.sin(g))),2,(130,255,210),-1)
        elif c['used']-.35<t<c['used']+.5:
            pass
        v,p=view(im,*keys(t,[(a,(116,234,1.24)),(b,(110,232,1.30)),(b+.5,(112,236,1.36)),(c['shake'],(124,250,1.20))]));LB(v,t,a+.02,b-.04,'IT FITS THE','EMPTY SWITCH',None,GRN);LB(v,t,b,c['presses']-.04,'A BENZODIAZEPINE','',None,GRN);LB(v,t,c['presses'],c['shake']-.04,'PRESSES WHERE','ALCOHOL PRESSED',None,GRN)
    elif t<c['risk']:
        a=c['shake'];s=c['settle'];im=hand_on(t,'trem') if t<s-.12 and int((t-a)*7)%5<4 else hand_on(t,'rest');k=1-ss(t,a+.1,s+.1);v,p=view(im,150+2*k*math.sin(t*61),264+2*k*math.cos(t*53),lp(1.14,1.26,cl((t-a)/1.1)));LB(v,t,a+.02,c['risk']-.04,'THE SHAKING','SETTLES',None,GRN)
    elif t<c['thia']:
        a=c['risk'];l=level(t);im,top=dam(t,l,15 if t<c['down']-.12 else 20,None,lp(232,372,ss(t,a+.1,c['down']+.55)),c['down']-.12 if t>=c['down']-.12 else None);v,p=view(im,*keys(t,[(a,(166,226,1.26)),(c['thia'],(150,250,1.12))]));LB(v,t,a+.02,c['down']-.02,'THE RISK OF','A SEIZURE',None,GOLD);LB(v,t,c['down'],c['thia']-.04,'COMES DOWN TOO','',None,GRN)
    elif t<c['keep']:
        a=c['thia'];b=c['before'];im=drip(t,a+.05,c['sugar']+.02);v,p=view(im,*keys(t,[(a,(140,250,1.12)),(c['vit'],(126,286,1.28)),(b,(128,284,1.28)),(b+.4,(149,240,1.11)),(c['keep'],(149,236,1.12))]));LB(v,t,a+.03,c['vit']-.04,'THEN THIAMINE','',None,GOLD);LB(v,t,c['vit'],b-.04,"THAT'S",'VITAMIN B1',None,GOLD);LB(v,t,b,c['keep']-.04,'BEFORE THE','SUGAR DRIP',None,BLU)
    elif t<c['halo2']:
        a=c['keep'];im,ps=bust(t,bg='shadow',dy=2+1.2*math.sin(t*1.9),y=348,sc=.74,open=(1.0,1.0),pup=(2.4,2.4),gaze=(3*math.sin(t*2.6),2.2),brow=.6,pain=.35,mouth=.05,pale=.08);sweat(im,t,*ps,.74,5,.9);v,p=view(im,150,240,lp(1.11,1.17,cl((t-a)/1.2)));LB(v,t,a+.02,c['halo2']-.04,'IF HE KEEPS','SEEING THINGS',None,(150,90,200))
    elif t<c['never']:
        a=c['halo2'];k=fall(t,a+.50,1,.3);im,p0,p1=inside(t,level(t),1,k,[(GRNP,-9,None,14)],[('cube',a+.34,None,10)],(1,t>a+.75));v,p=view(im,*keys(t,[(a,(150,236,1.12)),(c['never'],(154,238,1.18))]));LB(v,t,a+.02,c['never']-.04,'HALOPERIDOL','CAN JOIN LATER',None,(150,90,200));badge(v,*p(CX['calm'][0],136),'1',1,(16,150,110));badge(v,*p(CX['other'][0]+2,136),'2',ss(t,a+.5,a+.7),(150,70,190))
    elif t<c['easy']:
        a=c['never'];im=(quietf('wide',t)*.8).astype(np.uint8);v,p=view(im,150,250,1.13+.03*(t-a));q=card(v,t-a-.02,'HALOPERIDOL','ON ITS OWN',290);cross(v,t-c['alone']-.02,*q)
    elif t<c['safe']:
        a=c['easy'];im=quietf('mid',t);v,p=view(im,*keys(t,[(a,(160,232,1.24)),(c['safe'],(156,234,1.16))]));LB(v,t,a+.02,c['safe']-.04,'QUIET IS EASY','',None,GOLD)
    else:
        a=c['safe'];e=DUR-.62;u=DUR-.13
        im=hand_on(t,'rest') if t<e else hand_on(t,'trem') if t<u else hand_on(t,'clamp',cl((DUR-t)/.13));k=ss(t,e,e+.2)*1.7;v,p=view(im,150+k*math.sin(t*67),268+k*math.cos(t*59),lp(1.24,1.14,ss(t,a,DUR-.1)));LB(v,t,a+.02,c['job']-.03,'QUIET AND SAFE','',None,GRN);LB(v,t,c['job'],DUR-.30,"THAT'S THE JOB",'',None,GRN)
    if t>c['leaned'] and not c['so']<=t<c['gets'] and t<c['safe']+.0:hud(v,t,c['leaned'])
    elif c['safe']<=t<DUR-.1:hud(v,t if t<DUR-.30 else c['leaned']+.18*(1-cl((t-DUR+.30)/.18)),c['leaned'])
    return cuts(v,t,c,['sweat','shout','inj','why','last','years','leaned','cells','some','look','room','back','press','wall','like','so','gets',c['fits']+.12,'shake','risk','thia','keep','halo2','never','easy','safe'])
if __name__=='__main__':main('wrongcalm',frame,DUR,sys.argv)
