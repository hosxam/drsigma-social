"""painted insides for twoexits: papillary tissue + lymph pipe + node (one tall world), capsule + blood river (one wide world)"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
from scipy.ndimage import gaussian_filter,distance_transform_edt as edt
A_='/home/claude/px/vid/twoexits/a/';_b=kit._b
def pk(n):return pickle.load(open(A_+n+'.pkl','rb'))
TW=lambda x:np.clip(x,0,255).astype(np.uint8)
def grid(h,w):return np.mgrid[0:h,0:w].astype(float)[::-1]
def dz(h,w):return np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def rp(v,pal,d=.8):
    p=hx(pal) if isinstance(pal,str) else pal;h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+(dz(h,w)-.5)*d),0,len(p)-1).astype(int)].astype(np.uint8)
def nz(h,w,s,seed):return noise(h,w,s,seed)
def lit(d,r):                                  # rounded bevel, light from the upper left; d = distance inside
    z=np.sqrt(np.clip(1-(1-np.clip(d/r,0,1))**2,0,1))*r;gy,gx=np.gradient(gaussian_filter(z,.8));return np.clip(.5-.42*gx-.46*gy,0,1)
FIB='1c0a26 341440 522458 743a70 985888 bc80a2 dcaebc'
PIP='0a2018 143828 24583e 38805a 5aa67a 8cc89c c0e6be ecfae0'
# ------------------------------------------------------------------ cells
def cellspr(r,kind):
    n=int(r*2+7)|1;c=n//2;x,y=grid(n,n);x-=c;y-=c;a=np.arctan2(y,x);R=np.hypot(x,y);e=r*(1+.07*np.sin(3*a+r)+.04*np.sin(5*a));m=R<e;im=np.zeros((n,n,3),np.uint8);o=R<e+1.3
    v=.62-.030*(x+y)*9/r-.25*(R/e)**3
    if kind=='p':                              # papillary: big pale "empty" nucleus with a groove
        im[o]=(44,10,58);im[m]=rp(v,'5a2070 8a3c9c b460be d68cd6 f0bcec fde6fa')[m];k=R<r*.60;im[k]=(96,40,120);k=R<r*.50;im[k]=rp(v+.12,'b8a4d4 d6c8ea ece4f8 ffffff')[k];k=(np.abs(x-.12*r*np.sin(y*3/r))<.6)&(np.abs(y)<r*.36);im[k]=(120,84,160)
    else:                                      # follicular: round, dark, tidy nucleus
        im[o]=(52,18,4);im[m]=rp(v,'8a3a08 b85c10 e08624 f8b048 ffd684 fff2c8')[m];k=np.hypot(x-.08*r,y-.06*r)<r*.46;im[k]=(40,12,42);k=np.hypot(x,y)<r*.36;im[k]=rp(v,'4a1a52 6e2c74 985098 c88cc0')[k]
    return dict(im=im,m=o)
CP={r:cellspr(r,'p') for r in(5,7,9,11)};CF={r:cellspr(r,'f') for r in(5,7,9,11)}
def stamp(im,d,x,y):
    a,m=d['im'],d['m'];h,w=m.shape;x0,y0=int(round(x))-w//2,int(round(y))-h//2;H_,W_=im.shape[:2];a0,b0,a1,b1=max(0,-y0),max(0,-x0),min(h,H_-y0),min(w,W_-x0)
    if a0<a1 and b0<b1:q=im[y0+a0:y0+a1,x0+b0:x0+b1];k=m[a0:a1,b0:b1];q[k]=a[a0:a1,b0:b1][k]
def lympho(r=4):
    n=2*r+5;c=n//2;x,y=grid(n,n);x-=c;y-=c;R=np.hypot(x,y);im=np.zeros((n,n,3),np.uint8);im[R<r+1.2]=(14,30,60);im[R<r]=(120,170,214);k=np.hypot(x+.4,y+.4)<r*.74;im[k]=rp(.6-.12*(x+y),'243c84 3c5cac 6488d0 a4c4f0')[k];return dict(im=im,m=R<r+1.2)
LYC=[lympho(3),lympho(4)]
# ------------------------------------------------------------------ tall world: tumour (0..430) -> pipe (430..960) -> node (960..1480)
DH=1500
PC=bez([(160,330),(176,420),(120,520),(116,640),(186,760),(182,870),(150,960),(150,1015)],220);PC=np.array(PC,float)
PCs=np.r_[0,np.cumsum(np.hypot(*np.diff(PC,axis=0).T))]
def pip(u):s=u*PCs[-1];return np.interp(s,PCs,PC[:,0]),np.interp(s,PCs,PC[:,1])
def pnorm(u):a,b=pip(max(0,u-.01)),pip(min(1,u+.01));d=np.array([b[0]-a[0],b[1]-a[1]]);d/=np.hypot(*d)+1e-9;return -d[1],d[0]
VAL=(.34,.52,.70,.87)
NCX,NCY=150,1240
def node_shape(X,Y):
    x,y=(X-NCX)/126.,(Y-NCY)/196.;a=np.hypot(x*(1+.10*y),y);b=np.hypot((X-NCX)/56.,(Y-NCY-206)/62.);d=(1-a)*126;n=(b-1)*58;k=26;h=np.clip(.5+.5*(d-n)/k,0,1);return d*(1-h)+n*h-k*h*(1-h)      # bean, dent (hilum) at the bottom
def drainworld():
    X,Y=grid(DH,300);r=np.random.default_rng(7);n1,n2,n3=nz(DH,300,1.2,3),nz(DH,300,7,4),nz(DH,300,26,5)
    # loose tissue
    im=rp(.40+.16*n2+.08*n1+.13*np.sin((X*.5+Y*.9)/7+3*n3),FIB)
    for i in range(150):
        x,y=r.uniform(0,300),r.uniform(0,DH);a=r.uniform(0,np.pi);cv2.ellipse(im,(int(x),int(y)),(5,2),np.degrees(a),0,360,(40,14,60),-1);cv2.ellipse(im,(int(x),int(y)),(3,1),np.degrees(a),0,360,(120,70,140),-1)
    # papillary tumour: branching fronds, pink core with a thin vessel, one row of pale-nucleus cells around
    trk=[[(40,470),(66,360),(60,230),(84,90),(70,-30)],[(262,480),(236,370),(250,250),(226,130),(240,-30)],[(66,330),(110,290),(140,240)],[(62,210),(112,180),(150,120)],[(78,110),(120,60),(130,-20)],[(240,350),(204,316),(186,280)],[(246,240),(204,214),(184,170)],[(230,130),(194,90),(182,20)],[(58,280),(20,250),(-10,240)],[(70,150),(30,120),(-10,120)],[(252,300),(290,280),(320,290)],[(236,170),(280,150),(320,140)],[(50,400),(100,390),(122,360)]]
    T=np.full((DH,300),1e9);S_=Y<520;yy=Y[:520];xx=X[:520]
    for p in trk:d,_=polyd(xx,yy,np.array(bez(p,26),float));T[:520]=np.minimum(T[:520],d)
    T=gaussian_filter(T[:520],1.)+2.2*nz(520,300,9,8);f=np.clip((Y[:520]-400)/90,0,1);T=T+f*60          # fronds end before the pipe zone
    q=im[:520];lum=(T>27)&(Y[:520]<455-30*np.abs((X[:520]-150)/150)+10*n2[:520]);q[lum]=rp(.35+.10*n2[:520]+.05*n1[:520],'1a0824 2c1038 44204c 5c3260')[lum]
    core=T<9.5;q[core]=rp(.62+.12*n1[:520]+.12*n2[:520]-.03*T,'7a1c3a a83450 d05c6c ee9490 fcc8b8')[core];ves=T<2.4;q[ves]=rp(.7-.2*T,'7c0c1c b81e2c e8504a ffa088')[ves]
    ring=(T>=9.5)&(T<27);q[ring]=rp(.55+.1*n1[:520]-.012*(T-16),'4a1a62 7a3490 a858b4 d088cc')[ring];q[(np.abs(T-9.5)<.8)|(np.abs(T-27)<.9)]=(44,10,52)
    pts=[]
    for _ in range(9000):
        x,y=r.uniform(-4,304),r.uniform(-4,470);yi,xi=int(np.clip(y,0,519)),int(np.clip(x,0,299))
        if 14.5<T[yi,xi]<21.5 and all((x-a)**2+(y-b)**2>13.2**2 for a,b in pts):pts.append((x,y))
    for x,y in pts:stamp(q,CP[7],x,y)
    # the drain: a thin pale-green pipe with valve leaflets
    d,_=polyd(X[300:1040],Y[300:1040],PC);W_=im[300:1040];u=np.zeros_like(d)
    bul=np.zeros_like(d)
    for v in VAL:
        px,py=pip(v);bul+=7*np.exp(-((X[300:1040]-px)**2+(Y[300:1040]-py-22)**2)/900.)
    d=d-bul+1.2*nz(740,300,8,21);R0=25;k=d<R0+9;top=Y[300:1040]>334-9*np.sqrt(np.clip(1-((X[300:1040]-160)/36)**2,0,1))+3*np.sin(X[300:1040]/6)
    W_[k&top]=rp(np.clip(.95-.055*np.abs(d-R0-1),0,1)*(.62+.38*np.clip(.5-(X[300:1040]-150)/160,0,1))+.06*n1[300:1040],PIP)[k&top];W_[(np.abs(d-R0-9)<1.2)&top]=(6,20,18);inn=(d<R0)&top
    W_[inn]=rp(.34+.12*n2[300:1040]+.016*(R0-d)*.8+.05*n1[300:1040],'06201e 0c3430 164e44 246a58 3a8a70 60aa88')[inn];W_[(np.abs(d-R0)<1.1)&top]=(8,34,28)
    cv2.ellipse(im,(160,333),(30,11),0,0,360,(6,20,18),-1);cv2.ellipse(im,(160,333),(28,9),0,0,360,(140,200,156),-1);cv2.ellipse(im,(160,334),(23,6),0,0,360,(10,40,36),-1)
    for v in VAL:
        px,py=pip(v);nx,ny=pnorm(v);tx,ty=ny,-nx
        if ty<0:tx,ty=-tx,-ty
        for s in(-1,1):
            a=np.array([px+nx*s*31,py+ny*s*31]);tip=np.array([px+nx*s*6+tx*30,py+ny*s*6+ty*30]);c=np.array([px+nx*s*27+tx*22,py+ny*s*27+ty*22]);c0=np.array([px+nx*s*16+tx*8,py+ny*s*16+ty*8]);P=np.array(bez([a,c0,tip],14)+bez([tip,c,a+np.array([tx,ty])*16],14),np.int32);cv2.fillPoly(im,[P],(150,214,160));cv2.polylines(im,[P],True,(8,40,30),1);cv2.polylines(im,[np.array(bez([a,c0,tip],14),np.int32)],False,(230,250,214),2)
    # the checkpoint: a bean-shaped lymph node cut open
    y0=1000;X2,Y2=X[y0:],Y[y0:];D=node_shape(X2,Y2)+1.5*nz(DH-y0,300,10,31);q=im[y0:];m1,m2=n1[y0:],n2[y0:]
    lo=(D>-9)&(D<=0);q[lo]=rp(.55+.35*lit(D+9,9)-.1+.05*m1,'3a4a1a 5e7428 88a044 b4c870 dcecA8 f8fcdc'.lower())[lo];q[np.abs(D+9)<1.2]=(14,24,8);sin_=(D>0)&(D<13);q[sin_]=rp(.42+.12*m2+.06*m1,'0c2a22 164438 246250 3c8468')[sin_];q[np.abs(D)<1]=(16,34,14)
    cor=(D>=13);q[cor]=rp(.46+.12*m2+.10*m1,'2c3a6a 42558c 5e76ac 8098c8 a8bce0')[cor];q[np.abs(D-13)<1]=(18,34,60)
    # paracortex -> medulla: cords and sinuses toward the hilum
    dh=np.hypot((X2-NCX)*1.0,(Y2-NCY-150)*.86);an=np.arctan2(Y2-NCY-150,X2-NCX);med=cor&(dh<96+26*m2+9*np.sin(an*7+1));co=np.sin(an*11+2.2*np.sin(dh/17)+1.5*m2);q[med]=rp(.40+.12*m1+.1*m2,'0c2a26 16463c 266453 40866c')[med];z=med&(co>-.1);q[z]=rp(.5+.2*co+.1*m1,'3a3a78 5858a0 7e80c4 aeb2e4')[z];q[med&(np.abs(co+.1)<.12)]=(20,24,56)
    for a in np.linspace(-172,-8,9):           # follicles with pale germinal centres under the capsule
        for f_ in(1,):
            c,s=np.cos(np.radians(a)),np.sin(np.radians(a));x,y=NCX+c*88,NCY+s*156+8;R=np.hypot(X2-x,(Y2-y)*.94);k=(R<23)&(D>15);q[k]=rp(.42+.10*m1-.05*lit(23-R,8),'141e52 24347a 3a4e9e 5a70c0')[k];k=R<14;q[k]=rp(.72-.02*R+.12*m1,'6a7cc0 98a8dc c4cef0 eef2ff')[k];q[(np.abs(R-23)<.9)&(D>15)]=(12,16,48)
    sp=[(x,y) for x,y in zip(r.uniform(20,280,900),r.uniform(1040,1440,900))]
    for x,y in sp:
        dd=D[int(y)-y0,int(x)]
        if dd>16:im[int(y):int(y)+2,int(x):int(x)+2]=(30,38,96)
    # way out at the hilum
    d,_=polyd(X2,Y2,np.array([(150,1386),(152,1430),(146,1520)],float));k=(d<20);q[k]=rp(.95-.05*np.abs(d-15),PIP)[k];q[d<12]=rp(.4+.1*m2,'06201e 0c3430 164e44 246a58')[d<12];q[np.abs(d-20)<1]=(6,20,18)
    # where the pipe pours in through the capsule
    k=(np.hypot((X2-150),(Y2-1024)/1.6)<22)&(D<13);q[k]=rp(.42+.12*m2,'0c2a22 164438 246250 3c8468')[k]
    e=np.clip(1-((X-150)/210)**2*.5,0,1)[...,None];return TW(im*e)
# where the travelling cells lodge: in the rim under the capsule
LODGE=[(NCX+(126-1)*.95*np.cos(a)*.93,NCY-196*.93*np.sin(a)) for a in np.radians([90,82,98,75,105,68,112,86,94,79,101,72,108])]
# ------------------------------------------------------------------ the capsule and the river
RH=960;BX_,BY_,BR=98,250,96;RX0,RX1=204,292
def rwall(Y):return RX0+3*np.sin(Y/37.)+2*np.sin(Y/13.),RX1+3*np.sin(Y/41.+1)+2*np.sin(Y/15.)
def riverworld():
    """returns intact picture, distance field of the ball, river mask"""
    X,Y=grid(RH,300);r=np.random.default_rng(3);n1,n2,n3=nz(RH,300,1.2,13),nz(RH,300,7,14),nz(RH,300,26,15);im=rp(.38+.16*n2+.08*n1+.13*np.sin((X*.8-Y*.4)/7+3*n3),'1a0a2e 2c1446 442260 5e3678 7c5092 9c74ae')
    A,B=rwall(Y);d=np.minimum(X-A,B-X)                # inside > 0
    k=d>-15;im[k]=rp(np.clip(.93-.09*np.abs(d+7),0,1)*(.75+.25*(X<250))+.05*n1,'3a0610 64101c 961e2a c43c40 e46c60 f8a890 ffdcc8')[k];im[np.abs(d+15)<1.2]=(26,4,12);im[np.abs(d+4)<.8]=(120,20,34);c=(X+0*Y)/2+Y/2
    k=d>0;im[k]=rp(.30+.10*n2+.012*np.clip(d,0,40)+.05*n1,'2a0410 48081a 6c1022 90202c b43a3c')[k];im[np.abs(d)<1.1]=(40,4,14)
    # normal gland follicles outside the ball
    D=BR-np.hypot(X-BX_,(Y-BY_)*.98)+1.0*n2
    pts=[(x,y,s) for x,y,s in zip(r.uniform(-10,190,400),r.uniform(-10,RH,400),r.uniform(14,24,400))];P=[]
    for x,y,s in pts:
        if np.hypot(x-BX_,y-BY_)>BR+s+12 and x+s<184 and all(np.hypot(x-a,y-b)>s+c_+3 for a,b,c_ in P):P.append((x,y,s))
    def foll(x,y,s,sick=False):
        x0,x1,y0,y1=int(max(0,x-s-2)),int(min(300,x+s+3)),int(max(0,y-s-2)),int(min(RH,y+s+3));xx,yy=X[y0:y1,x0:x1],Y[y0:y1,x0:x1];R=np.hypot(xx-x,yy-y)*(1+.05*np.sin(3*np.arctan2(yy-y,xx-x)+x));q=im[y0:y1,x0:x1];w=6.5 if sick else 6;k=R<s;q[k]=rp(.55+.1*n1[y0:y1,x0:x1],'7a2c50 a84a68 d07a80 f0b0a0' if not sick else '7a3408 b0601c dc8c38 f8c078')[k];q[np.abs(R-s)<.8]=(44,8,30);k=R<s-w
        q[k]=rp(.75-.02*((xx-x)+(yy-y))+.05*n2[y0:y1,x0:x1],'7a3410 b86a20 e8a040 ffd078 fff0b8' if not sick else '4a1238 6c2050 943c68')[k];q[(np.abs(R-s+w)<.7)]=(70,16,34);n=max(5,int(2*np.pi*(s-w/2)/7.5))
        for i in range(n):
            a=i*2*np.pi/n+x;cx,cy=int(x+(s-w/2)*np.cos(a)),int(y+(s-w/2)*np.sin(a))
            if 1<cx<298 and 1<cy<RH-2:im[cy-1:cy+2,cx-1:cx+2]=(64,16,70);im[cy,cx]=(150,90,160)
    for p in P:foll(*p)
    # the ball: crowded small follicles, a smooth pale capsule
    k=D>-11;im[k]=rp(.30+.62*lit(D+11,24)*.9+.05*n1,'4a2038 7a3c50 aa6470 d49a94 f0ccb8 fff0de')[k];im[np.abs(D+11)<1.2]=(30,6,24);k=D>0;im[k]=rp(.35+.15*n2+.08*n1,'34103a 56204c 7c3458 a04c60')[k];im[np.abs(D)<1]=(44,10,36)
    Q=[]
    for x,y,s in zip(r.uniform(0,200,5000),r.uniform(150,350,5000),r.uniform(7.5,13,5000)):
        if np.hypot(x-BX_,y-BY_)<BR-s-1.5 and all(np.hypot(x-a,y-b)>s+c_+.4 for a,b,c_ in Q):Q.append((x,y,s))
    for p in Q:foll(*p,True)
    return im
def breach(im,k,t=0.):
    """the wall gives way toward the river; k 0..1"""
    if k<=0:return
    y0,y1,x0,x1=BY_-60,BY_+60,166,226;X,Y=grid(y1-y0,x1-x0);X+=x0;Y+=y0;u=(X-172)/40.;w=(4+17*k)*(1+.18*np.sin(X/3.1)+.12*np.sin(X/1.3+2))*(1-.25*np.clip(u,0,1));reach=172+46*min(1,k*1.8);e=np.abs(Y-BY_-2*np.sin(X/5.))-w;g=(e<0)&(X<reach)&(X>170);q=im[y0:y1,x0:x1];n1=nz(y1-y0,x1-x0,2,5);q[g]=rp(.45+.15*n1-.2*np.clip(u-.4,0,1),'4a0c1e 6e1a2c 943440 b45450')[g];k_=(np.abs(e)<1.4)&(X<reach)&(X>170);q[k_]=(255,226,196);k_=(np.abs(e-2.4)<1.)&(X<reach)&(X>170);q[k_]=(70,10,30)
    if k<1:                                      # hairline cracks run ahead
        for a in(-1,1):
            P=np.array([(178+i*4,BY_+a*(w.max()+i*3.2*k)+3*(-1)**i) for i in range(6)],np.int32);cv2.polylines(im,[P],False,(50,8,26),1)
def rbc(r,sq,seed):
    n=2*r+5;c=n//2;x,y=grid(n,n);x-=c;y-=c;a=seed*.7;x,y=x*np.cos(a)+y*np.sin(a),(-x*np.sin(a)+y*np.cos(a))/sq;R=np.hypot(x,y);im=np.zeros((n,n,3),np.uint8);im[R<r+1.2]=(60,4,14);k=R<r;v=.62+.25*np.cos(R/r*4.4+2.6)-.03*(x+y);im[k]=rp(v,'8a0c18 b81c24 de3c38 f8705c ffb09a')[k];return dict(im=im,m=R<r+1.2)
RBC=[rbc(r,s,i) for i,(r,s) in enumerate(((8,.55),(9,.8),(8,1.),(9,.4),(7,.7),(9,.95)))]
_r=np.random.default_rng(8);RS=_r.random((90,4))
def stream(im,t,n=60,sp=260.,h=RH):
    """red cells racing down the river"""
    for i in range(n):
        a,b,c,d=RS[i];u=np.sin(np.pi*(.10+.80*b));y=(a*(h+40)+t*sp*(.55+.45*u))%(h+40)-20;A,B=rwall(y);x=A+10+(B-A-20)*(.5+.5*np.sin(np.pi*(b-.5)))+1.5*math.sin(t*5+i);stamp(im,RBC[i%6],x,y)
def cache(n,f):
    p=A_+n+'.pkl'
    if not os.path.exists(p):pickle.dump(f(),open(p,'wb'))
    return pickle.load(open(p,'rb'))
if __name__=='__main__':
    a,b=drainworld(),riverworld();pickle.dump(a,open(A_+'drain.pkl','wb'));pickle.dump(b,open(A_+'river.pkl','wb'));b=b[:520].copy();stream(b,1.);breach(b,1.);[stamp(b,CF[r],x,y) for r,x,y in((9,176,250),(9,196,254),(11,222,262),(9,236,300),(7,212,280),(11,250,360))]
    c=a.copy();[stamp(c,CP[9],*pip(u)) for u in(.1,.2,.3,.44,.6,.8)];[stamp(c,CP[9],x,y) for x,y in LODGE[:9]]
    q=np.hstack([c[:500],c[500:1000],c[1000:1500],b[:500]]);cv2.imwrite('/home/claude/px/vid/twoexits/t/c.png',cv2.resize(q,None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
