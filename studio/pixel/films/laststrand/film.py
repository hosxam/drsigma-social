from kit import *
import kit
sys.path.insert(0,'/home/claude/px/vid/laststrand')
from scen import *
C,DUR=cues('laststrand',dict(cant=('and he',0,-.08),why=('so why',0,-.08),came=('he came',0,-.08),off=('off',0,0),pel=('and his pelvis',0,-.06),broke=('broke',0,-.02),tube=('the tube',0,-.08),ur=('the urethra',0,-.06),runs=('runs through',0,-.05),ring=('when the ring',0,-.08),shift=('shifted',0,0),pull=('the tube',1,-.08),tore=('and it tore',0,-.04),not_=('but not',0,-.06),one=('one strand',0,-.06),now=('now somebody',0,-.08),quick=('just a',0,-.05),fol=('follow',0,-.08),reach=('it reaches',0,-.04),wall=('and theres',0,-.05),push=('so it',0,-.05),last=('and the last',0,-.03),snap=('snaps',0,0),two=('one damaged',0,-.06),there=('there was',0,.06),drop=('one drop',0,-.05),open=('at the opening',0,-.03),after=('after a',0,-.08),stop=('stop',1,0),nob=('no blood',0,-.08),rule=('doesnt rule',0,-.03),take=('so take',0,-.08),dye=('goes in gently',0,-.10),xr=('then an',0,-.05),esc=('if the',0,-.05),tear=('theres your',0,-.06),full=('and the full',0,-.08),go=('go in',0,-.06),small=('a small',0,-.08),thr=('through the lower',0,-.03),strt=('straight',0,-.08),needs=('he needs',0,-.06),dont=('he doesnt',0,-.08)),tail=1.05)
R_=(224,60,70);T_=(20,150,138);A_=(230,150,30);B_=(60,130,230)
FR,TU,SH,SI,S0,XR,MI,BK=[LD(n) for n in('front','turn','shift','side','side0','xray','misc','bike')]
LOOP=DUR-.70;H1=C['cant']-.02;REW=C['there']-.40
# ------------------------------------------------ instruments
def panel(v,x,y,w,h,col=(90,200,190)):
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,12);v[y:y+h,x:x+w]=(10,20,30);v[y:y+2,x:x+w]=col;v[y+h-1:y+h,x:x+w]=(30,50,62)
def hud(v,n,t,t0,flashq=9.):
    """score: how many strands still hold"""
    y=int(lp(-46,26,ss(t,t0,t0+.16)))
    if y<0:return
    bad=n<=1;c=(255,84,92) if bad else (120,232,190);panel(v,16,y,238,38,c)
    if 0<=flashq<.22 and int(flashq*28)%2==0:v[y+2:y+37,16:254]=(92,14,30)
    txt(v,(26,y+20),'STRANDS HOLDING',VT(32),(216,232,232),'lm');txt(v,(244,y+20),str(n),VT(48),c,'rm')
def gauge(v,f,t,t0,x=16,y0=26):
    y=int(lp(-46,y0,ss(t,t0,t0+.16)))
    if y<0:return
    w=238;c=(255,196,60) if f<.92 else ((255,84,92) if int(t*5)%2 else (255,150,70));panel(v,x,y,w,38,c);txt(v,(x+10,y+20),'BLADDER',VT(32),(216,232,232),'lm');bx=x+112;v[y+10:y+29,bx:x+w-10]=(30,24,20);n=int((w-122)*cl(f))
    if f>.96:v[y+5:y+34,bx:x+w-7]=(212,40,54) if int(t*5)%2 else (182,26,42);txt(v,(bx+(w-120)//2,y+20),'FULL',VT(32),(255,246,230),'mm');return
    for i in range(0,n,8):v[y+12:y+27,bx+1+i:bx+min(i+7,n)]=(255,196,60) if f<.92 else c;v[y+12:y+15,bx+1+i:bx+min(i+7,n)]=(255,240,170)
def arrow(v,x,y,ang,s=1.,c=(255,206,70)):
    a=np.array([(0,0),(-14,-11),(-14,-5),(-34,-5),(-34,5),(-14,5),(-14,11)])*s;r=math.radians(ang);q=np.round(a@np.array([[math.cos(r),math.sin(r)],[-math.sin(r),math.cos(r)]])+[x,y]).astype(np.int32);cv2.fillPoly(v,[q],c);cv2.polylines(v,[q],True,OL,2)
def ringat(v,x,y,r,t,c=(255,80,90)):
    r=int(r+1.5*math.sin(t*9));cv2.circle(v,(x,y),r+1,OL,5);cv2.circle(v,(x,y),r,c,3)
def stopsign(v,q,x=135,y=200,r=62):
    if q<0:return
    k=r*(1+1.3*(1-cl(q/.09)));P=np.array([(x+k*math.cos(math.pi/8+i*math.pi/4),y+k*math.sin(math.pi/8+i*math.pi/4)) for i in range(8)]);f=lambda s:np.round((P-[x,y])*s+[x,y]).astype(np.int32)
    cv2.fillPoly(v,[f(1)+[5,6]],(10,6,14));cv2.fillPoly(v,[f(1.05)],OL);cv2.fillPoly(v,[f(1)],(250,244,236));cv2.fillPoly(v,[f(.91)],(212,30,46));cv2.fillPoly(v,[np.array([f(.91)[i] for i in(4,5,6,7)])],(232,54,64))
    I=np.zeros((60,120,3),np.uint8);I[:]=(212,30,46);txt(I,(60,30),'STOP',VT(48),(255,250,244),'mm');m=(I.astype(int).sum(2)>420);s=k/r*1.32;put(v,I,m,x,y,s)
# ------------------------------------------------ the ring, with the front bones see-through over the tube
def ghosted(d,bgc,k=0.,hl=0.,t=0.):
    im=bgc.copy();m=d['m'];s=np.roll(np.roll(m,10,0),9,1);im[s]=(im[s]*.6).astype(np.uint8);im[m]=d['im'][m]
    if k>0:
        z=d['hid']&(DM<k);im[z]=d['org'][z]
    if hl>0:
        z=(d['opid']==2)&(~d['hid']|(DM<.75));z=(d['opid']==2);im[z]=np.clip(d['org'][z]*1.0+np.array([50,40,20])*hl,0,255).astype(np.uint8);o=(cv2.dilate(z.astype(np.uint8),np.ones((3,3)))>0)&~z;im[o]=(255,236,150) if int(t*4)%2 else (255,206,90)
    return im
def beads(im,P,t,sp=.55,n=5,r=2):
    P=np.asarray(P);
    for i in range(n):q=(t*sp+i/n)%1*(len(P)-1);j=int(q);a=P[j]*(1-q+j)+P[min(j+1,len(P)-1)]*(q-j);cv2.circle(im,(int(a[0]),int(a[1])),r+1,(90,50,6),-1);cv2.circle(im,(int(a[0]),int(a[1])),r,(255,226,96),-1)
UPAL=hx('30081a 7a1e38 b8405a e8707c ff9c98 ffc8b8 ffe6da fffaf4')
_Rf=np.array([[1,0,0],[0,math.cos(math.radians(18)),-math.sin(math.radians(18))],[0,math.sin(math.radians(18)),math.cos(math.radians(18))]])
def fpath(up,thin=1.):
    q=np.array([(0,-.016+up,-.004),(0,-.020+up*.95,-.0035),(0,-.030+up*.45,-.0025),(0,-.037,-.0015),(0,-.0425,-.0005)]);q=(q-np.array([.004,.045,-.02]))@_Rf.T;s=520/.36;return np.stack([q[:,0]*s+150,260-q[:,1]*s],1)
def uret(im,P,r,t,g=1.):
    """the tube itself, lifted out so it can be followed"""
    if g<=0:return
    P=np.asarray(P);z=im.copy();cv2.polylines(z,[np.round(P).astype(np.int32)],False,(255,226,130),int(2*r+7));tube(z,P,r,UPAL,sh=None);k=(np.abs(z.astype(int)-im).sum(2)>0)&(DM<g);im[k]=z[k]
# ------------------------------------------------ hands
def bands(im,P,r,off=0.,step=9):
    """printed depth marks along the catheter"""
    P=np.asarray(P);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=L[-1]-14-off
    while u>6:
        j=min(len(P)-2,int(np.searchsorted(L,u))-1);j=max(0,j);a=P[j]+(P[j+1]-P[j])*((u-L[j])/max(1e-6,L[j+1]-L[j]));d=P[j+1]-P[j];d=d/(np.linalg.norm(d)+1e-9);n=np.array([-d[1],d[0]])*r*.78;cv2.line(im,tuple(int(k) for k in np.round(a-n)),tuple(int(k) for k in np.round(a+n)),(120,58,14),1);u-=step
def yport(im,P,r=4.5):
    """the drainage end: funnel, side arm and valve"""
    a=np.asarray(P[0],float);d=np.asarray(P[0])-np.asarray(P[3]);d/=np.linalg.norm(d);n=np.array([-d[1],d[0]]);tube(im,[a+d*4-n*2,a+d*16-n*15,a+d*30-n*24],r*.8,AMB,sh=(6,7));q=a+d*31-n*25;cv2.circle(im,(int(q[0]),int(q[1])),8,OL,-1);cv2.circle(im,(int(q[0]),int(q[1])),6,(40,110,220),-1);cv2.circle(im,(int(q[0])-2,int(q[1])-2),2,(170,210,255),-1)
    b=np.stack([a-n*r,a+n*r,a+d*34+n*r*2.1,a+d*34-n*r*2.1]);cv2.fillPoly(im,[np.round(b).astype(np.int32)],(224,140,44));cv2.polylines(im,[np.round(b).astype(np.int32)],True,OL,2);cv2.line(im,tuple(int(k) for k in a-n*1.5),tuple(int(k) for k in a+d*32-n*4),(255,216,132),2)
def spl(P,n=90,s=5.):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);q=np.stack([np.interp(u,L,P[:,k]) for k in(0,1)],1);return cv2.GaussianBlur(q,(1,0),s,borderType=cv2.BORDER_REPLICATE) if 0 else np.stack([np.convolve(np.pad(q[:,k],8,mode='edge'),np.hanning(19)[1:-1]/np.hanning(19)[1:-1].sum(),'valid') for k in(0,1)],1)
def cath(im,x,y,wob=0.):
    """runs from its funnel, behind the forearm, between thumb and fingers, away to the left"""
    P=spl([(196,466),(250,440),(280,390),(262,318),(x+52,y-24),(x+6,y-70),(x-34,y-84),(x-90,y-84+wob),(x-170,y-66-wob),(x-300,y-30)]);tube(im,P,4.5);bands(im,P,4.5,(x*1.)%46,46);yport(im,P);return P
def front_fingers(im,x,y,P):
    """the catheter crosses the palm, then the fingertips close over it"""
    q=P[(P[:,0]<x+4)&(np.arange(len(P))>len(P)*.45)];tube(im,q,4.5,sh=(2,3));j=len(P)-len(q);tube(im,P[max(0,j-5):j+6],4.5,sh=None,ol=False);bands(im,q,4.5,(x*1.)%46,46);d=MI['j_pinch'];h,w=d['m'].shape;yy,xx=np.mgrid[0:h,0:w];m=d['m']&(yy<66)&(xx<128)
    paste(im,dict(im=d['im'],m=m),x,y,1.06,0,None)
def hands(t):
    """t=0: the catheter is on its way. .40: another hand has the wrist."""
    im=DRAPE.copy();q=t-.40;adv=lp(0,1,cl((t+.75)/1.15)) if q<0 else 1.
    x=lp(262,178,adv);y=lp(262,240,adv);jx,jy=0,0
    if q>0:e=math.exp(-q*6);jx=7*e*math.sin(q*46)+1.2*math.sin(t*3);jy=5*e*math.cos(q*40)+1.*math.sin(t*2.3);x+=14*(1-math.exp(-q*9));y+=8*(1-math.exp(-q*9))
    x+=jx;y+=jy;P=cath(im,x,y,4*math.sin(t*7));paste(im,MI['j_pinch'],x,y,1.06);front_fingers(im,x,y,P)
    if t>.12:
        u=cl((t-.12)/.28);u=u*u;gx=lp(-170,38,u)+jx+(12*(1-math.exp(-max(0,q)*9)) if q>0 else 0);gy=lp(330,282,u)+jy;i=0 if t<.34 else min(3,int((t-.34)/.035));paste(im,MI['grab'][i],gx+18,gy+32,1.0,24,flip=True)
    return im,(x,y)
# ------------------------------------------------ side view: belly wall, bladder, ring
def wall():
    im=_deepside.copy();return im
_deepside=ramp(np.clip(.30+.09*N3+.05*N2+.40*np.exp(-(((X_-170)/120)**2+((Y_-250)/180)**2)),0,.99),hx('0c0820 160e34 24184a 362460 4a3476 604a8c'),.9)
def slab():
    """a cut block of lower belly wall: skin, fat, muscle, in front of the bladder"""
    xo=8+7*np.sin((Y_-60)/110.);d=X_-xo;y0,y1=52+3*np.sin(X_/5.),318+3*np.sin(X_/6.+1);k=(d>0)&(d<52)&(Y_>y0)&(Y_<y1)
    sk,_,_=cells(H,W,7,5,hx('7a3a26 a85c3c cc8056 e8a878 fad0a0 ffe8c8'),(90,40,28),7);ft,_,_=cells(H,W,15,12,hx('8a5a16 b8862a dcae44 f0cc68 fbe498 fff6cc'),(110,60,16),8);q=(X_+2*N2)/7.;b=np.abs(((q%1)-.5)*2);mu=ramp(np.clip(.70-.5*b**2.3+.10*np.sin(Y_*.8)+.05*N1,0,.99),hx('300612 5c0e1e 8a1c2a b23438 d4564c ee8468'),.8)
    a=np.zeros((H,W,3),np.uint8);e=d+1.5*N2
    for lo,hi,tx in((-9,9,sk),(9,30,ft),(30,60,mu)):z=k&(e>=lo)&(e<hi);a[z]=tx[z]
    for lo in(9,30):z=k&(np.abs(e-lo)<.9);a[z]=(60,24,26)
    a[k&(d<2)]=(255,226,190);return dict(im=a,m=k)
SLAB=slab()
def side(t,i,wallk=0.,hl=0.):
    d=SI[i];im=_deepside.copy();motes(im,t,(150,130,220),20)
    if wallk>0:q=paste(im,dict(im=SLAB['im'],m=SLAB['m']),150-70*(1-wallk),260,1.,0,(6,8))
    im=ghosted(d,im,0,hl,t);return im,d
SPA,SPB=(-30,118),(112,206)
def spt(im,k,flow=0.,t=0.):
    a=np.array(SPA,float);b=np.array(SPB,float);e=a+(b-a)*k;P=np.stack([np.linspace(a[0],e[0],20),np.linspace(a[1],e[1],20)],1);tube(im,P,5,CLR,sh=(4,6),tip=True)
    if flow>0:beads(im,P[::-1],t,1.3,7,2)
# ------------------------------------------------ radiograph
def _xr():
    B=XR['B'].copy();md=cv2.medianBlur(B,5);
    for _ in range(4):md=cv2.medianBlur(md,5)
    from scipy.ndimage import median_filter as mf;sub=B[510:660,130:280];m3=mf(sub,41);sub=np.where(np.abs(sub-m3)>.012,m3,sub);B=np.clip(B,0,None);B[510:660,130:280]=sub;B=cv2.resize(np.clip(B,0,1),(W,H),interpolation=cv2.INTER_AREA);L=cv2.resize(XR['L'],(W,H),interpolation=cv2.INTER_AREA);ed=np.abs(cv2.Laplacian(B.astype(np.float32),cv2.CV_32F,ksize=3))
    soft=.17*np.exp(-(((X_-150)/150)**4+((Y_-230)/190)**4));v=soft+.80*np.clip(B/.062,0,1)**.62+2.2*np.clip(ed,0,.05)+.9*np.clip(L,0,.1)+.020*N1+.02*N2;im=ramp(np.clip(v,0,.99),hx('02060c 08141e 10242f 1c3a48 2e5666 4a7a8a 74a2ae a6cad0 d8ecec fbffff'),.9)
    fb=float(XR['py'][-1])+20;k=(Y_>fb)|(Y_<58)|(X_<16)|(X_>W-16);im[k]=(2,4,8);e=(np.abs(Y_-fb)<1)&(X_>=16)&(X_<=W-16);im[e]=(90,130,140);return im,fb
XIM,XFB=_xr();XP=np.stack([XR['px'],XR['py']],1)[::-1];XT=XP[26].copy();XP[0]=(XP[0][0],XFB)
def dyeim(im,t):
    n=len(XP);k=cl((t-C['dye']-.25)/1.1);e=int(k*32);P=XP[:max(2,e)];lk=cl((t-C['esc']-.05)/1.15);WHT=(250,255,255)
    if k>0:cv2.polylines(im,[np.round(P).astype(np.int32)],False,(120,170,180),6);cv2.polylines(im,[np.round(P).astype(np.int32)],False,WHT,4)
    if t>C['esc']-.3:                               # a thread gets past, the rest leaks
        u=cl((t-C['esc']+.3)/.5);Q=XP[26:26+max(2,int(26*u))];cv2.polylines(im,[np.round(Q-[2,0]).astype(np.int32)],False,WHT,2)
    if lk>0:
        f=0;x,y=XT;dd=np.hypot((X_-x-7*lk)/1.45,(Y_-y+4*lk)/.8)+3.2*N2+1.6*N1+3*np.sin(np.arctan2(Y_-y,X_-x)*5+1);R=17*lk;z=(dd<R)&(Y_<XFB-2);im[z]=ramp(np.clip(.98-.5*np.clip(dd/R,0,1)**3+.05*N1,0,.99),hx('74a2ae a6cad0 d8ecec fbffff'),.8)[z]
def dsyr(im,x,y,p):
    """a syringe of dye lying outside the film, its nozzle to the right"""
    x,y=int(x),int(y);I=Image.fromarray(im);d=ImageDraw.Draw(I);o=(150,190,200);d.rectangle((x-8,y-2,x,y+2),fill=(190,216,222));d.rectangle((x-70,y-10,x-8,y+10),fill=(24,44,54),outline=o);e=int(x-66+44*p);d.rectangle((e,y-7,x-10,y+7),fill=(244,255,255));d.rectangle((e-5,y-8,e,y+8),fill=(90,120,130));d.rectangle((e-46,y-2,e-5,y+2),fill=(150,180,190));d.rectangle((e-50,y-9,e-46,y+9),fill=(190,216,222))
    for i in range(1,6):d.line((x-8-i*10,y-10,x-8-i*10,y-5),fill=o)
    im[:]=np.array(I)
def rough(im,t):
    y=int((t*170)%(H+60))-30
    if 0<=y<H-2:im[y:y+2,16:W-16]=np.clip(im[y:y+2,16:W-16].astype(int)+26,0,255)
# ------------------------------------------------ the torn tube
def torn(im,t,n,gap=64.,bow=0.,al=True,lit=0.):
    """n strands still hold; the first is the last to go"""
    h=gap/2+13
    for i,x in enumerate(SX):
        sx=150+x
        if i<n:strand(im,sx,TC-h,sx,TC+h,13 if i==0 else 9,bow if i==0 else 0,t,i)
        else:stump(im,sx,TC-gap/2-1,-1,5,t+i,15,i);stump(im,sx,TC+gap/2+3,1,5,t+i*2,15,i+1)
    if lit:
        for j in range(3):
            q=(t*1.1+j/3)%1;x=150+SX[0]+bow*math.sin(math.pi*q);y=TC-h+2*h*q;cv2.line(im,(int(x-3),int(y)),(int(x+3),int(y)),(255,250,214),2)
def glints(v,x,y,t):
    for j in range(4):
        q=(t*.9+j*.27)%1
        if q<.35:s=int(6*math.sin(math.pi*q/.35));a=j*1.7;X,Y=int(x+20*math.cos(a)),int(y+26*math.sin(a));v[max(0,Y-s):Y+s+1,X]=(255,250,210);v[Y,max(0,X-s):X+s+1]=(255,250,210)
def nstr(t):
    n=6
    for i in range(5):
        if t>C['tore']+.06+i*.085:n-=1
    return n
def tearing(t):
    if t<C['tore']:
        u=ss(t,C['pull'],C['tore']-.05);im=MI['pull'][min(7,int(u*7.99))].copy();return im,0.,6
    u=cl((t-C['tore'])/.48);i=min(9,int(u*9.99));im=MI['tear'][i].copy();return im,64*((i+1)/10)**.8,nstr(t)
def whatif(v,t):
    """blue frame: this is the version we do not want"""
    c=(110,190,255);k=np.zeros((VH,VW),bool);k[4:7,4:-4]=k[-7:-4,4:-4]=1;k[4:-4,4:7]=k[4:-4,-7:-4]=1;yy,xx=np.mgrid[0:VH,0:VW];k&=((xx+yy+int(t*30))%16<10);v[k]=c;s=(yy%3==0);v[s]=(v[s]*np.array([.80,.88,.98])).astype(np.uint8);return v
def wif(t):
    """the imagined push"""
    f,re,w,pu,la,sn,tw=[C[k] for k in('fol','reach','wall','push','last','snap','two')]
    tk=[(f-.1,(150,530)),(re,(150,372)),(re+.48,(150,300)),(w,(152,290)),(w+.45,(176,262)),(w+.95,(170,238)),(pu,(148,262)),(la,(122,258)),(sn,(114,248)),(sn+.18,(106,214)),(tw,(112,204)),(REW,(112,200))]
    x,y=keys(t,tk);y+=1.2*math.sin(t*9);q=t-sn
    if q<0:im=MI['tear'][9].copy();gap=64.
    else:i=min(6,int(cl(q/.32)*6.99));im=MI['snap'][i].copy();gap=64+46*(i+1)/7
    rbcs(im,t,16,gap,2);bow=-max(0,(150+SX[0]+16)-(x-0))*1.0 if t>pu else 0.
    cp=bez([(150,560),(150,430),(150,345),(lp(150,x,.25),max(y+36,300)),(x,y)],40)
    if q<0:torn(im,t,1,gap,bow)
    else:
        lat=13*cl(q/.32);sx=150+SX[0]
        for i,xx in enumerate(SX):stump(im,150+xx+lat,TC-gap/2-1,-1,8 if i==0 else 5,t*(1+(i==0))+i,26 if i==0 else 15,i);stump(im,150+xx-lat,TC+gap/2+3,1,8 if i==0 else 5,t*(1+(i==0))+i*2,26 if i==0 else 15,i+1)
    tube(im,cp,10,sh=(5,5) if t>w else None,tip=True)
    if 0<=q<.4:
        for j in range(9):a=j*.7;r=12+70*q;cv2.line(im,(int(108+r*math.cos(a)),int(TC+r*math.sin(a))),(int(108+(r+9)*math.cos(a)),int(TC+(r+9)*math.sin(a))),(255,240,180),2)
    return im,(x,y)
# ------------------------------------------------ blood on a white cloth
def clothscene(t,drop=True):
    im=DRAPE.copy();gauze(im,46,120,254,336);q=t-C['drop']-.16;x,y=150,226
    if drop:
        if -.34<q<0:yy=lp(70,y,((q+.34)/.34)**2);pts=np.array([(x+7*math.cos(a)*(1 if math.sin(a)>-.2 else .62),yy+8*math.sin(a)-(5 if math.sin(a)<-.8 else 0)) for a in np.linspace(0,2*math.pi,24)]);cv2.fillPoly(im,[np.round(pts).astype(np.int32)],(60,4,14));cv2.fillPoly(im,[np.round((pts-[x,yy])*.8+[x,yy]).astype(np.int32)],(204,24,42));im[int(yy)-3:int(yy),x-3:x-1]=(255,190,180)
        if q>=0:
            R=9+10*(1-math.exp(-q*2.2));d=np.hypot(X_-x,(Y_-y)*1.05)+1.2*N2;k=d<R;im[k]=ramp(np.clip(.72-.36*(d/R)**3+.05*N1-.05*((X_%4==0)|(Y_%4==0)),0,.99),hx('5a0612 860e1e b01c2c d8343e f0605c'),.8)[k];z=(d>=R)&(d<R+3)&(DM<.45);im[z]=(232,150,150)
            if q<.25:
                for j in range(7):a=j*.9+.3;r=10+90*q;cv2.circle(im,(int(x+r*math.cos(a)),int(y+r*math.sin(a)*.8)),1,(176,20,36),-1)
    return im
LENS=None
def lens(v,x,y,r,t):
    im=MI['tear'][9].copy();rbcs(im,t,16,64);torn(im,t,1,64,lit=1);s,_=view(im,140,TC,1.3);yy,xx=np.mgrid[0:VH,0:VW];d=np.hypot(xx-x,yy-y);sh=np.roll(s,(int(y-VH/2),int(x-VW/2)),(0,1));k=d<r;v[(np.hypot(xx-x-6,yy-y-8)<r+5)]=(v[(np.hypot(xx-x-6,yy-y-8)<r+5)]*.6).astype(np.uint8);v[d<r+6]=OL;v[d<r+5]=(196,206,220);v[(d<r+5)&(xx+yy<x+y)]=(238,244,250);v[d<r+1]=OL;v[k]=sh[k]
# ------------------------------------------------ lower belly, everything else under the sheet
def belly(t):
    im=MI['belly'].copy();q=t-C['small'];ins=ss(t,C['small']+.45,C['thr']+.75);x,y=152,214;L=lp(120,46,ins);a=np.array([x,y],float);u=np.array([.62,-.785]);jig=1.2*math.sin(t*8)
    app=ss(t,C['small']-.05,C['small']+.40);a0=a+u*lp(170,0,app);P=np.stack([np.linspace(a0[0]+u[0]*170,a0[0],20)+jig*np.linspace(1,0,20),np.linspace(a0[1]+u[1]*170,a0[1],20)],1);
    if app>.98:
        d=np.hypot(X_-x,(Y_-y)*1.6);z=(d<16)&(DM<np.clip(1-d/18,0,1));mixc(im,z,(120,50,40),.45);cv2.ellipse(im,(x,y),(8,4),0,0,360,(70,22,24),-1)
    tube(im,P,5.5,CLR,sh=(9,12),tip=app<.98)
    h=a0+u*lp(86,42,ins);paste(im,MI['j_pinch'] if 0 else HTEA,h[0]+38+jig,h[1]+75,1.0,0,(14,16));return im,(x,y)
def _ht():
    d=MI['j_pinch'];g=(d['im'].astype(float)@np.array([.3,.59,.11]))/255.;k=d['m']&(g>.13);pal=hx('04242c 083e46 0e5c60 188080 2ca49c 56c4b4 90dece c4f2e4 effffa ffffff');h,w=k.shape;yy,xx=np.mgrid[0:h,0:w];o=d['im'].copy();z=k&(d['im'][...,2].astype(int)-d['im'][...,1]>14);b=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w];o[z]=pal[np.clip((g*1.02*len(pal)+b*.75).astype(int),0,9)][z];return dict(im=o,m=d['m'])
HTEA=_ht()
# ================================================================ film
def frame(t):
    v=_frame(t);return cuts(v,t,C,[H1,'why','came','pel','tube','ring','pull','now','fol','there','after','nob','take','full','small','strt','dont',LOOP])
def _frame(t):
    if t>=LOOP:
        im,_=hands(t-DUR);v,p=view(im,*keys(t,[(LOOP,(158,214,1.24)),(DUR,(150,222,1.16))]));return v
    if t<H1:
        im,(x,y)=hands(t);s=shake(t-.40,8);k=keys(t,[(0,(150,222,1.16)),(.40,(150,230,1.20)),(H1,(146,236,1.34))]);v,p=view(im,k[0]+s[0],k[1]+s[1],k[2]);
        q=t-.40
        if 0<=q<.3:
            cx,cy=p(150,300)
            for j in range(10):a=j*.63;r=44+190*q;cv2.line(v,(int(cx+r*math.cos(a)),int(cy+r*math.sin(a))),(int(cx+(r+14)*math.cos(a)),int(cy+(r+14)*math.sin(a))),(255,244,200),2)
        LB(v,t,.10,H1-.04,'HIS BLADDER','IS FULL',None,A_,376);return v
    if t<C['why']:
        i=1 if math.sin((t-H1)*7)<.3 else 0;im,d=side(t,i);v,p=view(im,*keys(t,[(H1,(150,250,1.12)),(C['why'],(140,270,1.42))]));gauge(v,1.,t,H1-.1);LB(v,t,H1+.05,C['why']-.04,"HE CAN'T PASS",'A DROP',p(*d['tear']),R_,376);return v
    if t<C['came']:
        im,(x,y)=hands(t+2);v,p=view(im,*keys(t,[(C['why'],(150,240,1.25)),(C['came'],(140,268,1.62))]));LB(v,t,C['why']+.05,C['came']-.05,'SO WHY STOP','THE CATHETER?',None,A_,376);return v
    if t<C['pel']:
        im=ROAD.copy();h=C['off']+.20;q=t-h;u=cl((t-C['came'])/(h-C['came']))
        if q<0:i=min(9,int(u*9.99));x=lp(256,166,u);d=BK['fall'][i]
        else:
            x=166-12*(1-math.exp(-q*3.2));i=10+int(q*18);d=BK['fall'][min(13,i)] if q<.22 else BK['spin'][int(t*16*math.exp(-q*.5))%4]
        e=np.hypot((X_-x)/120,(Y_-398)/17)<1;im[e]=(im[e]*.45).astype(np.uint8);rf=np.zeros_like(im);mm=put(rf,d['im'][::-1].copy(),d['m'][::-1].copy(),x,464,.86);z=mm&(DM<.30)&(Y_>404);im[z]=(rf[z]*.55+im[z]*.45).astype(np.uint8);paste(im,d,x,330,.86,0,None)
        if q>0:                                          # the helmet rolls to rest
            r=1-math.exp(-q*2.6);hx_=lp(150,248,r);hy=444-26*abs(math.sin(min(q,.5)*9))*math.exp(-q*5);e=np.hypot((X_-hx_)/22,(Y_-462)/6)<1;im[e]=(im[e]*.5).astype(np.uint8);paste(im,BK['hel'][int(r*11)%8],hx_,hy,.42,0,None)
            rg=np.random.default_rng(3)
            for j in range(26):
                a=rg.uniform(-2.9,-.25);s=rg.uniform(40,170);X=x-20+s*math.cos(a)*q;Y=404+s*math.sin(a)*q+190*q*q
                if q<.75 and Y<440:im[int(Y):int(Y)+2,int(X)%W:int(X)%W+2]=(190,206,240)
        rain(im,t);s=shake(q,6);k=keys(t,[(C['came'],(150,250,1.12)),(h,(150,280,1.12)),(C['pel'],(156,320,1.20))]);v,p=view(im,k[0]+s[0],k[1]+s[1],k[2]);LB(v,t,C['came']+.05,C['pel']-.04,'HE CAME OFF','HIS MOTORBIKE',None,A_,48);return v
    if t<C['tube']:
        q=t-C['broke'];i=0 if q<0 else (3 if q<.07 else 2 if q<.14 else 1);d=FR[i];im=ghosted(d,DEEP,0,0,t);motes(im,t)
        if q>0:
            r=np.random.default_rng(4)
            for (cx,cy) in d['crk'][:1]+d['crk'][2:]:
                for j in range(10):a=r.uniform(0,6.28);s=r.uniform(20,90);X,Y=cx+s*math.cos(a)*min(q,.5),cy+s*math.sin(a)*min(q,.5)+40*q*q;im[int(Y):int(Y)+2,int(X):int(X)+2]=(250,240,210)
        s=shake(q,10);k=keys(t,[(C['pel'],(150,220,1.12)),(C['broke'],(150,262,1.2)),(C['tube'],(124,312,1.6))]);v,p=view(im,k[0]+s[0],k[1]+s[1],k[2]);flash(v,q if q>=0 else -1)
        if 0<=q:
            for c in d['crk'][:1]:x,y=p(*c);ringat(v,x,y,lp(60,24,cl(q/.2)),t)
        LB(v,t,C['pel']+.05,C['tube']-.04,'HIS PELVIS','BROKE',None,R_,376);return v
    if t<C['ur']-.02:
        u=ss(t,C['tube'],C['ur']);d=TU[min(17,int(u*17.99))];im=ghosted(d,DEEP,0,0,t);motes(im,t);v,p=view(im,*keys(t,[(C['tube'],(150,250,1.12)),(C['ur'],(150,262,1.24))]));LB(v,t,C['tube']+.05,C['ur']-.05,'THE TUBE THAT','DRAINS IT',None,A_,376);return v
    if t<C['ring']:
        u=ss(t,C['ur'],C['runs']+.4);d=S0[min(7,int(u*7.99))];im=_deepside.copy();motes(im,t,(150,130,220),20);im=ghosted(d,im,0,.8,t);beads(im,d['path'],t,.9,5,1);v,p=view(im,*keys(t,[(C['ur']-.02,(140,290,1.2)),(C['runs'],(150,290,1.22)),(C['ring'],(150,296,1.30))]))
        LB(v,t,C['ur']+.02,C['runs']-.03,'THE URETHRA','',p(*d['path'][19]),R_,48);LB(v,t,C['runs']+.03,C['ring']-.04,'RUNS THROUGH','THE BONE RING',None,T_,48);return v
    if t<C['pull']:
        q=t-C['shift'];j=0 if q<0 else min(6,int(cl(q/.16)*6.99));j=5 if q>.24 else j;d=SH[j];im=ghosted(d,DEEP,0,0,t);motes(im,t);s=shake(q,9);k=keys(t,[(C['ring'],(150,250,1.12)),(C['pull'],(150,260,1.24))]);v,p=view(im,k[0]+s[0],k[1]+s[1],k[2])
        if q>0:x,y=p(250,170);arrow(v,x-8,y-6*math.sin(t*10),-62,1.3);x,y=p(*d['crk'][0]);ringat(v,x,y,26,t)
        LB(v,t,C['ring']+.04,C['pull']-.02,'THE RING','SHIFTS',None,R_,376);return v
    if t<C['now']:
        im,gap,n=tearing(t)
        if gap>0:rbcs(im,t,int(16*cl((t-C['tore'])/.4)),gap);torn(im,t,n,gap,lit=1 if t>C['one'] else 0)
        q=t-C['tore'];s=shake(q,8) if q<.6 else (0,0);k=keys(t,[(C['pull'],(150,262,1.12)),(C['tore'],(150,262,1.3)),(C['not_'],(150,262,1.45)),(C['one'],(140,262,1.6)),(C['now'],(118,262,2.2))]);v,p=view(im,k[0]+s[0],k[1]+s[1],k[2])
        if q<0:
            x,y=p(150,180);arrow(v,x,y-26-5*math.sin(t*12),-90,1.);x,y=p(150,344);arrow(v,x,y+26+5*math.sin(t*12),90,1.)
        hud(v,n,t,C['pull']+.2,(t-C['tore']-.06)%.085 if n<6 and q<.55 else 9)
        LB(v,t,C['pull']+.05,C['tore']-.03,'THE TUBE','IS PULLED',None,A_,376);LB(v,t,C['tore']+.02,C['not_']-.03,'IT TEARS','',None,R_,376);LB(v,t,C['not_']+.04,C['one']-.03,'BUT NOT','COMPLETELY',None,A_,376);LB(v,t,C['one']+.04,C['now']-.05,'ONE STRAND','STILL HOLDS',p(150+SX[0],TC+8),T_,376)
        if t>C['one']+.2:glints(v,*p(150+SX[0],TC),t)
        return v
    if t<C['fol']:
        im=DRAPE.copy();tray(im,18,96,282,300);q=t-C['now'];u=ss(t,C['now']+.55,C['fol']);dy=-46*u;gauze(im,186,112,266,190);px,py=112,156+dy;hy=ss(t,C['now']+.05,C['now']+.5);P=spl([(70,272),(130,286),(230,268),(246,216),(190,176+dy*.4),(px+30,py+8),(px-6,py),(px-46,py+14),(px-74,py+52)]);tube(im,P,4.5,tip=True);yport(im,P);hx_,hY=lp(330,px+36,hy),lp(360,py+88,hy)
        paste(im,MI['j_pinch'],hx_,hY,1.06)
        if hy>.97:front_fingers(im,hx_,hY,P)
        v,p=view(im,*keys(t,[(C['now'],(150,230,1.12)),(C['fol'],(140,216,1.28))]))
        q=t-C['quick']
        if q>0:b=card(v,q,'JUST A QUICK','CATHETER?',300);cross(v,t-C['fol']+.42,*b)
        return v
    if t<C['there']+.02:
        if t>REW:tt=lp(C['two'],C['fol']+.75,cl((t-REW)/(C['there']-REW)))
        else:tt=t
        im,(x,y)=wif(tt);sn=C['snap'];q=t-sn;s=shake(q,11) if q<.8 else (0,0);k=keys(tt,[(C['fol'],(150,400,1.5)),(C['reach'],(150,350,1.6)),(C['reach']+.5,(150,292,1.75)),(C['wall']+.6,(152,262,1.75)),(C['push'],(138,262,1.8)),(C['last'],(126,258,2.05)),(sn,(122,256,2.15)),(C['two'],(150,262,1.2)),(REW,(150,262,1.12))]);v,p=view(im,k[0]+s[0],k[1]+s[1],k[2]);v=whatif(v,t);n=1 if tt<sn else 0
        if t<REW:flash(v,q if q>=0 else -1)
        hud(v,n,t,C['fol']-.3,q if q>0 else 9)
        if t>REW:
            for i in(0,1):arrow(v,112+i*34,250,180,1.3,(150,220,255))
        LB(v,t,C['fol']+.05,C['reach']-.03,'WHAT IF?','FOLLOW THE TIP',None,B_,376);LB(v,t,C['reach']+.03,C['wall']-.03,'IT REACHES','THE TEAR',None,A_,376);LB(v,t,C['wall']+.03,C['push']-.03,'NO WALL LEFT','TO GUIDE IT',None,R_,376);LB(v,t,C['push']+.03,C['last']-.02,'SO IT PUSHES','',None,A_,376);LB(v,t,C['last']+.02,C['two']-.03,'THE LAST','STRAND SNAPS',None,R_,376);LB(v,t,C['two']+.03,REW-.02,'ONE DAMAGED TUBE','TWO LOOSE ENDS',None,R_,376);return v
    if t<C['after']:
        im=clothscene(t);v,p=view(im,*keys(t,[(C['there'],(150,220,1.12)),(C['drop']+.2,(150,226,1.3)),(C['after'],(150,232,1.9))]));LB(v,t,C['there']+.06,C['drop']-.02,'THERE WAS','A WARNING',None,A_,376);LB(v,t,C['drop']+.05,C['open']-.02,'ONE DROP','OF BLOOD',p(150,240),R_,376);LB(v,t,C['open']+.03,C['after']-.04,'AT THE OPENING','',None,R_,376);return v
    if t<C['nob']:
        d=FR[6];im=ghosted(d,DEEP,0,0,t);motes(im,t);q=t-C['stop']+.02;s=shake(q,9);k=keys(t,[(C['after'],(150,276,1.16)),(C['nob'],(140,292,1.32))]);v,p=view(im,k[0]+s[0],k[1]+s[1],k[2])
        if q<0:x,y=p(*d['crk'][0]);ringat(v,x,y,30,t)
        v2=v;B=np.zeros((VH,VW),bool)
        bx=lambda:None;panel(v,190,60,64,64,(255,84,92));cv2.circle(v,(222,100),13,(120,8,22),-1);cv2.fillPoly(v,[np.array([(222,70),(210,96),(234,96)],np.int32)],(120,8,22));cv2.circle(v,(222,100),11,(212,28,46),-1);cv2.fillPoly(v,[np.array([(222,75),(212,96),(232,96)],np.int32)],(212,28,46));v[94:100,215:218]=(255,180,170)
        stopsign(v,q,130,206);LB(v,t,C['after']+.05,C['stop']-.02,'BLOOD + A BROKEN','PELVIS SAYS',None,R_,376);LB(v,t,C['stop'],C['nob']-.04,'NO CATHETER','',None,R_,376);return v
    if t<C['take']:
        im=clothscene(t,False);v,p=view(im,*keys(t,[(C['nob'],(150,228,1.2)),(C['take'],(150,228,1.32))]));q=ss(t,C['rule']-.1,C['rule']+.25)
        if q>0:lens(v,int(lp(330,142,q)+4*math.sin(t*3)),int(lp(120,196,q)+3*math.cos(t*2.6)),74,t)
        LB(v,t,C['nob']+.04,C['rule']-.03,'NO BLOOD?','',None,A_,376);LB(v,t,C['rule']+.03,C['take']-.04,'THE TEAR CAN','STILL BE THERE',None,R_,376);return v
    if t<C['full']:
        im=XIM.copy();q=t-C['take'];rv=int(lp(40,H,cl((q-.12)/.55)))
        dyeim(im,t);rough(im,t)
        if rv<H-2:im[rv:]=(3,8,12);im[rv:rv+3]=(170,240,240)
        a=t>C['dye']-.1 and t<C['xr']
        if t>C['dye']-.12:                              # dye runs in from under the film edge
            x0,y0=XP[0];hh=ss(t,C['dye']-.12,C['dye']+.12)*(1-ss(t,C['xr'],C['xr']+.2));Y=lp(560,int(XFB)+56,hh);P=bez([(x0-24,Y),(x0-12,Y),(x0,Y),(x0,XFB+4)],24)
            if hh>.05:tube(im,P,2.6,CLR,sh=None);dsyr(im,x0-24,Y,cl((t-C['dye']-.2)/1.2))
        k=keys(t,[(C['take'],(150,240,1.12)),(C['dye'],(150,300,1.2)),(C['xr'],(150,320,1.45)),(C['esc'],(152,318,1.6)),(C['tear'],(156,318,2.0)),(C['full'],(156,318,2.15))]);v,p=view(im,*k)
        flash(v,t-C['xr']-.3 if t>C['xr']+.3 else -1);flash(v,q-.05 if q>.05 else -1)
        if t>C['tear']-.02:x,y=p(XT[0]+8,XT[1]-2);ringat(v,x,y,int(lp(100,56,cl((t-C['tear'])/.2))),t)
        LB(v,t,C['take']+.05,C['dye']-.06,'TAKE A PICTURE','FIRST',None,T_,48);LB(v,t,C['dye']+.0,C['xr']-.04,'DYE GOES IN','FROM BELOW',None,T_,48);LB(v,t,C['xr']+.03,C['esc']-.02,'THEN AN X-RAY','',None,T_,48);LB(v,t,C['esc']+.03,C['tear']-.03,'IF THE DYE','ESCAPES',None,A_,48);LB(v,t,C['tear']+.03,C['full']-.04,"THERE'S",'YOUR TEAR',None,R_,48);return v
    if t<C['small']:
        i=1 if math.sin(t*7)<.3 else 0;w=ss(t,C['go']-.05,C['go']+.3);im,d=side(t,i,w);v,p=view(im,*keys(t,[(C['full'],(150,250,1.14)),(C['go'],(140,240,1.2)),(C['small'],(120,206,1.34))]));gauge(v,1.,t,C['full']-.1)
        if t>C['go']:q=math.sin(t*9)*6;x,y=p(66,166);arrow(v,x+q*.85,y+q*.55,32,1.5)
        LB(v,t,C['full']+.05,C['go']-.04,'AND THE','FULL BLADDER?',p(*d['bl']),A_,376);LB(v,t,C['go']+.03,C['small']-.04,'GO IN','FROM ABOVE',None,T_,376);return v
    if t<C['strt']:
        im,(x,y)=belly(t);v,p=view(im,*keys(t,[(C['small'],(150,220,1.12)),(C['strt'],(152,214,1.5))]));LB(v,t,C['small']+.05,C['thr']-.03,'A SMALL TUBE','',None,T_,376);LB(v,t,C['thr']+.03,C['strt']-.04,'THROUGH THE','LOWER BELLY',p(x,y+6),T_,376);return v
    if t<C['dont']:
        k=ss(t,C['strt']+.02,C['strt']+.42);u=ss(t,C['needs']-.05,C['dont']-.10);i=1+min(8,int(u*8.99));im,d=side(t,1 if u==0 else i,1.);z=im.copy()
        b=(d['pid']==1)&d['m'];spt(im,k,u,t)
        ib=b&(DM<.55)&(X_>62);im[ib]=z[ib]                # the part inside the bladder is seen through its wall
        v,p=view(im,*keys(t,[(C['strt'],(110,200,1.5)),(C['needs'],(118,214,1.4)),(C['dont'],(140,250,1.16))]));gauge(v,lp(1.,.22,u),t,C['strt']-.3);LB(v,t,C['strt']+.04,C['needs']-.03,'STRAIGHT IN','',None,T_,376);LB(v,t,C['needs']+.03,C['dont']-.04,'HE NEEDS','DRAINING',None,A_,376);return v
    im=MI['tear'][9].copy();rbcs(im,t,16,64);torn(im,t,1,64,lit=1);v,p=view(im,*keys(t,[(C['dont'],(150,262,1.2)),(LOOP,(116,262,2.0))]));hud(v,1,t,C['dont']-.1);glints(v,*p(150+SX[0],TC),t);LB(v,t,C['dont']+.05,LOOP-.05,"DON'T BREAK",'THE LAST STRAND',p(150+SX[0],TC+8),T_,376);return v
if __name__=='__main__':main('laststrand',frame,DUR,sys.argv)
