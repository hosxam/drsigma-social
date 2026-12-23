"""stage pieces: dawn waterfront, calendar window, lining with its glands, colon map, scope"""
import sys;sys.path.insert(0,'/home/claude/px/vid/quietpatch');sys.path.insert(0,'/home/claude/px')
from kit import *
HERE='/home/claude/px/vid/quietpatch/'
pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
X,Y=X_,Y_;TL=np.tile(B8+.5,(140,140));R0=TL[:H,:W]
def cache(n,f):
    p=HERE+f'a/{n}.pkl'
    if not os.path.exists(p):pickle.dump(f(),open(p,'wb'),4)
    return pickle.load(open(p,'rb'))
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
# ---------------------------------------------------------------- dawn waterfront
HZ=318
SKYP=hx('163a5c 1f5674 34748a 5c949a 94b0a2 ccc49c f0ca8c fcb678 fc9c70')
def _sky():
    v=.06+.86*(Y/250.)**1.25+.03*noise(H,W,22,3)+.05*noise(H,W,9,5)*(Y>60);g=np.exp(-((X-206)**2+(Y-196)**2)/9000.);im=ramp(np.clip(v,0,.99),SKYP,.9)
    c=noise(H,W,34,8)+.5*noise(H,W,9,2)+.0*Y;k=(np.sin(Y*.13+c*1.4)>.62)&(Y<215)&(R0<.55);im[k]=np.clip(im[k]*.55+np.array([255,196,160])*.45,0,255)
    k=R0<g*.85;im[k]=np.clip(im[k]*.35+np.array([255,232,170])*.68,0,255);d=np.hypot(X-206,Y-196);im[d<21]=(255,214,130);im[d<19]=(255,244,200);return im.astype(np.uint8)
def _city():
    L=700;im=np.zeros((130,L,3),np.uint8);m=np.zeros((130,L),bool);r=np.random.default_rng(7);x=0
    for lay,(col,lit) in enumerate((((112,120,140),(150,150,160)),((66,84,112),(255,206,130)))):
        x=0
        while x<L:
            w=int(r.integers(12,30));h=int(r.integers(18,66 if lay else 88)*(1. if r.random()<.7 else 1.35));y0=max(2,130-h);k=int(r.integers(4));im[y0:,x:x+w]=col;m[y0:,x:x+w]=True;im[y0:,x:x+2]=tuple(min(255,c+34) for c in col);im[y0:,min(L-1,x+w-2):x+w]=tuple(int(c*.75) for c in col)
            if k==0 and x+w+12<L:
                for j in range(8):a=max(0,y0-j);im[a,x+w//2-(8-j)//2:x+w//2+(8-j)//2+1]=col;m[a,x+w//2-(8-j)//2:x+w//2+(8-j)//2+1]=True
            if k==1 and y0>16 and x+w<L:im[y0-14:y0,x+w//2]=col;m[y0-14:y0,x+w//2]=True
            if k==2:
                for j in range(6):im[max(0,y0-j),x:x+w-j*3]=col;m[max(0,y0-j),x:x+max(0,w-j*3)]=True
            for yy in range(y0+5,128,5):
                for xx in range(x+4,x+w-3,4):
                    if r.random()<(.30 if lay else .12):im[yy:yy+2,xx:xx+2]=lit
            x+=w+int(r.integers(-3,9))
    return im,m
SKY=cache('c_sky',_sky);CIM,CMK=cache('c_city',_city)
def _palm(s=1.,seed=1):
    h,w=250,170;im=np.zeros((h,w,3),np.uint8);r=np.random.default_rng(seed);I,d=ID_(im);x0=85
    for y in range(80,250):
        x=x0+6*math.sin((y-80)/90.);ww=3+ (y-80)//60+(1 if (y//5)%2 else 0);d.line((x-ww,y,x+ww,y),fill=(60,34,40) if (y%5) else (34,16,28));d.line((x-ww,y,x-ww+2,y),fill=(170,104,80))
    im=np.array(I)
    for i,a in enumerate(np.linspace(-200,20,13)):
        a=math.radians(a+r.uniform(-6,6));L=r.uniform(58,74);p0=np.array([x0,80.]);P=[p0+np.array([math.cos(a)*L*u,math.sin(a)*L*u*.8+46*u*u]) for u in np.linspace(0,1,18)]
        for u,(px,py) in zip(np.linspace(0,1,18),P):
            l=16*math.sin(math.pi*min(1,u*.9+.1))
            for sg in(-1,1):
                q=(int(px+sg*l*.35*abs(math.sin(a))+math.cos(a)*5),int(py+l*.75));c=[(14,52,50),(22,78,64),(40,108,76),(86,142,84)][int(r.integers(4))] if sg>0 else (14,52,50);cv2.line(im,(int(px),int(py)),q,c,1)
        cv2.polylines(im,[np.array(P).round().astype(np.int32)],False,(120,160,96),1)
    return im,im.any(-1)
PALM=cache('c_palm',lambda:[_palm(1,1),_palm(1,5)])
GT=noise(256,1024,1.1,5)*.5+noise(256,1024,6,6)*.5;DP=(np.arange(HZ,H)-HZ)/(H-HZ);NS=noise(80,512,2,9)
PV=hx('3a2434 54344a 744a5a 966668 b4826e cca07e e2bf98 f2dcba')
def front(t,s,dim=0.):
    """s = pixels run"""
    im=SKY.copy();o=int(s*.05)%700;xx=(np.arange(W)+o)%700;c=CIM[:,xx];m=CMK[:,xx];b=im[128:258];b[m]=c[m]
    # sea
    y0=256;yy=np.arange(y0,HZ+2);v=.42-.30*(yy-y0)/70.;sx=(np.arange(W)+int(s*.12))%512;n=NS[((yy-y0)[:,None]+int(t*5))%80,(sx[None]+(np.sin(yy*.8+t*2)*3).astype(int)[:,None])%512];gl=np.exp(-((np.arange(W)-206)/(16+.9*(yy[:,None]-y0)))**2)
    q=ramp(np.clip(v[:,None]+.10*n+.42*gl*(.5+.5*(n>.1)),0,.99),hx('10304a 1a4a64 2c6c80 4c9094 8cb4a0 e0ce9c ffe6b0 fffae0'),.9);im[y0:HZ+2]=q
    # palms and lamp posts, nearer = faster
    for i in range(3):
        x=((i*260+70-s*.55)%780)-120;a,mm=PALM[i%2]
        if x<W+90:put(im,a,mm,x+0,206+ (i%2)*8,1.)
    # railing
    k=slice(HZ-34,HZ+4);im[HZ-35:HZ-34]=(60,50,70)
    for y,h,c_ in((HZ-34,4,(226,232,236)),(HZ-22,2,(170,184,196)),(HZ-12,2,(170,184,196))):im[y:y+h]=c_;im[y+h]=(50,46,66)
    for x in range(-int(s)%46-46,W,46):
        if x+5>0:a=max(0,x);im[HZ-38:HZ+4,a:x+6]=(226,232,236);im[HZ-38:HZ+4,max(0,x+4):x+6]=(134,150,168);im[HZ-38:HZ+4,max(0,x+6):x+7]=(44,40,60)
    # paving
    z=.42+.80*DP;xw=(np.arange(W)[None]-150)/z[:,None]+s;row=np.arange(H-HZ);tx=GT[np.minimum(255,(DP*200/(.3+DP)).astype(int))[:,None],(xw*.9).astype(int)%1024];rr=(DP*200/(.3+DP)/22);jt=(np.abs((rr%1)-.02)<.05)[:,None]|(np.abs(((xw/58.+.5*(np.floor(rr)%2)[:,None])%1)-.5)>.485)
    v=.60+.10*tx-.20*DP[:,None]+.10*((np.floor(xw/58.+.5*(np.floor(rr)%2)[:,None])+np.floor(rr)[:,None])%3==0)-.20*jt+.12*np.exp(-((X_[HZ:]-206)/60)**2);g=ramp(np.clip(v,0,.99),PV,.8)
    lane=(row>60)&(row<72);dash=((xw/90.)%1<.6);kk=lane[:,None]&dash&(TL[HZ:H,:W]<.86);g[kk]=(244,240,226);im[HZ+3:]=g[3:];im[HZ+3:HZ+7]=(im[HZ+3:HZ+7]*.5).astype(np.uint8)
    return im
def shadow(im,x,y,rx,ry,k=.5):q=(((X_-x)/rx)**2+((Y_-y)/ry)**2<1)&(R0<.85);im[q]=(im[q]*k).astype(np.uint8)
def streaks(im,t,n=16,seed=3):
    r=np.random.default_rng(seed)
    for i in range(n):
        y=int(r.uniform(330,510));l=r.uniform(20,60);x=W+80-((t*r.uniform(420,760)+r.uniform(0,900))%(W+180));cv2.line(im,(int(x),y),(int(x+l),y),(255,232,196),1)
    for i in range(14):
        x=int((r.uniform(0,W)-t*r.uniform(30,90))%W);y=int(r.uniform(60,300)+4*math.sin(t*3+i));im[y,x]=(255,246,214)
def outl(im,m,x,y,sc=1.):put(im,np.zeros(m.shape+(3,),np.uint8)+np.array([16,8,18],np.uint8),cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,x,y,sc)
# ---------------------------------------------------------------- man
WIDE,MID,MIDC,STAND,STANDC=[pk(n) for n in('wide','mid','midc','stand','standc')]
SPS=2.55
fr=lambda t:int(((t*SPS/2.)%1)*14)
def ghost(a,m):
    l=(a@np.array([.3,.59,.11]))/255.;q=ramp(np.clip(.06+.62*l,0,.99),hx('04101e 08203a 0c345a 145080 2474a6 4aa0c8 8accE4'.lower()),.8);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);q[e]=(130,220,250);return q.astype(np.uint8)
G_MID=cache('g_mid',lambda:[ghost(d['im'],d['m']) for d in MID]);G_ST=cache('g_st',lambda:[ghost(d['im'],d['m']) for d in STAND])
def _cc(L):
    o=[]
    for d in L:ys,xs=np.nonzero(d['m']);o.append((xs.min()*.5+xs.max()*.5,ys.min()*.62+ys.max()*.38))
    return np.array(o)
CC_M,CC_S=_cc(MIDC),_cc(STANDC)
RED_H=(196,38,54)
def recol(a,pal,g=1.):l=(a@np.array([.36,.5,.14]))/255.;return ramp(np.clip(l*g,0,.99),pal,.6).astype(np.uint8)
INFP=hx('30040a 5c0812 8c0e1a b81c22 dc3428 f05a3c fc8258 ffaa80 ffd0a8 ffecd0')
def window(im,x,y,k,inner,title='TODAY',w=150,h=190):
    """calendar page used as a window: k 0..1 snaps open (drops from the rings). inner = canvas-size picture shown through it"""
    if k<=0:return
    hh=max(4,int(h*k));x0=int(x-w/2);y0=int(y-h/2)-14;x1,y1=x0+w,y0+hh
    a,b,c_,d=max(0,x0),min(W,x1),max(0,y0),min(H,y1)
    s=im[c_+6:min(H,d+6),a+6:min(W,b+6)];s[:]=(s*.5).astype(np.uint8);cv2.rectangle(im,(x0-2,y0-2),(x1+1,y1+1),(18,10,20),-1);cv2.rectangle(im,(x0,y0),(x1-1,y1-1),(244,238,222),-1);cv2.rectangle(im,(x0,y0),(x1-1,min(y1-1,y0+27)),RED_H,-1);cv2.rectangle(im,(x0,y0),(x1-1,y0+2),(238,92,96),-1)
    if hh>30:txt(im,(int(x),y0+14),title,VT(32),(255,244,232),'mm')
    for i in(-40,40):cv2.rectangle(im,(int(x+i)-3,y0-10),(int(x+i)+3,y0+7),(18,10,20),-1);cv2.rectangle(im,(int(x+i)-1,y0-8),(int(x+i)+1,y0+5),(206,214,224),-1)
    ya,yb=y0+33,y1-6
    if yb>ya+4:im[ya-2:yb+2,x0+5:x1-5]=(18,10,20);im[ya:yb,x0+7:x1-7]=inner[ya:yb,x0+7:x1-7]
GB=ramp(np.clip(.32+.10*noise(H,W,20,4)+.0*X,0,.99),hx('040a18 081428 0e2038 163250 204868'),.9).astype(np.uint8)
def inside(t,i,L=MIDC,G=G_MID,M=MID,x=150,y=262,sc=1.,glow=0.,vio=0.,pt=None):
    im=GB.copy();put(im,G[i],M[i]['m'],x,y,sc,0,.9);c=L[i];g=.5+.5*math.sin(t*5.);outl(im,c['m'],x,y,sc);a=c['im'];put(im,np.clip(a*(1.02+.12*g)+np.array([14,8,2])*g,0,255).astype(np.uint8),c['m'],x,y,sc);return im
# ---------------------------------------------------------------- colon map
COL=pk('colon0');LINE=COL['line'];_q=COL['cm']&(X<113)&(Y>262)&(Y<333)&(COL['w']<.4);COL['w'][_q]=.97
COLI=recol(COL['im'],INFP,1.08);_n=noise(H,W,1.3,6);_k=(_n>1.35)&COL['cm'];COLI[_k]=(255,196,150)
CBG=bgd('0c0a1e 141430 1e2046 2c3260 40507e',5,(150,230,120))
def _grid(im):
    g=((X.astype(int)%30==0)|(Y.astype(int)%30==0))&(R0<.30);im[g]=(70,84,134);return im
CBG=_grid(CBG)
def colmap(t,lit=0.,ir=1.,ymin=0,dim=0.):
    """lit: how far up from the rectum it is inflamed; ir strength; one unbroken sheet"""
    im=CBG.copy();m=COL['m'];o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(10,4,16);a=COL['im'];b=(a*(1-dim)+dim*((a@np.array([.3,.59,.11]))[...,None]*np.array([.42,.46,.72]))).astype(np.uint8);im[m]=b[m]
    if lit>0 and ir>0:
        pul=.88+.12*math.sin(t*9);k=COL['cm']&(COL['w']<lit+.03*(R0-.5))&(R0<ir)&(Y>ymin);im[k]=np.clip(COLI[k]*pul+8,0,255).astype(np.uint8)
        if lit<.985 and not ymin:e=COL['cm']&(np.abs(COL['w']-lit)<.012);im[e]=np.clip(im[e].astype(int)+[90,70,20],0,255).astype(np.uint8)
        d=cv2.distanceTransform((~(COL['cm']&(COL['w']<lit)&(Y>ymin))).astype(np.uint8),cv2.DIST_L2,3);k=(~m)&(R0<ir*.55*np.exp(-d/9.)*pul);im[k]=np.clip(im[k]*.4+np.array([230,50,30])*.62,0,255).astype(np.uint8)
    return im
# ---------------------------------------------------------------- the lining, cut so you see its glands
YS,YB=168,436;RA,RB_=22.,28.;HC=13.5
S_END=RA*np.pi/2+(YB-RA-(YS+RB_))+RB_*np.pi/2
def geo(warp,seed):
    wx=warp*noise(H,W,24,seed)+warp*.4*noise(H,W,9,seed+1);wy=warp*.8*noise(H,W,26,seed+2);x=X+wx;y=Y+wy;ci=np.clip(np.floor(x/100),0,2).astype(int);u=x-100*np.floor(x/100)-50;side=(u>0).astype(int);a=np.abs(u)
    s=np.zeros((H,W));d=np.zeros((H,W));yc1,yc2=YB-RA,YS+RB_
    k=y>=yc1;r=np.hypot(a,y-yc1);s[k]=(np.arctan2(a,y-yc1)*RA)[k];d[k]=(RA-r)[k]
    k=(y<yc1)&(y>=yc2);s[k]=(RA*np.pi/2+yc1-y)[k];d[k]=(RA-a)[k]
    k=y<yc2;q=np.arctan2(yc2-y,50-a+1e-6);r=np.hypot(a-50,y-yc2);s[k]=(RA*np.pi/2+yc1-yc2+q*RB_)[k];d[k]=(r-RB_)[k]
    k=(y<yc2)&(r>60)&(y<YS-20);d[k]=(YS-y)[k];return dict(s=s,d=d,ci=ci,sd=side,ep=(np.abs(d)<HC),out=d>=HC,st=d<=-HC)
G0,G1=geo(2.2,11),geo(8.,31)
EPI=hx('5c1a3a 8e3452 b8566c d87e84 eca79c f8cab6 ffe8d8');EPF=hx('4a0610 860f1a bc2420 e4482c f87c44 ffb46c ffe6b0');VIO=hx('1c0628 3a1048 5a2070 7c3890 9c58ac bc82c6 dcb2dc')
NUC=hx('1c1048 34286e 54469a 8076c0');NUV=hx('08020e 1a0626 32103e 542460')
def _stroma(ir):
    pal=hx('3a1430 5c2444 80385a a0546e bc7484 d49a9c') if not ir else hx('4a0814 74101e 9c2028 c03c36 dc6448 f0966c')
    a,_,_=cells(H,W,11,9,pal,(34,8,26) if not ir else (44,2,10),seed=6,nuc=(2.6,2.2,hx('241050 3c2a7a 6a5ab0'),.75));im=a.copy()
    # wispy fibres, then the thin muscle band and the layer below
    f=np.abs(np.sin(X*.16+Y*.05+3*noise(H,W,14,8)))<.10;k=f&(R0<.6);im[k]=np.clip(im[k].astype(int)+36,0,255)
    w=458+4*np.sin(X*.045)+2*np.sin(X*.13);k=(Y>w)&(Y<w+17);v=.5+.22*np.sin((Y-w)*1.25+.8*np.sin(X*.09))+.10*np.sin(X*.55+Y*.4)-.02*(Y-w);im[k]=ramp(np.clip(v,0,.99),hx('4a0e1c 78202c a43a3c c85c4e e48a6c f6bc98'),.8)[k];k=(np.abs(Y-w)<1.2)|(np.abs(Y-w-17)<1.2);im[k]=(30,6,18)
    k=Y>w+18;q=ramp(np.clip(.52+.16*np.sin((X*.5+Y+9*noise(H,W,12,4))*.32)+.07*noise(H,W,2,5)-.0016*(Y-470),0,.99),hx('5a2c3e 86505a b07c78 d0a698 e8ccb8 f8ead8'),.85);im[k]=q[k]
    # little vessels between the glands
    for x0 in(0,100,200,300):
        for dx,c1,c2 in((-5,(120,14,28),(230,70,64)),(5,(40,40,110),(110,120,200))):
            p=np.array([(x0+dx*(1+.35*ir)+2*math.sin(y*.05+dx),y) for y in range(YS+24,470,6)]).round().astype(np.int32);wd=3+2*ir;cv2.polylines(im,[p],False,(26,4,16),wd+2);cv2.polylines(im,[p],False,c1,wd);cv2.polylines(im,[p-[1,0]],False,c2,1)
    if ir:
        r=np.random.default_rng(9)
        for i in range(170):
            x,y=r.uniform(0,W),r.uniform(YS+30,455);cv2.circle(im,(int(x),int(y)),4,(40,6,24),-1);cv2.circle(im,(int(x),int(y)),3,(226,196,220),-1);cv2.circle(im,(int(x-1),int(y)),1,(90,40,130),-1);cv2.circle(im,(int(x+1),int(y+1)),1,(90,40,130),-1)
    return im.astype(np.uint8)
STR0,STR1=cache('c_str',lambda:[_stroma(0),_stroma(1)])
LUM_=ramp(np.clip(.36+.10*noise(H,W,18,2)-.0011*(YS-Y)+.10*np.exp(-((X-150)**2+(Y-60)**2)/9000.),0,.99),hx('0e0618 1a0c28 2a163c 3e2250 543264'),.9).astype(np.uint8)
FN=noise(256,300,5,40)*.6+noise(256,300,2,41)*.4;NN=noise(H,W,1.3,3)
def hsh(a,b,c_,k):return ((np.sin(a*12.9898+b*78.233+c_*37.719+k*11.13)*43758.5453)%1+1)%1
def lining(t,F,ir=0.,gap=None,mut=None,wild=False,flame=0.,grow=0.,push=0.,zone=None):
    """F: how far (px) the cells have moved up from the bottom; gap: surface cells above this arc length are gone; mut: (gland, side, id) cells younger than id are the wrong copy; wild: crowded, crooked glands"""
    G=G1 if wild else G0;s,d,ci,sd=G['s'],G['d'],G['ci'],G['sd'];cw=13.4
    im=STR0.copy()
    if ir>0:k=R0<ir;im[k]=STR1[k]
    k=G['out'];im[k]=LUM_[k];k=k&(Y>YS+8);im[k]=(im[k]*.8+np.array([14,4,14])).astype(np.uint8)
    q=(s-F)/cw;i=np.floor(q);u=(q-i-.5)*cw
    if wild:
        bad=ci>=1
    elif mut is not None:bad=(ci==mut[0])&(sd==mut[1])&(i<=mut[2])
    else:bad=np.zeros((H,W),bool)
    h1,h2,h3=hsh(i,ci,sd,1),hsh(i,ci,sd,2),hsh(i,ci,sd,3)
    if wild:                                              # twice as many, thinner cells
        q2=(s-F*.6)/8.6+.20*np.sin(d*.35+ci*2);i2=np.floor(q2);u=np.where(bad,(q2-i2-.5)*8.6,u);j=np.where(bad,i2,i);h1,h2,h3=[np.where(bad,hsh(i2,ci,sd,z),h) for z,h in((4,h1),(5,h2),(6,h3))]
    wc=np.where(bad&wild,8.6,cw);ep=G['ep'].copy();dd=d.copy()
    if mut is not None and not wild:u=np.where(bad,u+d*.20*np.sign(h1-.5),u);ep=ep|(bad&(np.abs(d-1.5)<HC+2.5)&(h2>.4))
    if gap is not None:ep=ep&~((s>gap+10*(h1-.5)))
    v=.60-.028*u+.012*d*0+.05*NN-.16*(np.abs(d)>HC-3)+.10*(h3-.5);v=np.where(np.abs(u)>wc/2-1.1,.02,v);col=ramp(np.clip(v,0,.99),EPI,.8)
    if ir>0:z=ramp(np.clip(v+.04,0,.99),EPF,.8);kk=R0<ir*.8;col[kk]=z[kk]
    z=ramp(np.clip(v-.02,0,.99),VIO,.8);col[bad]=z[bad]
    gob=(h1<.34)&~bad&(s>30);g=np.hypot(u/4.6,(d-3.5)/7.);kk=gob&(g<1);col[kk]=ramp(np.clip(.72-.05*u-.03*(d-3)-.3*np.clip(g-.7,0,1),0,.99),hx('4a78a0 78a8c4 a6d0dc d2ecec f6fffa'),.7)[kk];kk=gob&(np.abs(g-1)<.12);col[kk]=(70,40,80)
    nd=np.where(bad,-3+7*(h2-.5)*1.5,-7.);ru=np.where(bad,3.4,4.0);rv=np.where(bad,7.6+2.5*h3,4.3);n=np.hypot(u/ru,(d-nd)/rv);kk=n<1;nv=np.clip(.55-.09*u-.05*(d-nd)+.10*NN,0,.99);a_=ramp(nv,NUC,.8);b_=ramp(nv,NUV,.8);col[kk]=np.where(bad[kk][:,None],b_[kk],a_[kk]);kk=bad&(np.hypot(u+1,(d-nd-2))<1.3);col[kk]=(230,150,220)
    kk=(d>HC-2.2);col[kk]=np.where(bad[kk][:,None],np.uint8([120,70,140]),np.uint8([255,232,214]))
    im[ep]=col[ep]
    # youngest cells at the bottom glow: this is where copies are made
    fq=(-F/cw)%1;k=ep&~bad&(not wild)&(s<cw*1.6)&(R0<.40+.30*math.sin(t*14));im[k]=np.clip(im[k]*.7+np.array([255,226,120])*.40,0,255)
    e=(np.abs(d+HC+.6)<1.3)&(s<(gap if gap is not None else 999)+40);im[e]=(244,206,160) if not ir else (250,170,110);e=(np.abs(d+HC+2.4)<.8);im[e]=(40,8,24)
    if gap is not None:
        k=G['ep']&~ep;r=ramp(np.clip(.40+.10*NN-.02*d+.10*np.sin(t*20+s*.2),0,.99),hx('3a0208 7c0a12 c02018 f0501c ffa040 ffe890'),.9);k2=k&(d<-2+3*np.sin(s*.45+t*3));im[k2]=r[k2];k3=k&~k2;im[k3]=LUM_[k3]
    if flame>0:
        o=int(t*150);yy=np.arange(20,YS+90);n_=FN[(yy+o)%256]+.35*FN[(yy*2+int(t*260))%256];top=np.where(yy<YS-6,(YS-6-yy)/95.,(yy-YS+6)/62.)[:,None];v_=(n_*.42+1.05-top*1.55)*flame;ok=G['out'][20:YS+90]|(G['ep']&~ep)[20:YS+90];k=(v_>.50+.25*R0[20:YS+90])&ok;r=ramp(np.clip((v_-.5)*1.15,0,.99),hx('7a0c10 c0280e ee5c12 fd9a24 ffd45c fff6c0'),.9);b=im[20:YS+90];b[k]=r[k]
    return im.astype(np.uint8)
def flakes(im,t,rate,v=46,ir=0.,n=3):
    """old cells let go at the crest between glands and drift up"""
    for c_ in range(4):
        for j in range(n):
            p=(t*rate/n+j/n+c_*.29)%1;y=YS-10-p*150;x=c_*100+14*math.sin(p*5+c_*2+j)+(8*(j-1));r=8.2*(1-.30*p)
            if y>-10 and p<.96:
                if R0[int(cl(y,0,H-1)),int(cl(x,0,W-1))]>-1 and p<.93:M.blob(im,x,y,r,r*.85,EPI[1:6] if not ir else EPF[1:6],(40,8,26),c_+j);cv2.circle(im,(int(x),int(y)),2,(72,56,130),-1)
def invade(im,t,k,cx=150,cy=452):
    """wrong cells break through the floor of the gland"""
    r=np.random.default_rng(17);n=30;P=sorted([(r.uniform(0,1),r.uniform(-1,1),r.uniform(0,9)) for _ in range(n)])
    for i,(d,a,p) in enumerate(P):
        q=cl(k*n*1.05-i,0,1)
        if q<=0:continue
        x=cx+a*(16+46*d)+1.5*math.sin(t*5+p);y=cy-14+d*62+1.5*math.cos(t*4+p);R=(8.5+2*math.sin(p*3))*(.4+.6*q);M.blob(im,x,y,R,R*.9,VIO[1:6],(16,2,20),i);cv2.circle(im,(int(x),int(y)),int(R*.5),(26,8,40),-1);cv2.circle(im,(int(x-1),int(y-1)),max(1,int(R*.22)),(110,60,140),-1)
# ---------------------------------------------------------------- scope
def scopeframe(v,cx=135,cy=214,r=176):
    d=np.hypot(np.arange(VW)[None]-cx,np.arange(VH)[:,None]-cy);v[d>r+4]=(8,10,18);k=(d>r)&(d<=r+4);v[k]=(96,116,134);k=(d>r+4)&(d<r+6);v[k]=(30,40,54);return v
def lamp(im,k,cx=150,cy=240,r=150):
    """k 0 dark .. 1 fully lit; the light opens as a disc"""
    if k>=1:return im
    d=np.hypot(X-cx,Y-cy);g=np.clip(1.15-(d-r*2.2*k)/60.,0,1)*k;f=.24+.76*g;q=im*f[...,None]*np.array([.80+.2*k,.86+.14*k,1.])+np.array([3,5,14])*(1-k);n=(R0-.5)[...,None]*8;return np.clip(q+n,0,255).astype(np.uint8)
def cable(im,p,w=9,col=((8,8,14),(46,54,70),(130,146,164))):
    p=np.array(p).round().astype(np.int32);cv2.polylines(im,[p],False,col[0],w+3);cv2.polylines(im,[p],False,col[1],w);cv2.polylines(im,[p-[1,2]],False,col[2],2)
# ---------------------------------------------------------------- panels
def years(v,t,val,mark=0.,y=24,t0=-9,name='YEARS SINCE IT BEGAN'):
    x,w,h=11,248,46;y=int(lp(-60,y,ss(t,t0,t0+.16)))
    if y<0:return
    v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(18,16,24);v[y:y+h,x:x+w]=(16,20,38);v[y:y+2,x:x+w]=(255,186,70);txt(v,(x+7,y+6),name,SK,(170,186,214));n=int(val+1e-6)
    for i in range(12):
        a=x+7+i*16;c=(70,220,180) if mark>0 and i>=7 else (255,176,70);on=i<n;v[y+20:y+37,a:a+13]=c if on else (42,48,76)
        if on:v[y+20:y+22,a:a+13]=np.minimum(255,np.array(c)+60)
        if i<val<i+1:v[y+20:y+37,a:a+int(13*(val-i))]=c
    if mark>0:
        a=x+7+7*16;k=int(6*mark);v[y+17:y+40,a-3:a-1]=(120,255,214);cv2.rectangle(v,(a-2,y+18),(a+14,y+38),(120,255,214),1)
    txt(v,(x+w-8,y+h//2+3),str(n),VT(32),(255,240,214),'rm')
def flipcal(v,t,x,y,t0,texts,w=86,h=84,head='SCOPE'):
    """tear-off pages: texts = [(time, line)]"""
    y=int(lp(-100,y,ss(t,t0,t0+.16)));
    if y<4:return
    v[y+4:y+h+4,x+4:x+w+4]=(v[y+4:y+h+4,x+4:x+w+4]*.45).astype(np.uint8);v[y-1:y+h+1,x-1:x+w+1]=(18,10,20);v[y:y+h,x:x+w]=CREAM[y:y+h,x:x+w];v[y:y+26,x:x+w]=(24,120,112);txt(v,(x+w//2,y+13),head,VT(32),(236,255,246),'mm')
    cur=[z for z in texts if t>=z[0]];
    if cur:
        a,s=cur[-1];q=(t-a)/.18;txt(v,(x+w//2,y+56),s,VT(48),(22,18,30),'mm')
        if len(cur)>1 and q<1:hh=int((h-26)*(1-q));v[y+26:y+26+hh,x:x+w]=(226,218,198);v[y+26+hh:min(VH,y+30+hh),x:x+w]=(110,96,92)
def tick(v,x,y,q,s=1.):
    if q<=0:return
    P=np.array([(-16,0),(-5,12),(18,-14)])*s+np.array([x,y]);k=cl(q/.18);L=[P[0]];
    if k<.4:L.append(P[0]+(P[1]-P[0])*k/.4)
    else:L+=[P[1],P[1]+(P[2]-P[1])*(k-.4)/.6]
    p=[np.array(L).round().astype(np.int32)]
    for w,c in((11,(6,30,26)),(7,(40,206,150)),(2,(190,255,226))):cv2.polylines(v,p,False,c,w)
