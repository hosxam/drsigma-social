import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
_X,_Y=X_,Y_
AD='/home/claude/px/vid/rhesus/assets_local/';_l=lambda n:pickle.load(open(AD+n+'.pkl','rb'))
CE=_l('cells');BG=_l('bg');BB=_l('baby');WO=_l('womb')
C,DUR=cues('rhesus',dict(why=('so why is',0,-.06),back=('go back',0,-.08),her=('her blood is',0,-.08),neg=('negative',0,-.05),his=('her babies is',0,-.08),pos=('positive',0,-.05),born=('and as',0,-.08),few=('a few of',0,-.05),slip=('slip into',0,-.05),never=('her body has',0,-.08),so=('so it does',0,-.08),stranger=('stranger',0,-.08),learn=('it learns',0,-.08),face=('face',0,-.05),bythen=('by then',0,-.08),out=('already out',0,-.05),but=('but the body',0,-.08),forget=('doesnt forget',0,-.05),second=('now a',0,-.08),again=('positive again',0,-.05),army=('this time the',0,-.08),ready=('ready',0,-.08),cross_=('the antibodies',0,-.08),plac=('the placenta',0,-.05),find=('find his',0,-.08),burst=('burst them',0,-.05),how=('so how',0,-.08),hide=('you hide',0,-.08),face2=('face',1,-.05),inj=('an injection',0,-.08),anti=('anti',0,-.08),clears=('it clears',0,-.08),away=('away',0,-.05),before=('before her',0,-.06),once=('once at',0,-.08),w28=('28',0,-.05),again2=('again within',0,-.08),days=('within 3',0,-.05),posb=('a positive baby',0,-.05),after=('and after',0,-.08),late=('too late',0,-.05),cant=('it cant',0,-.05),same=('same mother',0,-.08),same2=('same birth',0,-.05),this=('this time nobody',0,-.08),nobody=('nobody',0,-.04)),tail=1.15)
c=C;LOOP=DUR-.42;VIO=(142,80,224)
BM=np.tile(B8+.5,(66,38))[:H,:W]
SCAN=(120,255,236)
def sp(im,s,x,y,al=1.,white=0.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,W-x0),min(h,H-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BM[y0+b:y0+d,x0+a:x0+e]<al)
    T[k]=q[...,:3][k] if white<=0 else (q[...,:3][k]*(1-white)+np.array([255,250,240])*white).astype(np.uint8)
def rsz(s,k):return cv2.resize(s,None,fx=k,fy=k,interpolation=0)
def cell(im,kind,t,x,y,ph=0.,spd=5.,al=1.,wh=0.):sp(im,CE[kind][int(t*spd+ph)%12],x,y,al,wh)
def ab(im,kind,x,y,deg,al=1.,wh=0.):sp(im,CE[kind][int(round(deg/22.5))%16],x,y,al,wh)
# ---------- shards of a cell
def shards(s,n,seed):
    h,w=s.shape[:2];yy,xx=np.mgrid[0:h,0:w]-h/2;r=np.random.default_rng(seed);a=np.sort(r.uniform(0,6.28,n));th=(np.arctan2(yy,xx)+.35*np.sin(np.hypot(yy,xx)/h*14))%6.283;ix=np.searchsorted(a,th)%n;o=[]
    for i in range(n):
        q=s.copy();q[ix!=i]=0;ys,xs=np.nonzero(q[...,3])
        if len(ys)<20:continue
        my,mx=ys.mean()-h/2,xs.mean()-w/2;o.append((q,math.atan2(my,mx),math.hypot(mx,my)))
    return o
SHX=shards(CE['hisX'][2],11,3);SHL=[shards(CE['hisl'][i],6,i) for i in(0,3,6,9)];SHM=[shards(CE['hism'][i],5,i) for i in(0,3,6,9)]
HISM=rsz(CE['hisX'][5],.62);SHN=shards(HISM,9,6)
HBP=hx('5a0a18 a01c28 dc4038 fc7c5c ffc4a0')
DR=[[(lambda n:(lambda im:np.dstack([im,((im!=(1,2,3)).any(-1)*255).astype(np.uint8)]))((lambda z:(M.blob(z,n//2,n//2,r_,r_,HBP,(40,4,12)),z)[1])(np.full((n,n,3),(1,2,3),np.uint8))))(int(2*r_+5)|1)] [0] for r_ in(1.8,2.6,3.6)]
def burst(im,x,y,q,sh,R,seed=0,life=.75):
    """q seconds since the cell gave way"""
    if q<0 or q>life:return
    r=np.random.default_rng(seed+5);al=1-max(0,q-.18)/(life-.18)
    if q<.30:
        rr=int(R*(1+6*q));cv2.circle(im,(int(x),int(y)),rr,(255,240,214),2 if q<.12 else 1);cv2.circle(im,(int(x),int(y)),max(1,rr-4),(255,150,110),1)
    d=np.hypot(_X-x,_Y-y) if R>40 else None
    if d is not None:
        k=(d<R*(1+1.6*q))&(BM<.55*al*np.clip(1.3-d/(R*(1+1.6*q)),0,1));im[k]=np.clip(im[k]*.4+np.array([240,70,56])*.6,0,255).astype(np.uint8)
    for s,a,m in sh:sp(im,s,x+math.cos(a)*q*R*2.6*(1-.4*q),y+math.sin(a)*q*R*2.6*(1-.4*q)+30*q*q,al,.7 if q<.05 else 0)
    for i in range(int(12+R*.5)):
        a=r.uniform(0,6.28);v=r.uniform(.8,4.2)*R*(1-.45*q);sp(im,DR[i%3],x+math.cos(a)*v*q,y+math.sin(a)*v*q+22*q*q,al)
RN=np.random.default_rng(11).random((90,4))
def flow(im,t,kind,n,y0,y1,v=26.,seed=0,dirn=1,skip=None):
    for i in range(n):
        a,b,e,f=RN[(i+seed)%90];x=(a*(W+60)+dirn*t*v*(.6+.7*e))%(W+60)-30;y=lp(y0,y1,(i+.5+.7*(b-.5))/n)+3*math.sin(t*1.4+f*6)
        if skip and skip(x,y):continue
        cell(im,kind,t,x,y,f*12,3+3*e)
def motes(im,t,n,y0,y1,col,v=14.):
    for i in range(n):
        a,b,e,f=RN[(i*7+3)%90];x=int((a*W+i*31+t*v*(1+e))%W);y=int(lp(y0,y1,b)+4*math.sin(t+f*6));im[y,x:x+1+(i%4==0)]=col
# ---------- gauge
def gauge(v,t,t0,val,t1=1e9):
    if t<t0 or t>t1:return
    val=cl(val);y=int(lp(-42,28,ss(t,t0,t0+.18)));x0,x1=40,230;low=val<.45;col=(255,74,88) if low else (70,230,170)
    if y<4:return
    v[y+3:y+34,x0+3:x1+3]=(6,6,10);v[y-1:y+31,x0-1:x1+1]=(8,8,14);v[y:y+30,x0:x1]=(12,26,32);v[y:y+2,x0:x1]=col;txt(v,(x0+30,y+5),'BABY\'S RED CELLS',SK,(170,214,214))
    s=CE['hiss'][2];h=s.shape[0];q=v[y+3:y+3+h,x0+3:x0+3+h];k=s[:q.shape[0],:q.shape[1],3]>0;q[k]=s[:q.shape[0],:q.shape[1],:3][k]
    if low and int(t*5)%2==0:txt(v,(x1-6,y+5),'LOW',SK,(255,150,150),'ra')
    n=19;f=val*n
    for i in range(n):xx=x0+31+i*8;v[y+17:y+25,xx:xx+6]=col if i<f else (34,50,58);v[y+17:y+19,xx:xx+6]=np.clip(np.array(col)+60,0,255) if i<f else (34,50,58)
# ---------- places
def macro(im,t,x,y,kind='hisX',wob=1.,al=1.,wh=0.):f=int(t*7)%8;sp(im,CE[kind][f],x+2*math.sin(t*1.7)*wob,y+2*math.cos(t*1.4)*wob,al,wh);return CE[kind+'_p'][f]
BPL=BG['bor'][0].copy();_p=BG['bor'][0][300:440];BABYP=np.concatenate([_p,_p[::-1],_p,_p[::-1]])[:H]     # plain plasma of the baby's side
_q=BG['bor'][0][0:170];MOMP=np.concatenate([_q[::-1],_q,_q[::-1],_q])[:H]
def womb(t,pale=0.,kick=1.):
    im=WO['bg'].copy();k=(.5-.5*math.cos(t*1.9))*.4;i=int(t*3.2)%6 if kick else int(1.5+1.4*math.sin(t*1.5));i=cl(i,0,5);f=WO['f'][i];g=WO['p'][i];dy=int(round(1.6*math.sin(t*1.5)));
    m=f[...,3]>0;a=f[...,:3]
    if pale>0:u=BM<pale;a=np.where(u[...,None],g[...,:3],a)
    m=np.roll(m,dy,0);a=np.roll(a,dy,0);im[m]=a[m]
    for j in range(46):    # specks in the fluid
        p,q,e,z=RN[j];x=int(60+p*180+5*math.sin(t*.7+z*6));y=int(130+q*300+6*math.sin(t*.5+e*6))
        if WO['fluid'][y,x] and not m[y,x]:im[y,x]=(236,180,150) if j%3 else (255,226,200)
    return im
CORDP=bez([(121,107),(170,98),(230,120),(222,190),(196,238)],40)
def white(im,t,x,y,big=True,al=1.):sp(im,BG['wb' if big else 'ws'][int(t*5)%6],x,y,al)
def receptors(im,x,y,R,n,t,kind='enem',a0=0.,skip=()):
    for i in range(n):
        a=a0+i*2*math.pi/n+.03*math.sin(t*3+i)
        if i in skip:continue
        ab(im,kind,x+math.cos(a)*(R+7),y+math.sin(a)*(R+7),90-math.degrees(a)-90+0 if False else -(math.degrees(a)+90))
def beam(im,x0,y0,ang,L,wd,t,al=.42):
    """fan of scanning light"""
    dx,dy=_X-x0,_Y-y0;r=np.hypot(dx,dy);a=(np.arctan2(dy,dx)-ang+math.pi)%(2*math.pi)-math.pi;k=(r<L)&(np.abs(a)<wd)&(r>4);q=k&(BM<al*np.clip(1.15-r/L,.25,1));im[q]=np.clip(im[q]*.45+np.array(SCAN)*.55,0,255).astype(np.uint8)
    s=wd*math.sin(t*9)*.9;q=k&(np.abs(a-s)*r<1.6);im[q]=SCAN;q=k&(np.abs(np.abs(a)-wd)*r<1.1)&(BM<.7);im[q]=SCAN
def frame_at(im,x,y,sc,full=1.,rot=0.,wh=0.):
    f=BG['fr'].copy();e=BG['fr0']
    if full<1:
        k=(np.tile(B8+.5,(11,9))[:83,:71]>=full);f[k]=e[k]
    h,w=f.shape[:2];z=int(max(h,w)*sc*1.25)|1;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=z/2-w/2;A[1,2]+=z/2-h/2;g=cv2.warpAffine(f,A,(z,z),flags=0);sh=g.copy();sh[...,:3]=(12,4,34);sp(im,sh,x+4*sc,y+5*sc,.6);sp(im,g,x,y,1.,wh)
def memcell(t,full=1.,drop=0.,fr=True):
    im=BG['ves'].copy();flow(im,t,'herm',9,90,390,22);z=1+.010*math.sin(t*2.2);receptors(im,150,226,128*z,16,t,'enem',.1);s=BG['mem'];sp(im,s if abs(z-1)<.004 else rsz(s,z),150,226)
    if fr:frame_at(im,150,228-drop,1.42,full,1.6*math.sin(t*1.8))
    return im
# tall picture: her blood, the border, his blood
TALL=np.concatenate([MOMP,BG['bor'][0][170:300],BABYP]);
def slide(o):o=int(cl(o,0,TALL.shape[0]-H));return TALL[o:o+H].copy()
def cot(t,br=True,x=150,y=262,sc=1.):
    im=BG['cot'].copy();s=BB[int(t*4.2)%6];h=s.shape[0];m=s[...,3]>0
    A=np.float32([[sc,0,x-150*sc],[0,sc,y-262*sc]]);a=cv2.warpAffine(s,A,(W,H),flags=0);m=a[...,3]>0;sh=np.roll(np.roll(m,9,0),8,1)&~m;im[sh]=(im[sh]*.5).astype(np.uint8);im[m]=a[...,:3][m];return im
def sun(im,t,al=.20):
    k=(np.sin((_X+_Y*.55)/40+t*.25)>.35)&(BM<al);im[k]=np.clip(im[k]*.8+np.array([255,226,160])*.3,0,255).astype(np.uint8)
GL=hx('1c3844 3c6474 6c98a6 a4c8d0 d4ecee f8ffff')
def syringeV(im,x,yt,pl):
    """upright syringe, needle down. yt = needle tip y, pl 0 full .. 1 empty"""
    b=yt-78;t_=b-150;d=_X-x                     # b bottom of barrel, t_ top
    k=(np.abs(d)<2.2)&(_Y>b+14)&(_Y<yt-np.maximum(0,d*2));im[k]=(214,226,234);im[k&(d>.6)]=(110,130,146);im[k&(d<-1.2)]=(255,255,255);e=(np.abs(d)>=2.2)&(np.abs(d)<3.4)&(_Y>b+14)&(_Y<yt-3);im[e]=(16,20,34)
    def cyl(r,y0,y1,pal,ol=(14,18,30),g=.0):
        q=(np.abs(d)<r)&(_Y>=y0)&(_Y<y1);u=d/r;v=.52+.40*np.cos(u*2.4+.9)-.16*u+g;im[(np.abs(d)<r+1.5)&(_Y>=y0-1.5)&(_Y<y1+1.5)]=ol;im[q]=ramp(np.clip(v,0,.99),pal,.7)[q]
    ye=int(lp(t_+34,b-10,pl))                    # plunger face
    cyl(7,t_-64+(ye-t_-34),ye,hx('5a6a78 8a9aa6 b8c6cc e0eaec ffffff'));cyl(24,t_-72+(ye-t_-34),t_-64+(ye-t_-34),hx('5a6a78 8a9aa6 b8c6cc e0eaec ffffff'))
    cyl(8,b,b+16,hx('0a3c34 127058 24a880 6ce0b0 d0ffe8'))
    q=(np.abs(d)<31)&(_Y>=t_)&(_Y<b);im[(np.abs(d)<33)&(_Y>=t_-2)&(_Y<b+2)]=(14,18,30);u=d/31;gl=ramp(np.clip(.30+.20*np.cos(u*2.4+.8)+.35*(np.abs(u)>.86),0,.99),GL,.7);im[q]=gl[q]
    f=q&(_Y>ye)&(np.abs(u)<.88);lq=ramp(np.clip(.36+.26*np.cos(u*2.6+.9)+.04*np.sin(_Y/7+kit._X/9),0,.99),hx('06281e 0c4a34 147a50 2cac6c 70dc98 c8ffdc'),.8);im[f]=lq[f]
    if ye>t_:k=(np.abs(d)<28)&(_Y>ye-13)&(_Y<=ye);im[k]=ramp(np.clip(.35+.3*np.cos(u*2.4+.9),0,.99),hx('0a0c16 1a2030 303a4e 5a687e 8e9cae'),.7)[k]
    cyl(42,t_-7,t_,hx('5a6a78 8a9aa6 b8c6cc e0eaec ffffff'));return t_,ye,b
def inj(t,yt,pl,rel):
    im=BG['inj'].copy();t_,ye,b=0,0,0
    # track of the needle
    t_,ye,b=syringeV(im,150,yt,pl)
    for i in range(18):
        a,q,e,f=RN[i];y=lp(ye+14,b-10,q);
        if b-ye>26:ab(im,'ants',150+(a-.5)*38+2*math.sin(t*3+i),y,f*360+t*60)
    k=(np.abs(_X-150-16)<3)&(_Y>t_+6)&(_Y<b-8)&False
    for i in range(9):y=int(t_+26+i*13);im[y:y+2,166:178]=(14,18,30)
    k=(np.abs(_X+20-150)<2)&(_Y>t_+4)&(_Y<b-6)&(BM<.8);im[k]=(240,255,255)
    im[int(b-84):int(b-52),121:172]=(240,248,240);im[int(b-84):int(b-82),121:172]=(20,150,100);txt(im,(146,int(b-68)),'ANTI-D',SK,(8,80,56),'mm')
    if rel>0:
        for i in range(44):
            a,q,e,f=RN[(i+20)%90];s=rel-.9*q
            if s<=0:continue
            an=lp(.05,3.09,a);R=(1-math.exp(-s*1.9))*lp(50,150,e);ab(im,'antm' if i%3 else 'ants',150+math.cos(an)*R,yt+4+math.sin(an)*R*.75,f*360+t*70)
    return im
def calendar(v,t,t0,big,small,y=44,flip=None):
    """paper calendar page on the screen canvas"""
    u=ss(t,t0,t0+.16);x,w,h=61,148,112;y=int(lp(-130,y,u))
    I=Image.fromarray(v);d=ImageDraw.Draw(I);ol=(18,16,24);d.rectangle((x+5,y+6,x+w+5,y+h+6),fill=(8,6,14));d.rectangle((x-1,y-1,x+w+1,y+h+1),fill=ol);d.rectangle((x,y,x+w,y+h),fill=(246,241,226));d.rectangle((x,y,x+w,y+26),fill=(20,150,110));d.rectangle((x,y,x+w,y+3),fill=(90,220,170));d.rectangle((x,y+24,x+w,y+26),fill=(8,90,66))
    for i in range(4):xx=x+20+i*36;d.rectangle((xx-3,y-7,xx+3,y+8),fill=ol);d.rectangle((xx-1,y-6,xx+1,y+7),fill=(200,212,220))
    for i in range(6):d.line((x+w-2-i*0,y+h-2-i*3,x+w-8,y+h-2-i*3),fill=(210,200,180))
    v[:]=np.array(I);txt(v,(x+w//2,y+15),small,VT(32),(246,241,226),'mm')
    if flip is None:
        txt(v,(x+w//2,y+68),big,VT(96),(22,18,30),'mm')
    else:
        a,b,q=flip;txt(v,(x+w//2,y+68),b if q>.5 else a,VT(96),(22,18,30),'mm');hh=int(84*abs(1-2*q))
        if q<1 and hh<84:v[y+27:y+28+(84-hh)//2,x:x+w]=(224,216,196);v[y+27+(84-hh)//2:y+29+(84-hh)//2,x:x+w]=(60,50,60)
def tag(v,x,y,s,col):w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=VT(32)))+12;v[y-1:y+31,x-1:x+w+1]=(8,8,14);v[y:y+30,x:x+w]=(12,26,32);v[y:y+2,x:x+w]=col;txt(v,(x+w//2,y+16),s,VT(32),col,'mm')
# ---------- the opening, also the last beat
SN=.20;BU=.42
HB_=[(2,.0,150,-150),(1,.10,-170,-40),(4,.16,190,60),(0,.06,40,190),(3,.20,-120,170)]    # badge, delay, from dx,dy
def hook(t,cam=True):
    im=BABYP.copy();motes(im,t,40,10,510,(206,110,100))
    MO=[(58,92,.95,0),(246,120,1.12,1),(60,340,1.02,2),(236,352,1.24,3)]
    for i,(x,y,tb,k) in enumerate(MO):
        x+=4*math.sin(t*1.3+i);y+=4*math.cos(t*1.1+i)
        if t<tb:
            cell(im,'hisl',t,x,y,i*3,4,1,.8 if tb-t<.05 else 0)
            for j in range(4):
                a=j*1.6+i;q=ss(t,tb-.55-.06*j,tb-.20-.05*j);R=lp(150,35,q);ab(im,'enel',x+math.cos(a)*R,y+math.sin(a)*R,-(math.degrees(a)-90))
        else:burst(im,x,y,t-tb,SHL[k],26,i)
    X0,Y0=150,218
    if t<BU:
        sh=2.2*math.sin(t*90) if t>SN else 0;P=macro(im,t,X0+sh,Y0,'hisX',0,1,.75 if BU-t<.05 else 0);n=100
        for b,dl,dx,dy in HB_:
            px,py=X0+sh+P[b][0]-n,Y0+P[b][1]-n;q=cl((t-dl+.14)/(SN+.14-.02));q=q**2;a=math.atan2(py-Y0,px-X0);ex,ey=px+math.cos(a)*40,py+math.sin(a)*40;ab(im,'enex',lp(ex+dx,ex,q),lp(ey+dy,ey,q),-(math.degrees(a)-90))
            z=t-dl-SN+.02
            if 0<=z<.12:cv2.circle(im,(int(px),int(py)),int(8+150*z),(255,250,210),2)
    else:
        burst(im,X0,Y0,t-BU,SHX,72,1,1.0);q=t-BU
        for j,(b,dl,dx,dy) in enumerate(HB_):
            if q<1.1:a=math.atan2(dy,dx);ab(im,'enex',X0+math.cos(a)*(104+150*q),Y0+math.sin(a)*(104+150*q),-(math.degrees(a)-90)+q*160*(1 if j%2 else -1),1-max(0,q-.4)/.7)
    if t>.55:                 # the next one drifts in and goes the same way
        tb=1.24;x=150+2*math.sin(t*2);y=lp(560,236,ss(t,.55,1.1))
        if t<tb:sp(im,HISM,x+(1.6*math.sin(t*90) if t>1.05 else 0),y,1,.75 if tb-t<.05 else 0)
        else:burst(im,x,y,t-tb,SHN,46,8,.9)
        for j in range(7):
            a=j*.898+.3;q=ss(t,.70+.05*j,1.02+.03*j);qq=max(0,t-tb);RR=lp(230,64,q)+110*qq;ab(im,'enel',x+math.cos(a)*RR,(y if q>.9 else lp(236,y,q))+math.sin(a)*RR,-(math.degrees(a)-90)+160*qq)
    return im
def border(t,g=0,ny=5):
    i=min(range(7),key=lambda j:abs((0,3,6,10,14,19,24)[j]-g));im=BG['bor'][i].copy();return im
def leak(im,t,t0,n=6,green=False,hold=1e9):
    """his cells squeeze through the tear, up into her blood"""
    P=[]
    for i in range(n):
        q=(t-t0-i*.30)/1.25
        if q<0:x,y=150+(i-2.5)*30+3*math.sin(t*2+i),338+14*math.sin(i*2.1)+3*math.cos(t*2+i)
        else:q1=min(q,2.2);u=ss(q1,0,.55);x=lp(150+(i-2.5)*30,150,u);y=lp(338+14*math.sin(i*2.1),262,u);v=ss(q1,.4,1.3);y=lp(y,[128,92,146,70,112,158][i],v);x=lp(x,[70,226,196,110,264,40][i],v)+max(0,q1-1)*8
        P.append((x,y,q));cell(im,'hism',t,x,y,i*2,6)
        if green and q>.75:
            for j in range(5):a=j*1.257+i+t*.5;R=lp(70,24,ss(q,.75+.05*j,1.0+.05*j));ab(im,'antm',x+math.cos(a)*R,y+math.sin(a)*R,-(math.degrees(a)-90))
    return P
def rewind(v,t):
    v=film(v);v=perf(v,-t*3);y=int(t*900)%VH
    for o,h in((0,5),(170,3),(300,8)):yy=(y+o)%VH;v[yy:yy+h]=np.roll(v[yy:yy+h],9,1)//2+110
    for i in range(3):x=VW//2-34+i*24;cv2.fillPoly(v,[np.array([(x,240),(x+22,224),(x+22,256)],np.int32)],(246,241,226));cv2.polylines(v,[np.array([(x,240),(x+22,224),(x+22,256)],np.int32)],True,(18,16,24),2)
    return v
def frame(t):
    t=float(t);p=None
    if t>=LOOP:
        T=t-LOOP-.42+.0;im=hook(T);v,p=view(im,150,lp(216,214,.5),lp(1.55,1.34,ss(t,LOOP,DUR)));return cuts(v,t,C,[LOOP])
    if t<c['why']:
        im=hook(t);q=t-BU;dx,dy=shake(q,9);v,p=view(im,*[a+b for a,b in zip(keys(t,[(0,(150,215,1.34)),(BU,(150,218,1.42)),(c['why'],(150,226,1.12))]),(dx,dy,0))])
        if 0<=q<.2:v=flash(v,q)
        LB(v,t,.10,c['why']-.05,'HER FIRST BABY','WAS FINE',None,GRN)
    elif t<c['back']:                 # second baby under attack
        a=c['why'];L=c['back']-a;im=womb(t,.55*ss(t,a+.4,c['back']))
        for i in range(40):
            z=RN[i];q=(t-a+.5-1.6*z[0])/1.1
            if 0<q<1:
                k=int(q*39);x,y=CORDP[k];o=(z[1]-.5)*8;
                if q>.90:continue
                ab(im,'enes',x+o,y+(z[2]-.5)*8,z[3]*360+t*120)
        for i in range(12):
            z=RN[i+44];q=((t*.8+z[0])%1);ab(im,'enes',lp(60+z[1]*170,64+z[1]*150,q),lp(52,116,q)+abs(z[1]-.4)*70,180+30*math.sin(i))
        v,p=view(im,*keys(t,[(a,(150,268,1.12)),(a+.9,(152,292,1.16)),(c['back'],(158,312,1.36))]));gauge(v,t,a+.05,lp(1,.35,ss(t,a+.2,c['back']-.1)));LB(v,t,a+.05,c['back']-.06,'SO WHY ATTACK','THE SECOND?',None,RED)
        if int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['her']:                  # rewind to the first birth
        a=c['back'];im=cot(t);sun(im,t);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.5,(140,190,1.22)),(c['her'],(132,150,1.62))]))
        if t<a+.55:v=rewind(v,t)
        LB(v,t,a+.10,c['her']-.05,'GO BACK TO','THE FIRST BIRTH',None,GOLD)
    elif t<c['born']:                 # two bloods
        a=c['her'];b=c['his'];im=slide(lp(0,650,ss(t,b-.10,b+.34)));o=lp(0,650,ss(t,b-.10,b+.34));motes(im,t,36,10,510,(130,190,190) if o<300 else (206,110,100))
        for i,(x,y) in enumerate(((44,70),(262,96),(40,360),(258,372),(150,440),(160,40))):
            for ki,yy in(('herl',y-o),('hisl',y+650-o)):cell(im,ki,t,x+4*math.sin(t+i),yy,i*2,3)
        macro(im,t,150,215-o,'herX');P=macro(im,t,150,215+650-o,'hisX')
        g=c['pos']
        if t>g:
            for x,y,f in P[:7]:
                q=(t-g)
                if q<.35:cv2.circle(im,(int(150+x-100+2*math.sin(t*1.7)),int(215+y-100+2*math.cos(t*1.4))),int(11+40*q),(255,240,170),1)
        v,p=view(im,*keys(t,[(a,(150,215,1.5)),(a+.4,(150,222,1.2)),(b,(150,222,1.24)),(b+.35,(150,222,1.24)),(c['born'],(150,220,1.38))]))
        LB(v,t,a+.08,b-.10,'HER: RH NEGATIVE','NO BADGE',p(150,215),BLU);LB(v,t,b+.12,c['born']-.05,'HIS: RH POSITIVE','A "D" BADGE',p(150+P[4][0]-100,215+P[4][1]-100),GOLD)
    elif t<c['never']:                # the leak
        a=c['born'];g=24*ss(t,a+.25,a+.75);im=border(t,g);flow(im,t,'herm',7,24,160,22,3);flow(im,t,'hism',7,316,430,-20,20,1);leak(im,t,c['few']-.55)
        if a+.25<t<a+.9:
            r=np.random.default_rng(int(t*20));
            for i in range(10):x,y=150+r.normal(0,24),240+r.normal(0,36);im[int(y):int(y)+2,int(x):int(x)+2]=(255,206,190)
        dx,dy=shake(t-a-.3,4);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,240,1.12)),(c['few']-.1,(150,244,1.30)),(c['slip'],(150,220,1.5)),(c['never'],(150,150,1.42))]),(dx,dy,0))]);LB(v,t,a+.08,c['few']-.05,'AS HE IS BORN','',None,GOLD);LB(v,t,c['few'],c['never']-.05,'A FEW OF HIS CELLS'[:17] if False else 'HIS CELLS SLIP','INTO HER BLOOD',None,RED)
    elif t<c['learn']:                # the scan
        a=c['never'];b=c['so'];d_=c['learn'];im=BG['ves'].copy();flow(im,t,'herm',10,92,392,20,5,1,lambda x,y:math.hypot(x-196,y-190)<46 or math.hypot(x-90,y-306)<58)
        hx_,hy_=lp(330,196,ss(t,a-.2,a+.9)),190+4*math.sin(t*1.6);wx,wy=lp(-60,92,ss(t,a+.5,b+.35)),lp(330,304,ss(t,a+.5,b+.3))+2*math.sin(t*1.8);an=math.atan2(hy_-wy,hx_-wx)
        if t>b+.35:beam(im,wx+math.cos(an)*50,wy+math.sin(an)*50,an,122,.33,t)
        sp(im,CE['hisl'][int(t*4)%12] ,hx_,hy_,1);receptors(im,wx,wy,45,11,t,'enem',an);white(im,t,wx,wy)
        if t>c['stranger']:
            k=ss(t,c['stranger'],c['stranger']+.2);R=int(lp(70,38,k))
            for s1 in(-1,1):
                for s2 in(-1,1):cv2.line(im,(int(hx_+s1*R),int(hy_+s2*R)),(int(hx_+s1*(R-12)),int(hy_+s2*R)),(255,226,110),2);cv2.line(im,(int(hx_+s1*R),int(hy_+s2*R)),(int(hx_+s1*R),int(hy_+s2*(R-12))),(255,226,110),2)
        v,p=view(im,*keys(t,[(a,(160,220,1.12)),(a+1.,(176,206,1.34)),(b+.1,(150,236,1.22)),(c['stranger'],(146,244,1.26)),(d_,(178,206,1.9))]));LB(v,t,a+.08,b-.05,'NEVER SEEN','BEFORE',p(hx_,hy_+26),GOLD);LB(v,t,b+.05,c['stranger']-.04,'HER GUARD CELL','SCANS IT',None,GRN);LB(v,t,c['stranger'],d_-.05,'A STRANGER','',None,GOLD)
    elif t<c['bythen']:               # portrait on the wall
        a=c['learn'];q=t-a-.42;im=memcell(t,1.,0,q>0)
        if -.32<q<=0:u=(q+.32)/.32;frame_at(im,150,lp(-60,228,u*u),lp(2.2,1.42,u),1,lp(-24,0,u))
        dx,dy=shake(q,5);v,p=view(im,*[u+w for u,w in zip(keys(t,[(a,(150,226,1.12)),(c['bythen'],(150,226,1.32))]),(dx,dy,0))]);
        if 0<=q<.12:v=flash(v,q+.07)
        LB(v,t,a+.08,c['bythen']-.05,'IT LEARNS','THE FACE',None,GOLD)
    elif t<c['but']:                  # out and safe
        a=c['bythen'];im=cot(t);sun(im,t,.26);k=ss(t,c['out']-.35,c['out']+.15);hs=HA.copy();
        if k>0:A=cv2.getRotationMatrix2D((150,150),34,.86);A[0,2]+=lp(330,216,k)-150;A[1,2]+=lp(520,392,k)-150+1.5*math.sin(t*3);aa=cv2.warpAffine(HA,A,(W,H),flags=0);mm=cv2.warpAffine(HMk.astype(np.uint8),A,(W,H),flags=0)>0;s_=np.roll(np.roll(mm,6,0),5,1)&~mm;im[s_]=(im[s_]*.6).astype(np.uint8);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[o]=(40,18,18);im[mm]=aa[mm]
        v,p=view(im,*keys(t,[(a,(134,160,1.5)),(c['out'],(146,220,1.18)),(c['but'],(148,226,1.13))]));LB(v,t,a+.08,c['but']-.05,'USUALLY, HE IS','OUT AND SAFE',None,GRN,40)
    elif t<c['second']:               # it does not forget
        a=c['but'];im=memcell(t,1.);k=(np.hypot(_X-150,_Y-228)<92+6*math.sin(t*5))&(np.abs(_X-150)>50)&(BM<.22);im[k]=(255,214,120);v,p=view(im,*keys(t,[(a,(150,226,1.12)),(c['second'],(150,226,1.85))]));LB(v,t,a+.08,c['second']-.05,"THE BODY","DOESN'T FORGET",None,RED)
    elif t<c['army']:                 # second baby
        a=c['second'];im=womb(t);v,p=view(im,*keys(t,[(a,(150,268,1.10)),(c['again'],(150,298,1.18)),(c['army'],(154,318,1.36))]));gauge(v,t,a+.1,1.)
        LB(v,t,a+.08,c['again']-.05,'A SECOND BABY','',None,BLU);LB(v,t,c['again'],c['army']-.05,'POSITIVE AGAIN','SAME "D" BADGE',None,GOLD)
    elif t<c['cross_']:               # the army
        a=c['army'];im=BG['ves'].copy();r=c['ready'];WP=[(84,150),(222,178),(118,300),(238,322),(30,236)]
        flow(im,t,'herm',6,92,392,20,5)
        for i in range(74):
            z=RN[i];w=WP[i%5];q=(t-a-.05-.75*z[0])/1.0
            if q<0:continue
            an=z[1]*6.28;R=30+175*q*(.5+z[2]);ab(im,'enel' if i%4==0 else 'enem',w[0]+math.cos(an)*R,w[1]+math.sin(an)*R*.8,-(math.degrees(an)-90)+30*math.sin(t*3+i))
        for i,(x,y) in enumerate(WP):
            k=ss(t,a-.1+i*.07,a+.1+i*.07)
            if k>.1:sh=1.5*math.sin(t*40+i);sp(im,BG['wb'][int(t*6+i)%6],x+sh,y,k);frame_at(im,x+6,y+3,.42,1)
        v,p=view(im,*keys(t,[(a,(150,230,1.5)),(a+.5,(150,232,1.14)),(c['cross_'],(150,240,1.2))]));LB(v,t,a+.08,c['cross_']-.05,'THE ARMY','IS READY',None,VIO)
    elif t<c['how']:                  # cross, find, burst
        a=c['cross_'];f=c['find'];b=c['burst'];im=border(t);flow(im,t,'herm',5,24,150,20,3)
        TG=[(56,336),(116,372),(176,334),(236,368),(286,330),(24,392),(150,410)];TB=[b+.02+i*.085 for i in(1,0,2,3,5,4,6)]
        TG=[(x+4*math.sin(t*1.5+i),y+3*math.cos(t*1.7+i)) for i,(x,y) in enumerate(TG)]
        for i,((x,y),tb) in enumerate(zip(TG,TB)):
            if t<tb:cell(im,'hism',t,x+(1.5*math.sin(t*80) if tb-t<.25 else 0),y,i*3,4,1,.8 if tb-t<.05 else 0)
        for i in range(42):
            z=RN[(i*3)%90];tx,ty=TG[i%7];j=i//7;a2=j*1.05+i;ex,ey=tx+math.cos(a2)*24,ty+math.sin(a2)*24;x0=12+(i*47)%280;t0=a-.35+.75*z[0];q=(t-t0)
            yt=196+7*math.sin(x0/41+.8)-12;ybb=300+44*z[3];x0+=0
            u1=ss(q,0,.45);u2=cl((q-.45)/.65);t2=max(t0+1.1,f-.25+.4*z[1]);u3=ss(t,t2,t2+.42);x=x0+3*math.sin(t*3+i);y=lp(-20-30*z[2],yt,u1) if u2<=0 else lp(yt,ybb,u2);x+=(z[2]-.5)*46*ss(u2,.5,1);rot=180+20*math.sin(t*4+i)
            if u3>0:x,y=lp(x,ex,u3),lp(y,ey,u3);rot=-(math.degrees(a2)-90)
            elif 0<u2 and y<268:                       # carried through in a little bubble
                cv2.circle(im,(int(x),int(y)),13,(60,16,60),3);cv2.circle(im,(int(x),int(y)),13,(255,214,226),1)
            tb=TB[i%7];qq=t-tb
            if qq>0:x+=math.cos(a2)*70*qq;y+=math.sin(a2)*70*qq;rot+=200*qq
            ab(im,'enem',x,y,rot,1-cl((qq-.4)/.6))
        for i,((x,y),tb) in enumerate(zip(TG,TB)):burst(im,x,y,t-tb,SHM[i%4],18,i,.85)
        v,p=view(im,*keys(t,[(a,(150,170,1.14)),(c['plac'],(150,214,1.22)),(f,(150,290,1.26)),(b,(150,318,1.34)),(c['how'],(150,322,1.42))]));gauge(v,t,a+.2,lp(1,.22,ss(t,b,b+.6)))
        LB(v,t,a+.08,f-.05,'ANTIBODIES CROSS','THE PLACENTA',None,VIO);LB(v,t,f,b-.04,'FIND HIS CELLS','',None,GOLD);LB(v,t,b,c['how']-.05,'AND BURST THEM','',None,RED)
    elif t<c['hide']:                 # how do you stop it
        a=c['how'];im=womb(t*.6,.8,0);v,p=view(im,*keys(t,[(a,(150,300,1.3)),(c['hide'],(158,318,1.75))]));gauge(v,t,a-1,.22);LB(v,t,a+.05,c['hide']-.05,'HOW DO YOU','STOP IT?',None,RED,40+34);edge(v,(224,30,50)) if int(t*5)%2==0 else 0
    elif t<c['inj']:                  # hide the face
        a=c['hide'];b=c['face2'];im=MOMP.copy();motes(im,t,36,10,510,(130,190,190));P=macro(im,t,150,218,'hisX')
        for i,(x,y,f) in enumerate(P):
            q=ss(t,b-.42+.055*i,b-.12+.055*i);X1,Y1=50+x+2*math.sin(t*1.7),118+y+2*math.cos(t*1.4);an=math.atan2(Y1-218,X1-150);ex,ey=X1+math.cos(an)*34,Y1+math.sin(an)*34;ab(im,'antx',lp(ex+math.cos(an)*200,ex,q),lp(ey+math.sin(an)*200,ey,q),-(math.degrees(an)-90))
            if q>.98:cv2.circle(im,(int(X1),int(Y1)),9,(20,120,70),-1);cv2.circle(im,(int(X1),int(Y1)),9,(6,44,28),1);cv2.circle(im,(int(X1)-2,int(Y1)-3),3,(150,246,170),-1)
        v,p=view(im,*keys(t,[(a,(150,218,1.5)),(b+.2,(150,220,1.16)),(c['inj'],(150,220,1.2))]))
        if t<a+.36:v=rewind(v,t)
        LB(v,t,a+.08,c['inj']-.05,'HIDE THE FACE','',None,GRN)
    elif t<c['clears']:               # injection
        a=c['inj'];b=c['anti'];yt=lp(130,322,ss(t,a+.05,a+.42));pl=ss(t,b-.15,c['clears']+.1);im=inj(t,yt,pl,max(0,t-b+.12));v,p=view(im,*keys(t,[(a,(150,200,1.12)),(a+.5,(150,214,1.12)),(b,(150,240,1.2)),(c['clears'],(150,270,1.34))]));LB(v,t,a+.08,b-.05,'AN INJECTION','',None,GRN);LB(v,t,b,c['clears']-.05,'ANTI-D','',None,GRN)
    elif t<c['once']:                 # cleared away
        a=c['clears'];b=c['before'];im=BG['ves'].copy();flow(im,t,'herm',10,92,392,20,5);FC=[(70,130),(214,120),(150,210),(248,246),(60,270),(196,320)]
        for i,(x,y) in enumerate(FC):
            x+=5*math.sin(t+i);y+=4*math.cos(t*1.2+i);td=c['away']-.75+i*.16;q=t-td
            if q<.5:
                cell(im,'hisl',t,x,y,i*3,4,1-cl(q/.45))
                for j in range(6):
                    an=j*1.047+i;R=lp(150,33,ss(t,a-.25+.05*j+.05*i,a+.18+.05*j+.05*i))
                    if q>0:R*=1-.7*cl(q/.4)
                    ab(im,'antl',x+math.cos(an)*R,y+math.sin(an)*R,-(math.degrees(an)-90),1-cl((q-.1)/.4))
            if 0<q<.6:
                for j in range(12):an=j*.52;R=8+60*q;sp(im,DR[j%2],x+math.cos(an)*R,y+math.sin(an)*R-20*q,1-q/.6)
        if t>b-.35:
            wx,wy=lp(-60,146,ss(t,b-.35,b+.4)),262+3*math.sin(t*2);an=-.6+1.7*math.sin((t-b)*3.1)
            if t>b+.1:beam(im,wx+math.cos(an)*48,wy+math.sin(an)*48,an,130,.33,t,.36)
            receptors(im,wx,wy,45,11,t,'enem',an);white(im,t,wx,wy)
        v,p=view(im,*keys(t,[(a,(150,200,1.32)),(a+.6,(150,216,1.14)),(b,(150,220,1.12)),(c['once'],(150,250,1.34))]));LB(v,t,a+.08,b-.05,'IT CLEARS','THOSE CELLS AWAY',None,GRN);LB(v,t,b,c['once']-.05,'BEFORE HER BODY','CAN LEARN THEM',None,GRN)
    elif t<c['again2']:               # 28 weeks
        a=c['once'];im=womb(t);v,p=view(im,*keys(t,[(a,(150,300,1.12)),(c['again2'],(150,296,1.2))]));n0=c['w28']+.05;st=.085;k=(t-(n0-4*st))/st;i=int(cl(math.floor(k),-1,3));q=cl(k-i) if i>=0 else 0
        if k<0:fl=('24','24',0)
        elif k>=4:fl=None
        else:fl=(str(24+i),str(25+i),q)
        calendar(v,t,a,'28','WEEK',44,fl);LB(v,t,a+.08,c['again2']-.05,'ONE DOSE','AT 28 WEEKS',None,GRN)
    elif t<c['after']:                # within 3 days
        a=c['again2'];b=c['days'];im=cot(t);sun(im,t,.26);v,p=view(im,*keys(t,[(a,(140,60,1.12)),(c['posb'],(138,110,1.2)),(c['after'],(136,116,1.26))]))
        for i in range(3):
            t0=b+i*.13;u=ss(t,t0-.12,t0+.04)
            if u>0:
                x=20+i*80;y=int(lp(-60,30,u));v[y+4 if y>-4 else 0:max(0,y+64),x+4:x+74]=(10,8,14)
                if y>0:
                    v[y-1:y+61,x-1:x+71]=(18,16,24);v[y:y+60,x:x+70]=(246,241,226);v[y:y+20,x:x+70]=(20,150,110);txt(v,(x+35,y+10),'DAY',SK,(246,241,226),'mm');txt(v,(x+35,y+40),str(i+1),VT(48),(22,18,30),'mm')
        LB(v,t,a+.08,c['posb']-.05,'AGAIN, WITHIN','3 DAYS OF BIRTH',None,GRN);LB(v,t,c['posb'],c['after']-.05,'IF THE BABY IS','RH POSITIVE',None,GOLD)
    elif t<c['same']:                 # too late
        a=c['after'];im=memcell(t);
        for i in range(22):
            z=RN[i+30];q=((t-a)*.95+z[0])%1;an=z[1]*6.28;R=lp(260,152,min(1,q/.6)) if q<.6 else lp(152,215,(q-.6)/.4);ab(im,'antl',150+math.cos(an)*R,226+math.sin(an)*R,-(math.degrees(an)-90)+(200*(q-.6) if q>.6 else 0),1 if q<.8 else (1-q)/.2)
        v,p=view(im,*keys(t,[(a,(150,226,1.12)),(c['late'],(150,238,1.14)),(c['cant'],(150,238,1.14)),(c['same'],(150,226,1.5))]));q=t-a-.15
        if q>0 and t<c['cant']+.05:z=card(v,q,'SHE LEARNED?','GIVE IT NOW',52);cross(v,t-c['late'],*z)
        LB(v,t,a+.08,c['late']-.05,'AFTER SHE HAS','LEARNED?',None,GOLD);LB(v,t,c['late'],c['cant']-.03,'TOO LATE','',None,RED);LB(v,t,c['cant'],c['same']-.05,"IT CAN'T MAKE","HER FORGET",None,RED)
    elif t<c['this']:                 # same birth, now covered
        a=c['same'];im=border(t,24);flow(im,t,'herm',6,24,160,22,3);flow(im,t,'hism',7,316,430,-20,20);leak(im,t,a-1.0,6,True)
        for i in range(14):z=RN[i+9];ab(im,'antm',(z[0]*330+t*24*(.5+z[2]))%330-15,20+z[1]*140,z[3]*360+t*50)
        v,p=view(im,*keys(t,[(a,(150,226,1.36)),(c['this'],(150,176,1.16))]));LB(v,t,a+.08,c['this']-.05,'SAME MOTHER','SAME BIRTH',None,GOLD)
    else:                             # nobody remembers
        a=c['this'];b=c['nobody'];im=memcell(t,0.)
        an=-1.57+1.2*math.sin((t-a)*3.4);beam(im,150+math.cos(an)*140,226+math.sin(an)*140,an,120,.30,t,.4)
        v,p=view(im,*keys(t,[(a,(150,214,1.10)),(LOOP,(150,226,1.36))]));LB(v,t,a+.08,LOOP-.05,'THIS TIME','NOBODY REMEMBERS',None,GRN)
    return cuts(v,t,C,['why','back','her','born','never','learn','bythen','but','second','army','cross_','how','hide','inj','clears','once','again2','after','same','this',LOOP])
if __name__=='__main__': main('rhesus',frame,DUR,sys.argv)
