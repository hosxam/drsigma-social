from kit import *
from functools import lru_cache
D_='/home/claude/px/vid/gout/';LD=lambda n:pickle.load(open(D_+n+'.pkl','rb'))
DM=np.tile(B8+.5,(66,38))[:H,:W];S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
N1=noise(H,W,2.2,21);N2=noise(H,W,7,22);N3=noise(H,W,18,23)
def mix(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def glow(im,x,y,r,c,a,mask=None,pw=1.):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=(np.clip(1-d,0,1)**pw*a>DM[y0:y1,x0:x1]*.9)
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.62,0,255).astype(np.uint8)
def mb(im,x,y,r,pal,line):
    # small ball drawn on a crop (fast)
    n=int(r+4);a,b=int(x)-n,int(y)-n;l,u=max(0,a),max(0,b);q=im[u:b+2*n+1,l:a+2*n+1]
    if q.size:M.blob(q,x-l,y-u,r,r,pal,line)
# ------------------------------------------------ needles
ICE=((14,20,48),(120,160,214),(206,228,250),(255,255,255));SHADE=((12,14,38),(84,110,166),(140,170,216),(200,220,244))
def ndl(im,x,y,a,L,w=3.,pal=ICE):
    """a urate needle: tapered both ends, centre x,y"""
    c,s=math.cos(a),math.sin(a);q=np.array([(-L/2,0),(-L*.36,-w/2),(L*.36,-w/2),(L/2,0),(L*.36,w/2),(-L*.36,w/2)]);F=lambda p:(np.round((np.stack([x+p[:,0]*c-p[:,1]*s,y+p[:,0]*s+p[:,1]*c],1))*8)).astype(np.int32)
    o=q.copy();o[:,1]*=(w+2.4)/w;o[:,0]*=(L+3)/L;cv2.fillConvexPoly(im,F(o),pal[0],0,3);cv2.fillConvexPoly(im,F(q),pal[1],0,3)
    sg=-1 if (-s*-.5+c*-.8)*-1<0 else 1;h=np.array([(-L*.46,0),(-L*.34,sg*w*.42),(L*.34,sg*w*.42),(L*.46,0)]);cv2.fillConvexPoly(im,F(h),pal[2],0,3)
    if w>=3:p=F(np.array([(-L*.30,sg*w*.2),(L*.22,sg*w*.2)]))//8;cv2.line(im,tuple(map(int,p[0])),tuple(map(int,p[1])),pal[3],1)
# ------------------------------------------------ bedroom at 3 am
def room():
    im=ramp(np.clip(.30+.05*N3+.30*np.exp(-(((X_-255)/90)**2+((Y_-90)/120)**2))-.10*(X_<150)*0,0,.99),hx('070a1c 0c1230 131b44 1c2858 28386e 3a4e88'),.9)
    k=((X_.astype(int)//15)%2==0);im[k]=(im[k]*.90).astype(np.uint8)
    k=((X_.astype(int)%30)==7)&(((Y_.astype(int)+(X_.astype(int)//30)%2*12)%24)<3);im[k]=(58,76,130)
    # window, moon, city
    x0,y0,x1,y1=222,26,300,176;im[y0-7:y1+9,x0-7:x1]=(20,14,30);im[y0-5:y1+5,x0-5:x1]=hx('8a94b8')[0];im[y0-5:y0-3,x0-5:x1]=(196,206,232);im[y0-5:y1+5,x0-5:x0-3]=(170,180,214)
    im[y0:y1,x0:x1]=ramp(np.clip(.15+.8*(Y_[y0:y1,x0:x1]-y0)/150+.05*N3[y0:y1,x0:x1],0,.99),hx('050818 0a1030 121c4a 1e2e68 304684'),.9)
    r=np.random.default_rng(4)
    for i in range(24):im[r.integers(y0+2,y0+90),r.integers(x0+2,x1-2)]=(220,230,255)
    glow(im,258,74,34,(150,170,230),.7);M.blob(im,258,74,15,15,hx('8a90a8 b6bccc dcdfe4 f6f4e8 ffffff'),(40,46,80));
    for a,b,c in((252,69,3),(262,79,4),(256,83,2)):cv2.circle(im,(a,b),c,(176,182,200),-1)
    for i,(a,b,h) in enumerate(((222,16,34),(238,13,56),(251,18,28),(269,12,46),(281,19,38))):
        im[y1-h:y1,a:a+b]=(9,12,30);
        for q in range(h//7):
            for z in range(b//5):
                if r.random()<.35:im[y1-h+4+q*7:y1-h+6+q*7,a+2+z*5:a+4+z*5]=(240,196,96)
    im[y0:y1,x0+37:x0+40]=(120,130,168);im[y0+72:y0+75,x0:x1]=(120,130,168);im[y1+5:y1+11,x0-10:x1]=(150,160,196);im[y1+10:y1+12,x0-10:x1]=(30,26,50)
    # shelf
    im[150:158,22:122]=hx('6a3c26')[0];im[150:152,22:122]=(160,104,66);im[156:158,22:122]=(44,20,18);im[158:164,30:36]=(44,20,18);im[158:164,108:114]=(44,20,18);k=(Y_>158)&(Y_<168)&(X_>26)&(X_<126)&(DM<.5);im[k]=(im[k]*.5).astype(np.uint8)
    # books + glass
    for x,w,h,c in((96,7,34,(150,54,62)),(103,6,30,(56,110,120)),(109,8,37,(170,130,60))):im[150-h:150,x:x+w]=c;im[150-h:150,x:x+1]=tuple(min(255,int(q*1.4)) for q in c);im[150-h:150,x+w-1]=(18,12,26);im[150-h+5:150-h+7,x+1:x+w-1]=(230,214,170)
    return im
ROOM=room()
def alarm(im,s,t):
    x0,y0,x1,y1=30,112,92,150;im[y0-2:y1,x0-2:x1+2]=(10,8,18);im[y0:y1-2,x0:x1]=(44,38,58);im[y0:y0+2,x0:x1]=(120,112,140);im[y0+5:y1-6,x0+4:x1-4]=(24,4,10);glow(im,61,130,46,(200,30,40),.34)
    im[y0+5:y1-6,x0+4:x1-4]=(24,4,10);q=s if int(t*2)%2==0 else s.replace(':',' ');a,b=s.split(':');txt(im,(56,130),a,VT(32),(255,70,66),'rm');txt(im,(66,130),b,VT(32),(255,70,66),'lm')
    if int(t*2.5)%2==0:im[125:128,60:63]=(255,70,66);im[133:136,60:63]=(255,70,66)
def prepf(L,clean=False):
    o=[]
    for a,m,p in L:
        a=a.copy()
        if clean:       # toe tips must not poke through the linen
            n,lab,st,_=cv2.connectedComponentsWithStats((p==0).astype(np.uint8))
            for i in range(1,n):
                if st[i,4]<260:
                    k=cv2.dilate((lab==i).astype(np.uint8),np.ones((3,3)))>0;rg=cv2.dilate(k.astype(np.uint8),np.ones((9,9)))>0;z=rg&(p==2)&~k
                    if z.any():c=a[z];a[k]=c[np.random.default_rng(1).integers(0,len(c),k.sum())]
        im=ROOM.copy();im[m]=a[m];o.append((im,m,p))
    return o
FALL=prepf(LD('fall'),True);FEET=prepf(LD('feet'));MT=(185,182)
def bedside(t,kind,i,clk='3:00',jerk=0.,heat=1.):
    """kind fall|feet"""
    if kind=='feet':
        i=cl(i,0,5.99);j=int(i);j=min(6,j+int(DM[0,0]*0+((i-j)>.5)));a,m,p=FEET[j]
    else:a,m,p=FALL[int(cl(i,0,17))]
    im=a.copy();bg=~m;R=im.copy();alarm(R,clk,t);im[bg]=R[bg]
    if heat>0:
        q=.5+.5*math.sin(t*8);f=p==0;glow(im,*MT,58+7*q,(255,70,40),(.34+.22*q)*heat,f)
        for j in range(3):          # heat rings, only over the background
            z=(t*.9+j/3)%1;Rr=40+66*z;d=np.hypot(X_-MT[0],(Y_-MT[1]));k=(np.abs(d-Rr)<2.6-1.6*z)&(DM<(1-z)*heat)&bg;im[k]=(255,96,60)
    if jerk:im=np.roll(np.roll(im,int(jerk),1),0,0)
    return im
FZ=LD('footz');_b0=cv2.resize(ROOM,None,fx=1.9,fy=1.9,interpolation=0)[60:60+H,150:150+W];_b0=(cv2.resize(cv2.resize(_b0,(75,130)),(W,H),interpolation=0)*.62).astype(np.uint8)
FOOTZ=[]
for a,m,p in FZ:im=_b0.copy();o=np.roll(np.roll(m,8,1),6,0)&~m;im[o]=(im[o]*.5).astype(np.uint8);im[m]=a[m];FOOTZ.append((im,m))
MZ=(184,277)
def footzoom(t,h=1.):
    im,m=FOOTZ[[0,1,2,1][int(t*5)%4]];im=im.copy();q=.5+.5*math.sin(t*8);glow(im,*MZ,92+8*q,(255,64,40),(.30+.18*q)*h,m);return im
# ------------------------------------------------ section through the big-toe joint
TR,_,TG_=cells(H,W,9,8,hx('4a1e1c 7a3a2c a8603e c8885a'),(240,222,180),31,lw=2.1,jit=.48);TR2,_,_=cells(H,W,9,8,hx('5a2622 8a4632 b86e48 d49a68'),(255,242,208),37,lw=2.6,jit=.48)
FAT,_,_=cells(H,W,24,20,hx('7a4a16 a8721f cf9c3a e8c060 f6dc92 fff2c8'),(96,50,14),15)
def _chn():
    im=ramp(np.clip(.60+.07*N3+.05*N2+.03*N1,0,.99),hx('6c94a4 8cb0ba a8c8cc c4dcdc dcecea f2fafa'),.9);r=np.random.default_rng(6);pts=[]
    while len(pts)<70:
        q=(r.uniform(0,W),r.uniform(0,H))
        if all(math.hypot(q[0]-a,q[1]-b)>25 for a,b in pts):pts.append(q)
    for x,y in pts:           # sparse chondrocytes, singly or in pairs, each in its own pocket
        for k in ((0,) if r.random()<.45 else (-5,5)):
            a=r.uniform(-.3,.3);cv2.ellipse(im,(int(x+k),int(y)),(6,5),0,0,360,(236,248,248),-1);cv2.ellipse(im,(int(x+k),int(y)),(5,4),0,0,360,(96,136,154),-1);cv2.ellipse(im,(int(x+k),int(y)),(4,3),0,0,360,(150,130,186),-1);cv2.ellipse(im,(int(x+k),int(y)),(2,2),0,0,360,(74,50,126),-1);im[int(y)%H-1,int(x+k)%W-1]=(230,214,246)
    return im
CHN=_chn()
def sec(s,ang=None):
    """s swelling 0..1 -> rgb, fields"""
    cx,cy=150,392;rx,ry=74,88;gap=50+10*s;u=(X_-cx)/rx;v=np.minimum(0,Y_-cy)/ry;r=np.hypot(u,v);gr=np.hypot(u/rx,v/ry)/np.maximum(r,1e-6);E=np.where(Y_<cy,(r-1)/np.maximum(gr,1e-6),0);wm=rx-24*S_(Y_,cy+14,cy+90)-3*np.sin(Y_*.05);E=np.where(Y_<cy,E,np.abs(X_-cx)-wm)
    lift=6*s;wp=np.interp(Y_,[0,60,130,200,250+0,300],[56,46,46,62,72,72]);dP=np.maximum(np.abs(X_-cx)-wp,gap-E);dP=np.where(Y_<cy-10,dP,99)
    wc=np.interp(Y_,[0,120,170,235,300,365,430,470,520],[60,52,66,96,108,104,92,70,60])+s*16*np.exp(-((Y_-285)/80)**2);dC=np.abs(X_-cx)-wc
    lt=.12*(-(X_-cx)/90)
    im=FAT.copy();im=(im*.80).astype(np.uint8)
    sk=np.where(X_<150,X_-(17-9*s*np.exp(-((Y_-285)/90)**2)),283+9*s*np.exp(-((Y_-285)/90)**2)-X_)
    k=sk<9;im[k]=ramp(np.clip(.62+.05*N1+.1*(X_<150),0,.99),hx('7a2c28 aa5240 d08058 eeac80 fcd4ae') if s<.3 else hx('5a0a18 9a1a24 d03430 f06a50 ffae90'),.8)[k];k=np.abs(sk-9)<1.2;im[k]=(120,40,36);im[sk<0]=(10,8,20)
    # extensor tendon (dorsal, left) and plantar plate + sesamoid (right)
    for x0,w,pal in((lambda y:150-(np.interp(y,[0,170,300,430,520],[72,86,122,112,82])+15*s*np.exp(-((y-285)/80)**2)),6.5,'8a7a5c bcae88 e2d8b4 f8f2da'),):
        d=np.abs(X_-x0(Y_));k=d<w;im[k]=ramp(np.clip(.55-.3*(X_-x0(Y_))/w*.6+.18*np.sin((X_-x0(Y_))*2.2+N2),0,.99),hx(pal),.7)[k];im[(d>=w)&(d<w+1.3)]=(60,34,20)
    d=dC;k=(d<9)&(d>=0);im[k]=ramp(np.clip(.55+.16*np.sin(d*1.9+N2)+lt+.05*N1,0,.99),hx('6a4a44 a07c6c ccaa90 ecd4b4 fdf2dc'),.7)[k];im[(d>=9)&(d<10.3)]=(50,20,20)
    vil=9+2.2*np.sin(Y_*.42+3*N3)+1.6*np.sin(Y_*.19);k=(d<0)&(d>-vil);im[k]=ramp(np.clip(.50+.25*(-d/9)+.08*N1+lt+.12*np.sin(Y_*.42),0,.99),hx('5a1626 8c2c3c b8505a dc7e7e f4b0a6') if s<.35 else hx('5a0414 960e20 cc2a30 f05a4a ff9c80'),.7)[k]
    k=np.abs(d+vil)<.9;im[k]=(70,8,24)
    flu=(d<-vil)
    v=.50+.10*N2+.05*N1+.16*np.exp(-((X_-110)/60)**2);im[flu]=ramp(np.clip(v,0,.99),hx('0c2c3c 124458 1c6072 2c7f8c 4aa0a4 78c4bc') if s<.35 else hx('3a1420 5e2228 8c3a30 b65c3c d8884e f0b674'),.9)[flu]
    # metatarsal head
    def bone(d,tr,im):
        k=d<0;im[k]=tr[k];k=(d<0)&(d>-5);im[k]=ramp(np.clip(.72+.1*N1+lt*1.5,0,.99),hx('8a744e b8a274 dccaa0 f4eace fffaec'),.6)[k];im[np.abs(d+5)<.7]=(110,64,44);sh=(d<-5)&(X_>cx+20);im[sh]=(im[sh]*.82).astype(np.uint8)
    def cart(k,e,im):im[k]=ramp(np.clip(.66+.10*N2+lt*1.6-.25*np.clip(np.abs(e-7)/7,0,1)**2+.10*np.sin(X_*.9+Y_*.3)*(N1>.6),0,.99),hx('4a7080 7098a4 98bcc2 bedadc e0f2f0 ffffff'),.7)[k]
    side=S_(Y_,cy+12,cy-16);ct=13.5*side
    k=(E<ct)&(E>=0);cart(k,E,im);im[(np.abs(E-ct)<.8)&(Y_<cy+30)]=(26,44,62);bone(E,TR,im);im[np.abs(E)<.8]=(70,40,34)
    k=(dP<0)&(E<gap+13.5);cart(k,E-gap,im);k=(dP<0)&(E>=gap+13.5);d2=np.maximum(np.abs(X_-cx)-wp,gap+13.5-E);d2=np.where(k,d2,99);bone(d2,TR2,im);im[(np.abs(dP)<.9)]=(26,34,50);im[k&(np.abs(E-gap-13.5)<.8)]=(70,40,34)
    # sesamoid
    q=np.hypot((X_-(249+7*s))/13,(Y_-388)/23);k=q<1;im[k]=TR[k];im[k&(q>.76)]=ramp(np.clip(.7+.1*N1,0,.99),hx('8a744e b8a274 dccaa0 f4eace'),.6)[k&(q>.76)];im[(q>=1)&(q<1.12)]=(50,24,20)
    return im,E,gap,flu&(E>14)&(dP>0)
SEC=[sec(s) for s in(0,.4,.7,1.)]
def crust(seed=5,n=150):
    r=np.random.default_rng(seed);o=[]
    for i in range(n):
        a=r.uniform(-2.72,-.42);p=np.array([150+87.5*math.cos(a),392+101.5*math.sin(a)]);nx=np.array([math.cos(a)/87,math.sin(a)/101]);b=math.atan2(nx[1],nx[0])+r.normal(0,.55);L=r.uniform(8,19);o.append((p[0]+math.cos(b)*L*.32,p[1]+math.sin(b)*L*.32,b,L,r.uniform(1.8,2.8)))
    return o
CR=crust()
for f in SEC:
    im,E=f[0],f[1];k=(E>9.5+1.5*N1)&(E<15.5+1.2*N1)&(Y_<350);im[k]=ramp(np.clip(.6+.2*N1,0,.99),hx('8a9cc0 b8c8e0 e0eaf6 ffffff'),.7)[k]
    for q in CR:ndl(im,*q[:3],q[3],q[4],SHADE if (q[2]>-.9) else ICE)
def section(t,s,hot=0.):
    im,E,gap,fl=SEC[int(round(cl(s)*3))];im=im.copy();r=np.random.default_rng(9)
    for i in range(26):            # drifting protein motes in the fluid
        a=r.uniform(-2.9,-.25)+.10*math.sin(t*r.uniform(.4,1.)+i);e=r.uniform(20,gap-4);x,y=int(150+(74+e)*math.cos(a)),int(392+(88+e)*math.sin(a))
        if 0<x<W-2 and 0<y<H-2 and fl[y,x]:im[y:y+2,x:x+2]=(150,220,214) if s<.35 else (255,214,150)
    for i in range(9):             # crystals glint
        q=(t*.8+i*.37)%1;c=CR[(i*17+int(t*.8+i*.37)*7)%len(CR)]
        if q<.35:
            x,y=int(c[0]),int(c[1]);z=int(5*math.sin(math.pi*q/.35));im[y,max(0,x-z):x+z+1]=(255,255,255);im[max(0,y-z):y+z+1,x]=(255,255,255)
    if hot>0:glow(im,150,285,150,(255,60,40),.42*hot*(.8+.2*math.sin(t*9)),fl)
    return im
# ------------------------------------------------ close-up of the crystal bed
SY=lambda x:318+((x-150)/150.)**2*34+3*np.sin(x*.05+1)
def close_bg(hot):
    im=ramp(np.clip(.34+.10*N3+.06*N2+.26*np.exp(-(((X_-110)/110)**2+((Y_-150)/130)**2)),0,.99),hx('061824 0a2836 103e4c 1a5a66 2a7a82 46a09e') if not hot else hx('1c0a1a 34101e 581c26 84322e b05638 d8844a'),.9)
    top=46-10*((X_-150)/150)**2+3*np.sin(X_*.06);d=top-Y_;k=d>0;im[k]=(CHN[k]*.72).astype(np.uint8);k=(d>-1.4)&(d<=1);im[k]=(16,30,44);k=(d>1)&(d<4);im[k]=(214,236,236)
    d=Y_-SY(X_);k=d>0;im[k]=CHN[k];sh=k&(d<22);im[sh]=np.clip(im[sh]*(1.10),0,255).astype(np.uint8);k=d>118;im[k]=TR2[k];k=(d>112)&(d<=118);im[k]=ramp(np.clip(.6+.1*N1,0,.99),hx('8a744e b8a274 dccaa0 f4eace'),.6)[k]
    # synovial lining on the left with a small vessel in it
    e=X_-(26+5*np.sin(Y_*.09)+3*np.sin(Y_*.23+1));k=(e<0)&(Y_<SY(X_)+4)&(Y_>top-2);im[k]=ramp(np.clip(.50+.03*e+.10*N1+.12*np.sin(Y_*.23+1),0,.99),hx('5a1626 8c2c3c b8505a dc7e7e f4b0a6') if not hot else hx('5a0414 960e20 cc2a30 f05a4a ff9c80'),.7)[k];im[k&(e>-1.6)]=(70,8,24);im[k&(e<-2)&(e>-4)]=(255,200,186)
    return im
CLB=[close_bg(0),close_bg(1)]
def bed_needles(seed,n):
    r=np.random.default_rng(seed);o=[]
    for i in range(n):
        x=r.uniform(20,300) if i%3 else r.choice([92,176,246])+r.normal(0,15);b=-math.pi/2+r.normal(0,.50);L=r.uniform(24,62)*(1 if i%4 else .6);o.append((x,float(SY(x))+4,b,L,r.uniform(3.2,5.2),r.uniform(0,1)))
    return sorted(o,key=lambda q:q[3]*-1)
BN=bed_needles(8,96)
LOOSE=[(118,-1.9,60,4.6),(178,-1.25,66,5.0),(236,-1.7,54,4.4),(70,-1.2,50,4.2),(205,-2.2,48,4.)]
@lru_cache(8)
def bedded(hot,g):
    """g = growth 0..20"""
    im=CLB[hot].copy();x=X_[0].astype(int);d=Y_-SY(X_);k=(np.abs(d+1+N1)<5.5*min(1,g/6));im[k]=ramp(np.clip(.6+.2*N1,0,.99),hx('8a9cc0 b8c8e0 e0eaf6 ffffff'),.7)[k]
    for x,y,b,L,w,u in BN:
        z=cl((g/20-u*.45)/.55);
        if z>.05:l=L*z;ndl(im,x+math.cos(b)*l/2,y+math.sin(b)*l/2,b,l,w,SHADE if b>-1.15 else ICE)
    return im
def motes(im,t,hot,n=22):
    r=np.random.default_rng(3)
    for i in range(n):
        x=(r.uniform(40,300)+t*r.uniform(-9,9))%W;y=60+(r.uniform(0,250)+t*r.uniform(3,9))%236;c=(120,206,206) if not hot else (255,200,130)
        x,y=int(cl(x,2,W-4)),int(y);im[y:y+2,x:x+2]=c;im[y,x]=(230,255,250)
# ------------------------------------------------ white cells (neutrophils)
CY_=hx('3c2c54 6c5684 9c88b0 c6b6d2 e6dcec fdf8ff');NU=hx('1c0a3a 3a1a66 5c3094 8450bc ae80dc dcc0f6')
def ncell(arm,ph,R=31,n=92):
    y,x=np.mgrid[0:n,0:n].astype(float);x-=n/2;y-=n/2;th=np.arctan2(y,x);d=np.hypot(x,y);b=R*(1+.05*np.sin(3*th+ph)+.04*np.sin(5*th-ph*2+1)+.02*np.sin(9*th+ph));b=b*(1+arm*(.42*np.exp(-((np.abs(th)-.62)/.26)**2)-.34*np.exp(-(th/.34)**2)));f=d/b;im=np.zeros((n,n,3),np.uint8);m=f<1;nz=np.sqrt(np.clip(1-f**2,0,1));L=(-x*.55-y*.75)/b;tg=N1[:n,:n]
    im[m]=ramp(np.clip(.22+.46*nz+.30*L+.05*tg,0,.99),CY_,.8)[m]
    r=np.random.default_rng(4)
    for i in range(46):
        a=r.uniform(0,6.28);q=math.sqrt(r.uniform(0,.8))*R*.95;a+=.1*math.sin(ph+i);u,v=int(n/2+q*math.cos(a)),int(n/2+q*math.sin(a))
        if m[v,u]:im[v:v+2,u:u+2]=(226,120,150) if i%3 else (150,100,190)
    lob=[(-13,-9,9.5),(-15,6,9),(-4,14,8.5),(3,-13,8)];lob=[(a+1.2*math.sin(ph+i),c+1.2*math.cos(ph*1.3+i),q) for i,(a,c,q) in enumerate(lob)]
    for i,j in((3,0),(0,1),(1,2)):cv2.line(im,(int(n/2+lob[i][0]),int(n/2+lob[i][1])),(int(n/2+lob[j][0]),int(n/2+lob[j][1])),(28,10,58),6);cv2.line(im,(int(n/2+lob[i][0]),int(n/2+lob[i][1])),(int(n/2+lob[j][0]),int(n/2+lob[j][1])),(92,48,148),4)
    for a,c,q in lob:M.blob(im,n/2+a,n/2+c,q,q,NU,(20,6,44),0,lambda U,V,v:v+.10*N1[:n,:n])
    e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(36,18,60);h=m&(f>.80)&(f<.90)&(L>.45);im[h]=(255,255,255)
    return im,m
NC=[[ncell(a,p*2*math.pi/8) for p in range(8)] for a in(0,.35,.7,1.)]
def wcell(im,x,y,t,arm=0.,rot=0.,sc=1.,al=None,sx=1.,tint=None,seed=0):
    a,m=NC[int(round(cl(arm)*3))][int(t*7+seed*3)%8]
    if sx!=1:n=a.shape[0];A=np.float32([[sx,0,n/2*(1-sx)],[0,1/sx**.5,n/2*(1-1/sx**.5)]]);a=cv2.warpAffine(a,A,(n,n),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(n,n),flags=0)>0
    put(im,a,m,x,y,sc,-math.degrees(rot),al,tint)
def burst(im,x,y,q,rot=0.,sc=1.,seed=1):
    """q seconds since the cell tore: rim fragments, nucleus lobes, granules flying out ; clean, no blood"""
    if q<0 or q>1.6:return
    r=np.random.default_rng(seed);k=1-math.exp(-q*3.4);fade=1-cl((q-.7)/.9)
    if q<.10:cv2.circle(im,(int(x),int(y)),int(44*sc),(255,250,226),-1)
    if q<.45:R=int((30+150*q)*sc);cv2.circle(im,(int(x),int(y)),R,(255,226,150) if q<.2 else (240,130,60),3 if q<.2 else 1)
    for i in range(9):
        a=i*.7+r.uniform(-.2,.2)+rot;d=(26+52*k*r.uniform(.7,1.2))*sc;cx,cy=int(x+d*math.cos(a)),int(y+d*math.sin(a));z=math.degrees(a)+q*90*r.uniform(-1,1)
        if fade>r.uniform(0,.6):
            for w,c in((7,(36,18,60)),(5,(156,136,176)),(2,(246,240,252))):cv2.ellipse(im,(cx,cy),(int(13*sc),int(11*sc)),z,-38,38,c,w)
    for i in range(4):
        a=i*1.6+.6+rot;d=(12+30*k)*sc
        if fade>.15+.15*i:mb(im,x+d*math.cos(a),y+d*math.sin(a),8*sc*fade**.3,NU,(20,6,44))
    for i in range(44):
        a=r.uniform(0,6.28);d=(8+r.uniform(20,130)*k)*sc;u,v=int(x+d*math.cos(a)),int(y+d*math.sin(a)+6*q)
        if 2<u<W-4 and 2<v<H-4 and r.uniform()<fade*1.2:im[v-1:v+3,u-1:u+3]=(90,24,10);im[v:v+2,u:u+2]=(255,170,60) if i%3 else (255,236,150)
