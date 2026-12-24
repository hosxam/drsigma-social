"""Two doses: the needle goes into her, the medicine is for him."""
import sys;sys.path[:0]=['/home/claude/px/vid/twodoses','/home/claude/px']
from kit import *
import kit
ME='/home/claude/px/vid/twodoses/';_l=lambda n:pickle.load(open(ME+'a/'+n+'.pkl','rb'))
OR=_l('org');SY=_l('syr');BG=_l('bg');FI=_l('fig');HN=_l('hands')
C,DUR=cues('twodoses',dict(but=('but the medicine',0,-.06),who=('so who',0,-.08),she=('shes 28',0,-.10),con=('and the contractions',0,-.05),baby=('her baby',0,-.10),lungs=('look at his lungs',0,-.10),wet=('theyre wet',0,-.08),stiff=('and theyre stiff',0,-.05),tiny=('the tiny',0,-.10),shut=('stick shut',0,-.05),hasnt=('he hasnt',0,-.06),soapw=('soap',0,-.08),brain=('now look',0,-.10),deep=('deep inside',0,-.08),patch=('theres a patch',0,-.05),thin=('with walls',0,-.10),rough=('one rough',0,-.08),bleed=('bleed',0,-.06),so=('so we send',0,-.10),cross_=('it crosses',0,-.10),tells=('and tells',0,-.06),make=('the lungs make',0,-.10),drain=('drain',0,-.30),ves=('the fragile',0,-.02),strong=('stronger',0,-.12),two=('two injections',0,-.12),apart=('a day apart',0,-.06),ifw=('if the waters',0,-.10),inf=('and theres no',0,-.05),drug=('another drug',0,-.10),slow=('slow the',0,-.05),buy=('and bias',0,-.06),late=('too late',0,-.12),no=('no',1,-.04),hours=('even hours',0,-.08),btw=('between 24',0,-.10),dont=('dont put',0,-.08),need=('two needles',0,-.12),he=('and he takes',0,-.10),first=('first breath',0,-.05)),tail=1.12)
c=C;LOOP=DUR-.34;VIO=(140,96,230);MINT=(60,196,160);AQ=(50,150,220)
BMK=np.tile(B8+.5,(66,38))[:H,:W];u8=lambda a:np.clip(a,0,255).astype(np.uint8);RN=np.random.default_rng(11).random((120,4))
XF,YF=X_.astype(np.float32),Y_.astype(np.float32)
CUTS=['who','she','baby','lungs','wet','tiny','brain','thin','so','cross_','tells','make','ves','two','ifw','drug','late','btw','need','he',LOOP]
def sp(im,s,x,y,al=1.):
    x,y=int(round(x)),int(round(y));h,w=s.shape[:2];x0,y0=x-w//2,y-h//2;a,b=max(0,-x0),max(0,-y0);e,d=min(w,im.shape[1]-x0),min(h,im.shape[0]-y0)
    if e<=a or d<=b or al<=0:return
    q=s[b:d,a:e];k=q[...,3]>0;T=im[y0+b:y0+d,x0+a:x0+e]
    if al<1:k=k&(BMK[(y0+b)%8:(y0+b)%8+d-b,(x0+a)%8:(x0+a)%8+e-a]<al)
    T[k]=q[...,:3][k]
def full(im,q,dx=0,dy=0,al=None):
    a,m=q
    if dx or dy:a=np.roll(a,(int(dy),int(dx)),(0,1));m=np.roll(m,(int(dy),int(dx)),(0,1))
    if al is not None:m=m&(BMK<al)
    im[m]=a[m];return m
def cell(im,s,t,x,y,ph=0.,kind='rbc'):sp(im,FI[kind][s][int(t*4+ph)%12],x,y)
def crop(q):
    a,m=q;y,x=np.nonzero(m);y0,y1,x0,x1=y.min(),y.max()+1,x.min(),x.max()+1;return np.dstack([a[y0:y1,x0:x1],m[y0:y1,x0:x1]*255]).astype(np.uint8),x0,y0
SDI=[crop(q) for q in SY['dia']];SUP=[crop(q) for q in SY['up']]
def syrp(im,L,tip,x,y,pl):
    s,x0,y0=L[int(round(cl(pl)*11))];h,w=s.shape[:2];sp(im,s,x-tip[0]+x0+w//2,y-tip[1]+y0+h//2)
def small(q,h):
    a,m=q;k=h/a.shape[0];n=(max(1,int(a.shape[1]*k)),h);b=a.astype(np.float32)*m[...,None];s=cv2.resize(b,n,interpolation=cv2.INTER_AREA);w=cv2.resize(m.astype(np.float32),n,interpolation=cv2.INTER_AREA);return np.dstack([np.clip(s/np.maximum(w,.01)[...,None],0,255),(w>.5)*255]).astype(np.uint8)
def rotp(s,ang):
    h,w=s.shape[:2];n=int(math.hypot(h,w))+4;A=cv2.getRotationMatrix2D((w/2,h/2),ang,1.);A[0,2]+=n/2-w/2;A[1,2]+=n/2-h/2;return cv2.warpAffine(s,A,(n,n),flags=0)
def tint(s,col,k):o=s.copy();o[...,:3]=u8(s[...,:3]*(1-k)+np.array(col)*k);return o
def motes(im,t,n,y0,y1,col,v=10.):
    for i in range(n):
        a,b,e,f=RN[(i*7+3)%120];x=int((a*W+i*31+t*v*(1+e))%W);y=int(lp(y0,y1,b)+4*math.sin(t+f*6));im[y:y+1+(i%5==0),x:x+1+(i%4==0)]=col
def at(P,k):k=cl(k)*(len(P)-1);i=int(k);j=min(i+1,len(P)-1);return P[i]*(1-k+i)+P[j]*(k-i)
def arr(im,x,y,dx,dy,s=1.,col=(255,214,90)):
    n=math.hypot(dx,dy)+1e-6;dx,dy=dx/n,dy/n;p=lambda a,b:(x+(a*dx-b*dy)*s,y+(a*dy+b*dx)*s);q=[np.array([p(10,0),p(0,-8),p(0,-3),p(-10,-3),p(-10,3),p(0,3),p(0,8)]).round().astype(np.int32)];cv2.polylines(im,q,True,(24,8,26),4);cv2.fillPoly(im,q,col)
def tick(v,x,y,k,col,s=1.):
    if k<=0:return
    p=[(x,y+6*s),(x+6*s,y+13*s),(x+18*s,y-3*s)];q=[p[0]];
    if k<.4:q.append((lp(p[0][0],p[1][0],k/.4),lp(p[0][1],p[1][1],k/.4)))
    else:q+=[p[1],(lp(p[1][0],p[2][0],(k-.4)/.6),lp(p[1][1],p[2][1],(k-.4)/.6))]
    q=[np.array(q).round().astype(np.int32)];cv2.polylines(v,q,False,(16,10,26),8);cv2.polylines(v,q,False,col,4)
# ---------- the two bars
def bars(v,t,L,B,t0=-9,hi=None):
    y=int(lp(-50,28,ss(t,t0,t0+.18)))
    if y<0:return
    for i,(nm,k) in enumerate((('LUNGS',L),('VESSELS',B))):
        x=14+i*124;w=118;col=(250,84,98) if k<.36 else ((250,196,70) if k<.7 else (76,226,166));v[y+3:y+45,x+3:x+w+3]=(8,4,16);v[y-1:y+42,x-1:x+w+1]=(12,6,22);v[y:y+41,x:x+w]=(30,18,54);v[y:y+2,x:x+w]=col;txt(v,(x+6,y+14),nm,VT(32),(244,232,255),'lm')
        n=12;f=k*n
        for j in range(n):
            xx=x+5+j*9;on=j+.5<f;v[y+28:y+37,xx:xx+7]=col if on else (60,42,92)
            if on:v[y+28:y+30,xx:xx+7]=np.clip(np.array(col)+60,0,255)
        if hi==i and int(t*2)%2==0:v[y-3:y-1,x-3:x+w+3]=(255,226,130);v[y+42:y+44,x-3:x+w+3]=(255,226,130)
# ---------- the thigh, inside
TP=(112,330);AX=np.array([.559,-.829]);TV=BG['tis']['V'];TV2=BG['tis']['V2']
def tissue(t,dep,pl,rel=0.,ooze=1):
    """dep = how far the tip still is from its place (px along the axis), rel = seconds since the push began"""
    im=BG['tis']['im'].copy();s=88-dep
    for i in range(16):P=at(TV,1-((t*.13*(.8+.4*RN[i,2])+RN[i,0])%1));cell(im,8,t,P[0]+(RN[i,1]-.5)*2,P[1]+(RN[i,3]-.5)*16,i*3)
    for i in range(5):P=at(TV2,1-((t*.22+i*.2)%1));cell(im,4,t,P[0],P[1],i)
    x,y=TP[0]+AX[0]*dep,TP[1]+AX[1]*dep
    if rel>0:                      # golden pool between the fibres
        R=46*(1-math.exp(-rel*1.5));n_=kit.noise(H,W,7,5) if False else NZ7;d=np.hypot((XF-TP[0]+6),(YF-TP[1]-6)*1.1)+7*n_;k=(d<R)&(BMK<.60*np.clip(1.5-d/(R+1),0,1));im[k]=u8(im[k]*.35+np.array([250,176,40])*.65)
        for i in range(46):
            a,b,e,f=RN[i];q=rel-1.7*a
            if q<=0:continue
            an=lp(.4,3.6,b);r=(1-math.exp(-q*1.7))*lp(16,62,e);px,py=TP[0]+math.cos(an)*r,TP[1]+math.sin(an)*r*.9
            g=q-.75-.5*f
            if g>0:                # drawn into the vein, then carried off
                u0=.40+.10*b;V=at(TV,u0+.0);kk=ss(g,0,.5);px,py=lp(px,V[0],kk),lp(py,V[1]+(f-.5)*12,kk)
                if g>.5:P=at(TV,u0+(g-.5)*.42);px,py=P[0],P[1]+(f-.5)*12
            sp(im,FI['gold'][(3,4,5.5,4)[i%4]],px,py)
    syrp(im,SDI,SY['dtip'],x,y,pl)
    return im,(x,y)
NZ7=noise(H,W,7,5).astype(np.float32);NZ3=noise(H,W,3,8).astype(np.float32);NZ20=noise(H,W,18,9).astype(np.float32)
def hook(t,o=0.):
    IN=.20;dep=lp(150,88,cl((t+.10)/(IN+.10))**1.5) if t<IN else lp(88,0,ss(t,IN,IN+.22));rel=t-.52
    im,(x,y)=tissue(t,dep,ss(t,.5,2.9),rel);q=t-IN
    if 0<=q<.4:                    # the skin takes the hit
        cx,cy=TP[0]+AX[0]*88,TP[1]+AX[1]*88
        for r in(20+120*q,8+90*q):cv2.ellipse(im,(int(cx),int(cy)),(int(r),int(r*.35)),34,0,360,(255,240,206),2)
        for i in range(10):a=RN[i,0]*6.28;z=q*(60+90*RN[i,1]);sp(im,FI['gold'][2.2],cx+math.cos(a)*z,cy+math.sin(a)*z-20*q,1-q/.4)
    dx,dy=shake(q,8);b=c['but'];kz=keys(t,[(0,(160,250,1.14)),(.55,(150,282,1.24)),(b,(142,306,1.34)),(b+.9,(110,352,1.62)),(c['who'],(70,376,2.0))]);v,p=view(im,kz[0]+dx,kz[1]+dy,kz[2])
    LB(v,t,.06,b-.04,'THE NEEDLE GOES','INTO HER THIGH',None,GOLD);LB(v,t,b,c['who']-.03,'THE MEDICINE',"ISN'T FOR HER",None,GOLD);return v
# ---------- the journey through her
PW=np.array(bez([(152,318),(146,286),(166,262),(158,228),(136,236),(118,236)],60)) if True else 0
NGB=bgd('0a0620 140c34 20164e 32246e 4a3892 6a54b4',7,(118,236,90)).astype(np.uint8)
def who(t):
    q=t-c['who'];im=NGB.copy();motes(im,t,40,10,510,(130,110,200));full(im,FI['ghost']);h=ss(q,0,.62)
    k=np.hypot(XF-118,(YF-236)*.9)<30+3*math.sin(t*6);k&=(BMK<.55*ss(q,.45,.8)*np.clip(1.25-np.hypot(XF-118,YF-236)/34,0,1))&FI['ghost'][1];im[k]=u8(im[k]*.4+np.array([255,190,80])*.62)
    n=int(len(PW)*h);cv2.polylines(im,[PW[:max(2,n)].round().astype(np.int32)],False,(70,20,60),6);cv2.polylines(im,[PW[:max(2,n)].round().astype(np.int32)],False,(206,70,80),3)
    for i in range(16):
        u=h*((t*1.1+i/16)%1);P=at(PW,u);sp(im,FI['gold'][3 if i%3 else 4],P[0],P[1]+1.5*math.sin(i*2+t*8))
    for j in range(2):r=6+((t*1.1+j*.5)%1)*20;cv2.circle(im,(152,318),int(r),(255,206,110),1)
    if q>.5:
        r=int(22+3*math.sin(t*7));cv2.circle(im,(118,236),r+3,(255,226,140),1)
        txt(im,(119,236),'?',VT(48),(255,248,220),'mm',(60,20,40))
    v,p=view(im,*keys(t,[(c['who'],(150,250,1.12)),(c['who']+.25,(150,240,1.14)),(c['she'],(138,232,1.24))]));LB(v,t,c['who']+.04,c['she']-.03,'SO WHO','IS IT FOR?',None,GOLD);return v
# ---------- the ward at night
def hump(x):x=x%1.;return np.exp(-((x-.5)/.13)**2)
def ward(t):
    q=t-c['she'];im=BG['ward'].copy();cn=c['con'];sq=hump(cl((t-cn+.05)/1.35)) if t>cn-.05 else 0.
    x=np.arange(74);T=t-(73-x)*.05;z=np.where(T>cn-.05,hump(np.clip((T-cn+.05)/1.35,0,1)),.06+.03*np.sin(T*5));y=(152-42*z).round().astype(int);cv2.polylines(im,[np.stack([x+219,y],1).astype(np.int32)],False,(120,60,170),3);cv2.polylines(im,[np.stack([x+219,y],1).astype(np.int32)],False,(255,170,220),1)
    r=np.random.default_rng(5)
    k=(((XF-166)/70)**2+((YF-478)/10)**2<1)&(BMK<.6);im[k]=u8(im[k]*.45)
    i=int(t*2.2)%4;i=(0,1,2,1)[i];a,m=FI['her'][i if (t%2.7)>.12 else 3];
    dy=int(round(4*sq));a,m=np.roll(a,(dy-2,14),(0,1)),np.roll(m,(dy-2,14),(0,1));im[m]=a[m]
    if sq>.05:
        for j in range(3):
            r_=20+j*13+8*math.sin(t*9+j);kk=ss(sq,.1+j*.2,.4+j*.2)
            if kk>.3:cv2.ellipse(im,(126,238+dy),(int(r_),int(r_*1.05)),0,110,250,(60,10,40),4);cv2.ellipse(im,(126,238+dy),(int(r_),int(r_*1.05)),0,110,250,(255,120,130),2)
    motes(im,t,26,40,400,(220,190,230),6)
    v,p=view(im,*keys(t,[(c['she'],(150,262,1.12)),(cn-.1,(146,250,1.20)),(cn+.4,(154,206,1.34)),(c['baby'],(144,210,1.42))]))
    LB(v,t,c['she']+.05,cn-.03,'28 WEEKS','PREGNANT',None,VIO);LB(v,t,cn,c['baby']-.03,'CONTRACTIONS','HAVE STARTED',None,RED);return v
# ---------- inside: the baby
def womb(t,sq=0.,gold=0.,drop=0):
    im=FI['wbg'].copy();a,m=FI['wback'];im[m]=a[m]
    for j in range(40):
        p,q,e,z=RN[j];x=int(60+p*180+5*math.sin(t*.7+z*6));y=int(80+q*280+6*math.sin(t*.5+e*6))
        if m[y,x]:im[y,x]=(170,160,240) if j%3 else (230,220,255)
    f=FI['FH'][(0,1,2,3)[int(t*2.6)%4]];b,k=f;dy=int(round(1.6*math.sin(t*1.5)));b,k=np.roll(b,dy,0),np.roll(k,dy,0);k=k&m;im[k]=b[k];full(im,FI['wfront'])
    if sq>0:
        A=np.float32([[1-.05*sq,0,150*.05*sq],[0,1+.012*sq,-230*.012*sq]]);w=cv2.warpAffine(im,A,(W,H),flags=0,borderMode=cv2.BORDER_REPLICATE);im=w
    return im
def notready(t):
    q=t-c['baby'];im=womb(t,.5*hump(cl(q/1.2)));v,p=view(im,*keys(t,[(c['baby'],(146,226,1.9)),(c['baby']+.35,(150,232,1.16)),(c['lungs'],(150,232,1.22))]));bars(v,t,.12,.12,c['baby']+.25);LB(v,t,c['baby']+.05,c['lungs']-.03,'HER BABY',"ISN'T READY",None,RED);return v
WAT=bgd('060a30 0c1450 162276 24389c 3c58bc 5c80d8',9,(120,170,120)).astype(np.uint8)
CH,HD,NV=[np.array(FI[k]) for k in('chest','head','nav')]
LSM={k:rotp(small(OR['ls_'+k],100),8) for k in('stiff','ripe')};BSM=rotp(small(OR['bs'],132),14)
def glassbaby(t,lun=1.,brn=1.,gold=0.,ripe=0.):
    im=WAT.copy();motes(im,t,60,8,512,(150,170,240));i=int(t*2.6)%4;full(im,FI['gb'][i]);dy=0
    br=.4*math.sin(t*2.2)
    if lun>0:
        sp(im,LSM['stiff'],CH[0]+6,CH[1]-2+br,lun)
        if ripe>0:sp(im,LSM['ripe'],CH[0]+6,CH[1]-2+br,ripe)
    if brn>0:sp(im,BSM,HD[0]-4,HD[1]+4,brn)
    return im
def ring(im,x,y,r,t,col=(255,226,130)):cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),t*90,0,300,(20,10,40),4);cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),t*90,0,300,col,2)
def lungs1(t):
    q=t-c['lungs'];im=glassbaby(t,1,.5);ring(im,CH[0]+6,CH[1]-2,lp(110,56,ss(q,0,.4)),t);v,p=view(im,*keys(t,[(c['lungs'],(156,250,1.12)),(c['wet'],(CH[0]+14,CH[1]+4,1.9))]));bars(v,t,.12,.12,hi=0);LB(v,t,c['lungs']+.05,c['wet']-.03,'LOOK AT','HIS LUNGS',None,AQ);return v
LBG=bgd('0a0620 160c34 26164e 3a2468 543888 7658a8',12,(150,250,120)).astype(np.uint8)
LX,LY=0,60
def biglung(t,wet,ripe=0.,ex=0.):
    im=LBG.copy();a,m=OR['l_stiff'];b=OR['l_ripe'][0];A=np.zeros((H,W,3),np.uint8);K=np.zeros((H,W),bool);A[LY:LY+420]=a;K[LY:LY+420]=m
    if ripe>0:B_=np.zeros_like(A);B_[LY:LY+420]=b;k=BMK<ripe;A[k]=B_[k]
    if ex:
        Q=np.float32([[1+.05*ex,0,-150*.05*ex],[0,1+.03*ex,-190*.03*ex]]);A=cv2.warpAffine(A,Q,(W,H),flags=0);K=cv2.warpAffine(K.astype(np.uint8),Q,(W,H),flags=0)>0
    im[K]=A[K];lv=lp(430,176,wet)+3*np.sin(XF/11+t*4)+1.5*np.sin(XF/5-t*6);w=K&(YF>lv)&(YF>170);g=(BMK<.62)&w;im[g]=u8(im[g]*.42+np.array([44,130,220])*.60);e=w&(YF<lv+3);im[e]=(170,226,255)
    for i in range(22):
        x=60+RN[i,0]*180;y=440-((t*26*(.5+RN[i,1])+RN[i,2]*270)%270)
        yy,xx=int(y),int(x)
        if w[yy,xx]:sp(im,FI['h2o'][(2.2,3,4)[i%3]],x+3*math.sin(t*3+i),y)
    return im
def wet(t):
    s=c['stiff'];st=t-s;ex=0
    if st>0:ex=1.1*abs(math.sin(st*7.5))*math.exp(-st*1.2)*(.6 if st<9 else 1)
    im=biglung(t,ss(t,c['wet']-.1,c['wet']+.45),0,ex)
    if st>0:
        for sx in(-1,1):arr(im,150+sx*(128-8*abs(math.sin(st*7.5))),270,-sx,0,1.3,(255,110,110))
    v,p=view(im,*keys(t,[(c['wet'],(150,250,1.3)),(c['wet']+.4,(150,262,1.12)),(c['tiny'],(160,290,1.32))]));bars(v,t,.12,.12,hi=0);LB(v,t,c['wet']+.05,s-.03,"THEY'RE WET",'',None,AQ);LB(v,t,s,c['tiny']-.03,"AND THEY'RE",'STIFF',None,RED);return v
# ---------- the air sacs
SC_=np.array([(80,166,45),(222,154,48),(58,282,50),(150,262,50),(243,274,48),(102,386,52),(204,384,52)],np.float32);DU=[((150,-20),(150,250),13),((150,100),(80,166),10),((150,92),(222,154),10),((150,190),(58,282),10),((150,196),(243,274),10),((150,250),(102,386),11),((150,250),(204,384),11)]
def cap(a,b,r):ax,ay=a;bx,by=b;dx,dy=bx-ax,by-ay;u=np.clip(((XF-ax)*dx+(YF-ay)*dy)/(dx*dx+dy*dy),0,1);return np.hypot(XF-ax-u*dx,YF-ay-u*dy)-r
DUC=np.min([cap(*d) for d in DU],0).astype(np.float32);HY=[np.hypot(XF-x,YF-y).astype(np.float32) for x,y,r in SC_];TH=[np.arctan2(YF-y,XF-x) for x,y,r in SC_];FO=[(.30+.15*np.cos(3*th+i*1.7)+.07*np.cos(5*th+i)).astype(np.float32) for i,th in enumerate(TH)];WO=[(1+.035*np.cos(3*th+i)+.02*np.cos(7*th)).astype(np.float32) for i,th in enumerate(TH)]
NR=np.argmin([h/r for h,(x,y,r) in zip(HY,SC_)],0);ANG=np.choose(NR,TH);SEG=(ANG*4.6/1+NR*.7);SF=(SEG%1).astype(np.float32);SI=np.floor(SEG).astype(int);T2=((SI*2+NR*3)%5==0);IND=DUC<np.min([h-r*.8 for h,(x,y,r) in zip(HY,SC_)],0)
LUTL=hx('5a1c34 8c3448 b8545e d87c78 f0a898 fcd0bc fff0e2');LUT2=hx('0c4a4c 1a7470 34a090 64c8ae a4e8cc e0fcee');LUW=hx('0a2c74 1450a4 2a7ccc 54a8e4 90d0f4 d0f0ff');LUA=hx('3a1226 5a2036 80364a a85460 cc7c78 ecaa98 ffdcc4')
def lut(p,v):return p[np.clip(np.floor(v*len(p)+(BMK-.5)*.9),0,len(p)-1).astype(np.int32)]
WN=(.07*NZ20+.03*NZ3).astype(np.float32);SHD=(.5-.0011*(XF-150)-.0007*(YF-250)).astype(np.float32)
def sacs(t,op,wt,fm,rel=0.,arrows=0.):
    """op open 0..1, wt water 0..1, fm film 0..1, for each of the 7 sacs"""
    im=BG['arr'].copy();d=DUC+2.*(1-np.mean(op))*1.;R=[]
    for i,(x,y,r) in enumerate(SC_):
        o=op[i];s=HY[i]-(r*o*WO[i]+(1-o)*r*FO[i]);h=np.clip(.5+.5*(s-d)/9,0,1);d=s*(1-h)+d*h-9*h*(1-h)
    ins=d<0;W_=np.array(wt,np.float32)[NR];cy=SC_[:,1][NR];rr=SC_[:,2][NR];ow=np.array(op,np.float32)[NR];mw=float(np.mean(wt))
    wv=1.6*np.sin(XF/7+t*5);wat=ins&np.where(IND&(DUC<0),mw>.35,YF+wv>cy+rr*np.maximum(ow,.4)*(1.08-2.16*W_))
    wl=(d>=0)&(d<10);v=.60+(SHD-.5)*.9+.12*np.cos((SF-.5)*6.28)-.028*d+.03*NZ3;c1=lut(LUTL,np.where(wl,v,0));k=wl&~T2;im[k]=c1[k];k=wl&T2;c2=lut(LUT2,np.where(k,v,0));im[k]=c2[k]
    k=wl&((SF<.07)|(SF>.93));im[k]=(74,18,40);nu=((SF-.5)*3.2)**2+((d-5)/3.)**2;k=wl&(nu<.34)&~T2;im[k]=(96,30,96);k=wl&(nu<.16)&~T2;im[k]=(160,96,190);k=wl&T2&(((SF*5+d*.5)%1)<.34)&(d>2)&(d<8);im[k]=(236,255,244)
    k=(np.abs(d)<1.0)|(np.abs(d-10.4)<.9);im[k]=(40,6,26)
    a_=.44+.030*np.clip(-d,0,14)+(SHD-.5)*.8+WN*.5;ca=lut(LUA,np.where(ins,a_,0));k=ins&~wat;im[k]=ca[k]
    if wat.any():w_=.44+.012*np.clip(-d,0,16)+(SHD-.5)*.7+WN+.05*np.sin(YF/6+XF/17+t*3);cw=lut(LUW,np.where(wat,w_,0));im[wat]=cw[wat];e=wat&~np.roll(wat,2,0)&ins;im[e]=(214,244,255)
    F=np.array(fm,np.float32)[NR]
    if F.max()>0:k=ins&(d>-4.2)&(d<-.8)&(BMK<F);im[k]=(206,255,232);k=k&(((ANG*9+t*1.5)%1)<.25);im[k]=(255,255,255)
    if rel>0:
        for i in range(44):
            j=i%7;x,y,r=SC_[j];n=int(RN[i,0]*8);an=None
            for z in range(29):   # a soap-making cell on this sac
                s_=z-14
                if (s_*2+j*3)%5==0:
                    n-=1;an=(s_+.5-j*.7)/4.6
                    if n<0 and abs(an)<3.1:break
            if an is None:continue
            q=(rel*1.1-RN[i,1]*1.1)
            if q<0:continue
            q=q%1.1;o=op[j];R0=r*max(o,.42);z=ss(q,0,.6);rad=lp(R0+5,R0*.55,z);a2=an+.5*math.sin(q*3+i)*z;sp(im,FI['soap'][(3,4,5.5,4)[i%4]],x+math.cos(a2)*rad,y+math.sin(a2)*rad,1-cl((q-.7)/.4))
    if arrows>0:
        for i in range(28):
            j=i%7;x,y,r=SC_[j];q=(t*1.3+RN[i,2])%1;an=RN[i,3]*6.28;rad=r*op[j]+lp(-8,34,q);sp(im,FI['h2o'][(3,4)[i%2]],x+math.cos(an)*rad,y+math.sin(an)*rad,arrows*(1-q*.6))
    return im
SHO=[.05,.22,.12,.0,.30,.18,.36]
def stuck(t):
    a=c['tiny'];s=c['shut'];op=[];wt=[]
    for i in range(7):
        t0=s-.35+SHO[i]*1.6;k=1-ss(t,t0,t0+.16);z=t-t0-.16;b=.05*math.exp(-z*6)*abs(math.sin(z*22)) if z>0 else 0
        if z>.4:                       # tries to open, falls shut again
            g=(z*.62+i*.31)%1;b=.20*math.sin(math.pi*min(1,g/.45))**2 if g<.45 else 0
        op.append(.78*k+.02+b);wt.append(.74 if k>.5 else .95)
    im=sacs(t,op,wt,[0]*7,0)
    if t>c['hasnt']:
        q=t-c['hasnt']
        for i in range(5):z=(q*.7+i*.2)%1;j=(6,5,6,4,3)[i];x,y,r=SC_[j];sp(im,FI['soap'][5.5 if i<2 else 4],x+math.cos(i*2)*22*(1-z*.4),y+math.sin(i*2)*22*(1-z*.4),1-z)
    q=t-s-.05;dx,dy=shake(q,4);kz=keys(t,[(a,(150,262,1.14)),(s,(150,266,1.24)),(c['hasnt'],(150,262,1.36)),(c['hasnt']+.6,(196,380,1.7)),(c['brain'],(198,384,1.85))]);v,p=view(im,kz[0]+dx,kz[1]+dy,kz[2]);bars(v,t,.12,.12,hi=0)
    LB(v,t,a+.05,s-.03,'TINY AIR SACS','',None,AQ);LB(v,t,s,c['hasnt']-.03,'STICK SHUT','',None,RED);LB(v,t,c['hasnt'],c['brain']-.03,'NOT ENOUGH SOAP','TO HOLD THEM OPEN',None,MINT);return v
# ---------- the brain
def brain(t):
    a=c['brain'];q=t-a;fr=int(cl(ss(q,-.1,2.6))*8.99);R=OR['br'][fr];im=NGB2.copy();motes(im,t,44,10,510,(190,130,200));y0=92;k=ss(t,c['deep']-.25,c['deep']+.35)
    b,m=R['b'];vv,vm,pid=R['v'];D=im[y0:y0+300];bm=BMK[y0:y0+300]
    D[vm]=vv[vm];see=(m&vm&(bm<lp(1.01,.16,k)))|(m&~vm&(bm<lp(1.01,.66,k)));D[see]=b[see];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);D[e]=(255,200,226)
    qi,qm=R['q'];pk=qm&(bm<.80*k)
    if pk.any():z=.5+.5*math.sin(t*9);D[pk]=u8(qi[pk]*(1+.22*z)+18*z)
    (X0,Y0),(X1,Y1)=[(q_[0],q_[1]+y0) for q_ in R['p']]
    if t>c['patch']-.05:
        for x,y in((X0,Y0),(X1,Y1)):ring(im,x,y,lp(50,17,ss(t,c['patch']-.05,c['patch']+.25)),t,(255,150,150))
    v,p=view(im,*keys(t,[(a,(150,240,1.12)),(c['deep'],(150,238,1.24)),(c['patch']+.2,(lp(150,(X0+X1)/2,.8),Y0+6,1.9)),(c['thin'],(X0,Y0,3.4))]));bars(v,t,.12,.12,hi=1)
    LB(v,t,a+.05,c['deep']-.03,'NOW HIS BRAIN','',None,VIO);LB(v,t,c['deep'],c['patch']-.03,'DEEP INSIDE','',None,VIO);LB(v,t,c['patch'],c['thin']-.03,'A PATCH OF','NEW VESSELS',None,RED);return v
NGB2=bgd('12061e 200c30 361848 542a62 7a4480 a064a0',15,(150,240,110)).astype(np.uint8)
GB=BG['bed'];GD=GB['D'];GW=GB['w'];GP=GB['P'];GR=GB['R'];LUV=hx('38040e 5c0a18 84141e ac2430 cc3c3c')
STP=[]                                     # where helper cells settle, just outside the vessels
_r=np.random.default_rng(8);_ys,_xs=np.nonzero((GD>17)&(GD<21)&(YF>150)&(YF<470)&(XF>18)&(XF<282));_ix=_r.permutation(len(_ys))
for _j in _ix:
    if all(math.hypot(_xs[_j]-x,_ys[_j]-y)>31 for x,y in STP):STP.append((_xs[_j],_ys[_j]))
    if len(STP)>=26:break
def bed(t,wall=0.,bul=0.,leak=0.,sup=0.):
    im=GB['im'].copy();pu=.5+.5*math.sin(t*8);D=GD-(bul*13)*GW-.5*pu*(1-wall);r=8.;w=lp(1.5,6.2,wall)
    k=D<r+w+1.4;im[k]=(34,2,20);k=D<r+w;v=np.where(k,.74-.11*np.abs(D-r-w*.35)+.05*NZ3,0);pal=hx('7a2c50 b8587c e494a4 ffd0cc fff2ea') if wall<.12 else hx('7a2a20 b4582c e09038 fcc85c fff0b4');c1=lut(pal,v);im[k]=c1[k]
    if 0<wall<1:kk=k&(BMK>wall*1.6);im[kk]=lut(hx('7a2c50 b8587c e494a4 ffd0cc fff2ea'),v)[kk]
    if wall>.35:g=k&(D>r+w*.5)&(D<r+w*.5+1.1);im[g]=(140,70,34)
    k=D<r+.8;im[k]=(44,2,16);k=D<r;c2=lut(LUV,np.where(k,.62-.03*D+.05*NZ3,0));im[k]=c2[k]
    for i,(P,R) in enumerate(zip(GP,GR)):
        n=(13,8,8,8,6,7)[i];s=6 if R>.75 else 4
        for j in range(n):
            u=(t*.16*(.8+.5*RN[i*9+j,0])+j/n)%1;x,y=at(P,u);off=(RN[i*9+j,1]-.5)*9*R+0*bul;cell(im,s,t,x+off*.6,y+off,j*2+i)
    if leak>0:
        d=np.hypot(XF-196,(YF-200)*1.0)+6*NZ7;Rk=34*(1-math.exp(-leak*2.4));k=(d<Rk)&(D>r)&(BMK<.66*np.clip(1.35-d/(Rk+1),0,1))&(GB['d']>0);im[k]=u8(im[k]*.35+np.array([190,30,44])*.65)
        for i in range(26):
            q=leak-.55*RN[i,0]
            if q<0:continue
            an=lp(-2.7,-.45,RN[i,1]);z=(1-math.exp(-q*1.5))*lp(14,78,RN[i,2]);cell(im,6 if i%3 else 4,t,196+math.cos(an)*z,205+math.sin(an)*z,i)
    if sup>0:
        for i,(x,y) in enumerate(STP):
            z=ss(sup,.03*i%.55,.03*i%.55+.42);a=RN[i,3]*6.28;xx,yy=x+math.cos(a)*90*(1-z),y+abs(math.sin(a))*110*(1-z);sp(im,FI['star'][i%6],xx,yy+1.2*math.sin(t*3+i),min(1,z*2.2))
    return im
def thin(t):
    a=c['thin'];r=c['rough'];b=c['bleed'];q=t-r;bu=0
    if q>0:bu=.45*ss(q,0,.3)+.25*abs(math.sin(q*6.5))+.35*ss(t,b-.4,b)
    lk=t-b+.12;im=bed(t,0,bu if lk<0 else lp(bu,.35,ss(lk,0,.4)),max(0,lk*2.4));dx,dy=shake(q%.48,3.2) if 0<q<b-r else shake(lk,5);kz=keys(t,[(a,(196,214,2.3)),(a+.5,(170,240,1.3)),(r,(172,232,1.5)),(b,(190,214,2.0)),(c['so'],(186,196,1.7))]);v,p=view(im,kz[0]+dx,kz[1]+dy,kz[2]);bars(v,t,.12,.12,hi=1)
    if q>0:edge(v,(210,40,60))
    LB(v,t,a+.05,r-.03,'WALLS THIN AS','WET PAPER',None,RED);LB(v,t,r,c['so']-.03,'ONE ROUGH DAY','THEY CAN BLEED',None,RED);return v
# ---------- the steroid sets out
TUN=[(np.hypot(XF-150,YF-250)).astype(np.float32),np.arctan2(YF-250,XF-150).astype(np.float32)]
def tunnel(t):
    """riding along her vein"""
    d,a=TUN;z=60./np.maximum(d,6)+t*3.4;u=a*8/6.283;row=np.floor(z*1.3);uu=u+.5*(row%2);e1=np.abs(uu%1-.5);e2=np.abs((z*1.3)%1-.5);v=.10+.80*np.clip((d-26)/200,0,1)+.05*NZ3-.10*(e1>.45);p=hx('1a0210 3c0820 641430 902a40 bc4c54 dc7a6c f4aa90 ffd8c0');im=lut(p,v).astype(np.uint8);k=(e1>.462)|(e2>.455);im[k]=u8(im[k]*.5);n=((e1*2.0)**2+(e2*2.4)**2<.10)&(d>30);im[n]=u8(im[n]*.55+np.array([110,60,150])*.5);return im
def send(t):
    a=c['so'];im=tunnel(t);q=t-a
    O=[]
    for i in range(34):
        z=((RN[i,0]+t*.62)%1);O.append((z,i))
    for z,i in sorted(O):
        s=z**2.2;an=RN[i,1]*6.28;R=lp(8,230,s)*(.35+.65*RN[i,2]);x,y=150+math.cos(an)*R,250+math.sin(an)*R
        if i%2:sp(im,FI['gold'][2.2 if s<.05 else 3 if s<.12 else 4 if s<.25 else 5.5 if s<.5 else 8],x,y)
        else:cell(im,4 if s<.10 else 6 if s<.25 else 8 if s<.5 else 11,t,x,y,i)
    v,p=view(im,150+6*math.sin(t*3),250+5*math.cos(t*2.3),lp(1.5,1.16,ss(q,0,.6)));bars(v,t,.12,.12);LB(v,t,a+.05,c['cross_']-.03,'SO WE SEND','A STEROID',None,GOLD);return v
VL=BG['vil'];VLP=VL['LP'];FTOP=((44,196,40),(152,140,47),(262,226,42))
def placenta(t):
    a=c['cross_'];im=VL['im'].copy();d=VL['d']
    for i in range(18):                    # her red cells stay outside
        x=(RN[i,0]*340+t*46*(.6+.6*RN[i,1]))%340-20;y=24+RN[i,2]*150+6*math.sin(t*2+i);yy=int(cl(y,0,519));xx=int(cl(x,0,299))
        if d[yy,xx]<14:y-=(14-d[yy,xx])
        if d[int(cl(y,0,519)),xx]<11:continue
        cell(im,11,t,x,y,i*2)
    for j,P in enumerate(VLP):
        for i in range(11):x,y=at(P,(t*.17+i/11)%1);cell(im,6,t,x,y,i,'rbd')
    for i in range(40):
        j=(1,1,0,2,1)[i%5];x0,tt,r=FTOP[j];an=lp(-2.7,-.45,RN[i,0]);q=(t-a+.45-1.25*RN[i,1])/.95
        if q<0:continue
        ex,ey=x0+math.cos(an)*(r+8),tt+r+math.sin(an)*(r+8);sx,sy=ex+(RN[i,2]-.7)*170,ey-150-60*RN[i,3];P=VLP[j];Q=P[int(lp(46,94,(an+2.7)/2.25))]
        if q<.45:k=ss(q,0,.45);x,y=lp(sx,ex,k),lp(sy,ey,k)
        elif q<.8:
            k=(q-.45)/.35;x,y=lp(ex,Q[0],k),lp(ey,Q[1],k)
            if k<.7:cv2.circle(im,(int(x),int(y)),8,(255,240,190),1)
        else:x,y=at(P,lp(46,94,(an+2.7)/2.25)/139+(q-.8)*.40)
        sp(im,FI['gold'][4 if i%3 else 5.5],x,y)
    v,p=view(im,*keys(t,[(a,(150,120,1.16)),(a+.6,(150,190,1.3)),(c['tells'],(152,250,1.6))]));bars(v,t,.12,.12);LB(v,t,a+.05,c['tells']-.03,'IT CROSSES','THE PLACENTA',None,GOLD);return v
CRD=np.array(bez([(300,40),(262,70),(250,150),(214,190),tuple(NV)],40));G1=np.array(bez([tuple(NV),(150,200),(136,216),tuple(CH+np.array([6,-2]))],30));G2=np.array(bez([tuple(NV),(150,240),(150,320),tuple(HD+np.array([-4,4]))],40))
def tells(t):
    a=c['tells'];q=t-a;k=ss(q,.25,1.1);im=WAT.copy();motes(im,t,60,8,512,(150,170,240));P=[CRD.round().astype(np.int32)];i=int(t*2.6)%4
    cv2.polylines(im,P,False,(40,20,60),19);cv2.polylines(im,P,False,(196,150,190),15);cv2.polylines(im,P,False,(236,206,226),9);cv2.polylines(im,P,False,(180,70,100),4)
    full(im,FI['gb'][i]);sp(im,LSM['stiff'],CH[0]+6,CH[1]-2);sp(im,LSM['ripe'],CH[0]+6,CH[1]-2,k);sp(im,BSM,HD[0]-4,HD[1]+4)
    for (x,y),r in((CH+np.array([6,-2]),64),(HD+np.array([-4,4]),66)):d=np.hypot(XF-x,YF-y);g=(BMK<.42*k*np.clip(1.2-d/r,0,1));im[g]=u8(im[g]*.6+np.array([255,206,100])*.45)
    for i in range(18):
        z=(t*.9+i/18)%1;x,y=at(CRD,z);sp(im,FI['gold'][4],x+2*math.sin(i),y+2*math.cos(i*2))
    for G in(G1,G2):
        for i in range(12):
            z=(t*.9+i/12)%1
            if z<k*1.2:x,y=at(G,z);sp(im,FI['gold'][3 if i%2 else 4],x,y)
    r=(q*150)%200
    if q>.35:cv2.circle(im,(155,250),int(40+(q-.35)*230),(255,226,150),2)
    v,p=view(im,*keys(t,[(a,(196,176,1.6)),(a+.7,(152,244,1.14)),(c['make'],(140,250,1.3))]));bars(v,t,lp(.12,.2,k),lp(.12,.2,k));LB(v,t,a+.05,c['make']-.03,'IT TELLS HIS BODY','TO GROW UP',None,GOLD);return v
# ---------- the work gets done
ORD=[1,3,0,4,2,6,5]
def make(t):
    a=c['make'];dr=c['drain'];e=c['ves'];op=[0]*7;wt=[0]*7;fm=[0]*7
    for n,j in enumerate(ORD):t0=a+.30+n*.15;f=ss(t,t0,t0+.30);o=ss(t,t0+.16,t0+.48);op[j]=.04+.92*o+(.03*math.sin(t*3+j) if o>.9 else 0);fm[j]=f;wt[j]=1-.94*ss(t,t0+.40,t0+1.0)
    im=sacs(t,op,wt,fm,max(.01,t-a+.35),ss(t,a+.8,dr))
    for i in range(12):
        z=(t-a)*1.5-i*.05
        if z<1:x,y,r=SC_[i%7];an=i*2.2;sp(im,FI['gold'][4],x+math.cos(an)*lp(110,r+8,cl(z)),y+math.sin(an)*lp(110,r+8,cl(z)))
    v,p=view(im,*keys(t,[(a,(150,250,1.6)),(a+.5,(150,262,1.3)),(e,(150,266,1.13))]));bars(v,t,lp(.20,.58,ss(t,a+.2,e)),.2,hi=0);LB(v,t,a+.05,dr-.03,'THE LUNGS','MAKE THEIR SOAP',None,MINT);LB(v,t,dr,e-.03,'AND START','TO DRAIN',None,AQ);return v
def strong(t):
    a=c['ves'];s=c['strong'];k=ss(t,a+.45,s+.45);im=bed(t,k,.22*(1-k),0,cl((t-a)/1.25));
    for i in range(14):
        z=cl((t-a)*1.4-.03*i);x,y=STP[i%len(STP)];sp(im,FI['gold'][4],lp(x+60,x,z),lp(y-150,y,z),1-cl((t-a-.7-.03*i)/.3))
    v,p=view(im,*keys(t,[(a,(182,216,1.8)),(s,(160,270,1.22)),(c['two'],(168,262,1.40))]));bars(v,t,.58,lp(.2,.58,ss(t,a+.3,s+.4)),hi=1);LB(v,t,a+.05,s-.03,'FRAGILE VESSELS','',None,RED);LB(v,t,s,c['two']-.03,'GET A','STRONGER WALL',None,GOLD);return v
# ---------- two doses, one day apart
def two(t):
    a=c['two'];b=c['apart'];q=t-a;L=c['ifw']-a;day=ss(t,b-.05,b+.62);nt=ss(t,b+.05,b+.32)*(1-ss(t,b+.42,b+.70));A,B=BG['sky'];k=BMK<nt;im=np.where(k[...,None],A,B).astype(np.uint8) if 0<nt<1 else (A if nt>=1 else B).copy()
    # sun, moon, sun: one full turn over the ledge
    for off,col,ol in((0,(255,236,150),(230,130,60)),(.5,(236,236,255),(120,110,180)),(1.,(255,236,150),(230,130,60))):
        u=(day-off)*2+.5
        if 0<=u<=1:x,y=lp(10,290,u),lp(330,96,math.sin(u*math.pi));cv2.circle(im,(int(x),int(y)),21,ol,-1);cv2.circle(im,(int(x),int(y)),17,col,-1)
    im[389:]=np.where((BMK<nt)[...,None],A,B)[389:]
    for j,(x,t0) in enumerate(((82,a+.05),(218,b+.42))):
        z=t-t0;y=lp(10,395,cl(z/.22)**2) if z<.22 else 395-7*abs(math.sin((z-.22)*16))*math.exp(-(z-.22)*9)
        if z<0:continue
        k=(((XF-x)/34)**2+((YF-402)/6)**2<1)&(BMK<.6);im[k]=u8(im[k]*.4)
        syrp(im,SUP,SY['utip'],x,y-8+3*math.sin(t*2.4+j*2),0)
    if day>.02:
        n=max(2,int(40*day));P=np.array([(lp(96,204,u),150-34*math.sin(u*math.pi)) for u in np.linspace(0,day,n)]).round().astype(np.int32);cv2.polylines(im,[P],False,(24,8,40),8);cv2.polylines(im,[P],False,(255,206,90),4)
        if day>.95:arr(im,203,151,.6,1,1.,(255,206,90))
    v,p=view(im,150,lp(262,256,ss(q,0,L)),lp(1.12,1.17,ss(q,0,L)))
    if day>.15:
        h=int(round(24*day));x,y=p(150,166);v[y-3:y+33,x-42:x+42]=(14,8,30);v[y-1:y+31,x-40:x+40]=(44,26,84);txt(v,(x,y+15),'%d H'%h,VT(32),(255,226,130),'mm')
    LB(v,t,a+.05,b-.03,'TWO INJECTIONS','',None,GOLD);LB(v,t,b,c['ifw']-.03,'A DAY APART','',None,GOLD);return v
def chipx(v,x,y,s,ok,col=(30,190,140)):
    f=VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+44;v[y-2:y+34,x-2:x+w+2]=(14,8,26);v[y:y+32,x:x+w]=(240,234,250);txt(v,(x+8,y+16),s,f,(30,20,50),'lm');tick(v,x+w-28,y+11,ok,col)
def iff(t):
    a=c['ifw'];b=c['inf'];q=t-a;sq=hump((q/1.15)%1);im=womb(t,sq)
    m=FI['wback'][1]
    if q>.1:
        e=RIM&(BMK<.75)&(((ANGW*9+t*1.2)%1)<.6);im[e]=(190,226,255)
    if sq>.3:
        for x,y,dx in((24,180,1),(276,200,-1),(30,290,1),(262,306,-1)):arr(im,x+dx*8*sq,y,dx,.1,1.1,(255,120,120))
    v,p=view(im,*keys(t,[(a,(150,232,1.3)),(a+.4,(150,232,1.13)),(c['drug'],(150,232,1.17))]))
    if t>a+.05:chipx(v,14,int(lp(-40,28,ss(t,a+.05,a+.22))),'WATERS INTACT',cl((t-a-.78)/.16))
    if t>b:chipx(v,14,int(lp(-40,68,ss(t,b,b+.17))),'NO INFECTION',cl((t-b-.55)/.16))
    LB(v,t,a+.05,b-.03,"IF THE WATERS","HAVEN'T BROKEN",None,AQ);LB(v,t,b,c['drug']-.03,"AND THERE'S","NO INFECTION",None,MINT);return v
_m=FI['wback'][1];RIM=_m&~(cv2.erode(_m.astype(np.uint8),np.ones((5,5)))>0);ANGW=np.arctan2(YF-218,XF-150)
SEA=bgd('0c0628 180c40 281860 40288a 6446b0 9470d0',19,(150,150,120)).astype(np.uint8);SF_=hx('2a0a3a 5a1650 902a64 c84870 f07884 ffb49c ffe4c8')
HND=cv2.rotate(np.dstack([HN['soft']['im'],HN['soft']['m']*255]).astype(np.uint8),cv2.ROTATE_180);HND=np.concatenate([np.repeat(HND[2:3],200,0),HND[2:]])
def waves(t):
    a=c['drug'];s=c['slow'];b=c['buy'];k=ss(t,s-.15,s+.85);im=SEA.copy();im[::26]=u8(im[::26]*.7+np.array([90,60,150])*.35);im[:,::26]=u8(im[:,::26]*.7+np.array([90,60,150])*.35)
    amp=lp(150,14,k);ph=t*lp(1.0,.35,k)*1.0;x=np.arange(W);y0=372
    for lay,(oa,off,dk) in enumerate(((.72,.5,.55),(1.,0.,1.))):
        h=y0-lay*0+(1-lay)*-10-amp*oa*np.exp(-(((x/150.-ph+off)%1-.5)/.17)**2)-3*np.sin(x/13.+t*4);d=YF-h[None];g=np.gradient(h)[None];m=d>0;v_=.72-.0052*np.clip(d,0,140)-np.clip(g*.16,-.22,.22)+.04*np.sin(d/5.+XF/30)+.03*NZ3;cc=lut(SF_,np.where(m,v_,0));im[m]=u8(cc[m]*dk);e=np.abs(d)<2.2;im[e]=(255,236,220) if lay else (200,120,150)
    top=y0-amp-4
    for i in range(26):                    # the second drug: violet beads raining on the waves
        q=(t-a+.2-RN[i,0]*.9)*1.25
        if 0<q<1.3:x_=20+RN[i,1]*260;sp(im,FI['blue'][(4,5.5)[i%2]],x_,lp(-20,y0-amp*.5,min(1,q)),1-cl((q-1)/.3))
    hy=lp(-260,top-74,ss(t,s-.45,s-.05));sp(im,HND,150+3*math.sin(t*2),hy-66+4*math.sin(t*5)*(1-k)) if t>s-.5 else None
    if t>b-.05:
        z=ss(t,b-.05,b+.12);R=int(44*z);tt=cl((t-b)/(c['late']-b-.05));cx,cy=226,150
        if R>4:
            cv2.circle(im,(cx,cy),R+4,(16,6,34),-1);cv2.circle(im,(cx,cy),R+2,(255,206,90),-1);cv2.circle(im,(cx,cy),R-1,(250,244,232),-1)
            if tt>.01:cv2.ellipse(im,(cx,cy),(R-3,R-3),-90,0,360*tt,(250,190,70),-1)
            for i in range(12):an=i*math.pi/6;cv2.line(im,(int(cx+math.sin(an)*(R-8)),int(cy-math.cos(an)*(R-8))),(int(cx+math.sin(an)*(R-3)),int(cy-math.cos(an)*(R-3))),(40,20,70),2)
            for L,w_,sp_ in((R*.72,3,2),(R*.48,4,1)):an=tt*6.283*sp_;cv2.line(im,(cx,cy),(int(cx+math.sin(an)*L),int(cy-math.cos(an)*L)),(40,20,70),w_)
            cv2.circle(im,(cx,cy),4,(224,60,80),-1)
    v,p=view(im,*keys(t,[(a,(150,250,1.12)),(b,(150,256,1.14)),(c['late'],(152,240,1.18))]));LB(v,t,a+.05,s-.03,'ANOTHER DRUG','',None,VIO,34);LB(v,t,s,b-.03,'CAN SLOW THE','CONTRACTIONS',None,VIO,34);LB(v,t,b,c['late']-.03,'AND BUY US','THAT TIME',None,GOLD,34);return v
# ---------- too late?
def late(t):
    a=c['late'];n=c['no'];h=c['hours'];k=ss(t,n-.1,c['btw']+.1);op=[0]*7;wt=[0]*7;fm=[0]*7
    for i,j in enumerate(ORD):
        t0=a+.55+i*.42;o=ss(t,t0,t0+.4);z=((t-a)*.6+i*.31)%1;op[j]=max(.04+.18*(math.sin(math.pi*z/.45)**2 if z<.45 else 0)*(1-o),.95*o);fm[j]=ss(t,t0-.3,t0+.1);wt[j]=1-.9*ss(t,t0+.2,t0+.8)
    im=sacs(t,op,wt,fm,max(.01,t-a),ss(t,h,h+.5));v,p=view(im,*keys(t,[(a,(150,262,1.14)),(h,(150,262,1.18)),(c['btw'],(172,230,1.5))]));bars(v,t,lp(.12,.42,ss(t,a+.45,c['btw'])),lp(.12,.26,ss(t,a+.8,c['btw'])),hi=0)
    if t<h+.1:
        b=card(v,t-a-.04,"IT'S","TOO LATE",170);cross(v,t-n,*b) if t>n else None
    LB(v,t,h+.05,c['btw']-.03,'EVEN HOURS','CAN HELP',None,GOLD);return v
def ruler(v,t,t0,mk):
    y=int(lp(-100,34,ss(t,t0,t0+.2)));x0,x1=14,VW-14;h=88
    if y<0:return
    v[y+4:y+h+4,x0+4:x1+4]=(8,4,16);v[y-2:y+h+2,x0-2:x1+2]=(18,10,30);v[y:y+h,x0:x1]=(238,230,250);f=lambda w:int(x0+14+(w-20)/20*(x1-x0-28));g=ss(t,t0+.25,t0+.75);a,b=f(24),f(lp(24,34,g))
    txt(v,(x0+8,y+15),'WEEKS',VT(32),(60,40,96),'lm');v[y+30:y+50,f(20):f(40)]=(196,184,216);v[y+30:y+50,a:b+1]=(40,190,150);v[y+30:y+33,a:b+1]=(140,240,200)
    for w in range(20,41):x=f(w);l=20 if w in(24,34) else 12 if w%5==0 else 7;v[y+50-l:y+50,x:x+1+(w in(24,34))]=(30,18,50)
    for w in(24,34):
        if w==24 or g>.95:txt(v,(f(w),y+68),str(w),VT(48),(16,130,104),'mm')
    if mk:x=f(mk);p=[np.array([(x,y+32),(x-8,y+20),(x+8,y+20)],np.int32)];cv2.polylines(v,p,True,(30,10,40),4);cv2.fillPoly(v,p,(255,190,60))
def window(t):
    a=c['btw'];d=c['dont'];im=womb(t,0) if t<d else None
    if t<d:
        v,p=view(im,*keys(t,[(a,(150,240,1.24)),(d,(150,222,1.14))]));ruler(v,t,a+.02,lp(24,28,ss(t,a+.1,a+.6))+.12*math.sin(t*4));LB(v,t,a+.05,d-.03,'24 TO 34 WEEKS','',None,MINT);return v
    z=t-d;im=BG['ward'].copy();k=(((XF-196)/70)**2+((YF-478)/10)**2<1)&(BMK<.6);im[k]=u8(im[k]*.45);a_,m=FI['her'][(0,1,2,1)[int(t*2.2)%4]];a_,m=np.roll(a_,40,1),np.roll(m,40,1);im[m]=a_[m]
    y=lp(-60,338,ss(z,.02,.24))+3*math.sin(t*3);syrp(im,SUP,SY['utip'],70,y,0)
    for j in range(3):
        q=((z-.2)*1.8+j*.33)%1
        if z>.26:sp(im,FI['gold'][4],70,y+4+50*q,1-q)
    v,p=view(im,*keys(t,[(d,(150,250,1.12)),(c['need'],(140,240,1.2))]));LB(v,t,d,c['need']-.03,"DON'T","PUT IT OFF",None,RED);return v
# ---------- the end
def need(t):
    a=c['need'];q=t-a;L=c['he']-a;h=L/2;j=0 if q<h else 1;z=q-j*h;dep=lp(130,0,ss(z,-.02,.20)) if z<h*.72 or j else lp(0,130,ss(z,h*.72,h));im,_=tissue(t,dep,ss(z,.2,h*.75 if not j else h*1.1),max(0,q-.2));dx,dy=shake(z-.12,5);v,p=view(im,lp(150,146,q/L)+dx,lp(272,286,q/L)+dy,lp(1.14,1.22,q/L))
    for i in range(2):
        t0=a+i*h+.12;y=int(lp(-40,30,ss(t,t0-.12,t0+.04)))
        if y>0:x=14+i*124;chipx(v,x,y,'DOSE %d'%(i+1),cl((t-t0-.05)/.14))
    LB(v,t,a+.05,c['he']-.03,'TWO NEEDLES','IN HER THIGH',None,GOLD);return v
IN=BG['inc']
def lie(q,sc,ang):
    a,m=q;s=np.dstack([a,m*255]).astype(np.uint8);A=cv2.getRotationMatrix2D((150,255),ang,sc);return cv2.warpAffine(s,A,(W,H),flags=0)
LIE=[lie(q,s,-58) for q in FI['nb'] for s in(.74,.755,.77)]
def born(t):
    a=c['he'];f=c['first'];q=t-a
    if t<f-.02:
        im=IN['im'].copy();i=int(cl(.5-.5*math.cos(t*5))*2.99)+3;s=LIE[i];k=s[...,3]>0;ky=np.roll(k,(38,0),(0,1));kk=ky;im[kk]=np.roll(s[...,:3],(38,0),(0,1))[kk];im[IN['fm']]=IN['fr'][IN['fm']]
        x=np.arange(74);y=(418-10*np.sin((x/74*2+t*1.1)*6.28)).round();cv2.polylines(im,[np.stack([x+52,y],1).astype(np.int32)],False,(110,240,190),2);v,p=view(im,*keys(t,[(a,(150,250,1.12)),(f,(160,262,1.5))]))
        bars(v,t,.95,.95);LB(v,t,a+.05,LOOP-.03,'AND HE TAKES','HIS FIRST BREATH',None,MINT);return v
    z=t-f;br=ss(z,0,.45)*(1-ss(z,.62,1.1));im=IN['im'].copy();im=u8(cv2.resize(cv2.resize(im[40:360],(38,65),interpolation=cv2.INTER_AREA),(W,H),interpolation=0));m,k=FI['face'][int(round(br*3))];S_=1+.028*br;A=np.float32([[S_,0,150-150*S_],[0,S_,120-120*S_+20-3*br]]);aa=cv2.warpAffine(m,A,(W,H),flags=0);mm=cv2.warpAffine(k.astype(np.uint8),A,(W,H),flags=0)>0;im[mm]=aa[mm]
    z2=(z-.60)/.8                        # his breath mists the clear wall
    if 0<z2<1:R_=lp(8,46,ss(z2,0,.8));k=(np.hypot((XF-118+34*z2)*1.0,(YF-250+8*z2)*1.5)+4*NZ7<R_)&(BMK<.55*(1-z2)**.7);im[k]=u8(im[k]*.35+np.array([240,246,255])*.65)
    v,p=view(im,*keys(t,[(f,(146,190,1.45)),(DUR,(146,230,1.12))]));bars(v,t,.95,.95);LB(v,t,a+.05,LOOP-.03,'AND HE TAKES','HIS FIRST BREATH',None,MINT);return v
def frame(t):
    t=float(t)
    if t>=LOOP:
        im,_=tissue(t,lp(150,142,ss(t,LOOP,DUR)),0,0);v,_=view(im,160,250,1.14)
    else:
        for a,fn in SC:
            if t<a:break
            g=fn
        v=g(t)
    return cuts(v,t,C,CUTS)
SC=[(-9,hook),(c['who'],who),(c['she'],ward),(c['baby'],notready),(c['lungs'],lungs1),(c['wet'],wet),(c['tiny'],stuck),(c['brain'],brain),(c['thin'],thin),(c['so'],send),(c['cross_'],placenta),(c['tells'],tells),(c['make'],make),(c['ves'],strong),(c['two'],two),(c['ifw'],iff),(c['drug'],waves),(c['late'],late),(c['btw'],window),(c['need'],need),(c['he'],born)]
if __name__=='__main__':
    if sys.argv[1]=='time':
        import time
        for a,fn in SC:t=max(0,a)+.6;fn(t);z=time.time();[frame(t+i*.03) for i in range(4)];print(fn.__name__,round((time.time()-z)*250),'ms')
    else:main('twodoses',frame,DUR,sys.argv)
