"""painted insides: the small artery, the kidney's filters, the crossing in the eye, the cut heart, the brain vessel, skin in a shoe"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter as gf
HERE='/home/claude/px/vid/quietpressure/'
X,Y=X_,Y_;TL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
n1,n2,n3,n7,n20=noise(H,W,1,8),noise(H,W,2,3),noise(H,W,3,9),noise(H,W,7,4),noise(H,W,20,5)
L_=(18,3,12)
def pt(im,k,pal,v,d=.75):q=ramp(np.clip(v,0,.99),hx(pal) if isinstance(pal,str) else pal,d);im[k]=q[k]
def cache(f,fn,new=False):
    p=HERE+'a/'+f
    if new or not os.path.exists(p):o=fn();pickle.dump(o,open(p,'wb'))
    return pickle.load(open(p,'rb'))
def cel(sx,sy,pal,line,seed,**k):return cells(H,W,sx,sy,hx(pal),line,seed,**k)[0].astype(np.uint8)
def light(d,r=5):
    """bevel light of a distance field"""
    g=gf(np.clip(d,0,r),1.);gy,gx=np.gradient(g);return gx*.6+gy*.78
# ------------------------------------------------ 1 the small artery, cut lengthways. k 0 thin wall .. 1 thick wall
CY=246.;OUT=122.
hw=lambda k:66-41*k
wob=lambda x:3.2*np.sin(x/37.)+1.6*np.sin(x/15.+1)
def artery(k):
    im=cel(27,23,'0a1c30 10304a 184a68 246a88 3a8ea4 70bcc4','0 0 0'.split() and (4,10,22),11,nuc=(3.4,2.8,((26,20,60),(56,44,104),(110,96,160)),.6));im=np.clip(im*(.78+.10*n20[...,None]),0,255).astype(np.uint8)
    V=Y-CY-wob(X);h=hw(k)+1.4*np.sin(X/11.)*k;M_=26+41*k
    for up in(-1,1):
        d=V*up-h;s=X+(9 if up>0 else 0);q=(s/23)%1
        # coat of loose fibres
        a=13.5+M_
        z=(d>a+2)&(d<=a+17);pt(im,z,'3c2030 6e3c44 a46a5c ce9c78 eccba0 fff0d4',.52+.27*np.sin(d*.95+2.2*np.sin(s*.05+1)+1.3*n7)+.05*n2);im[np.abs(d-a-17.4)<1]=L_
        # muscle: long spindle cells packed in rows
        z=(d>12.5)&(d<=a+2);p=(d-13.5)*.92+1.5*np.sin(s*.055)+.7*n7;w=np.sin(p);row=np.floor(p/(2*np.pi));u=(s+row*31)%62
        pt(im,z,'2a0514 520a24 861a34 b8333e dc5a4c f48a6c ffc09a',.46+.25*w+.06*n2-.0035*(d-13)+.10*(up<0)-.05);im[z&((u<1.6))]=(60,8,28)
        nu=z&(((u-31)/9.)**2+((w-.55)/.42)**2<1);im[nu]=(76,24,84);im[nu&(w>.70)&(u<33)]=(156,84,160)
        # pink glassy protein seeping between the inner layer and the muscle
        if k>.3:
            g=(d>12)&(d<12+15*(k-.3)/.7*(.55+.45*np.sin(s*.045+up))+2*n7);pt(im,g,'a4486a cc7088 ea9aa4 fcc4c0 ffe6da',.55+.10*n3+.14*np.sin(d*.6+s*.03))
        e=11+1.7*np.sin(s*.5);z=(d>8.6)&(d<=13.4);im[z]=(70,12,34);im[z&(np.abs(d-e)<1.2)]=(255,214,150);im[z&(np.abs(d-e+.8)<.5)]=(255,246,212)
        z=(d>0)&(d<=9);pt(im,z,'6a1c3c a43854 d06874 f09c98 fed0c0 fff2e6',.64+.2*np.cos((q-.5)*2*np.pi)-.045*d+.03*n2-.08*(up>0));nu=z&(np.abs(q-.5)<.21)&(np.abs(d-4.8)<2.1);im[nu]=(92,36,108);im[nu&(d*-up+0*d<4.6*-up)]=(166,98,170);im[z&(q<.055)&(d>1.4)]=(92,18,42);im[z&(d<1.7)]=(255,234,222)
    lu=np.abs(V)<h;r=V/h;pt(im,lu,'16030c 30061a 540e24 7a1c2e a02e38 c44846',.56-.42*np.abs(r)**1.8+.05*n3+.07*np.sin(X/7+n7)*(np.abs(r)>.35)-.05*r,.9);im[np.abs(np.abs(V)-h)<.9]=(44,4,18);return im
NK=9
def _arts():return [artery(i/(NK-1)) for i in range(NK)]
_r=np.random.default_rng(5);CEL=[(_r.uniform(),_r.uniform(-1,1),int(_r.integers(8)),_r.uniform(0,6.28)) for _ in range(60)]
def rs(a,f):return cv2.resize(a,(max(3,int(round(a.shape[1]*f))),max(3,int(round(a.shape[0]*f)))),interpolation=0)
RBS=[rs(a,.92) for a in RB[0]];RBM=[rs(a,.62) for a in RB[0]]
def vessel(t,k,ph,trav,push=1.,hot=1.):
    """k thickness, ph beat phase 0..1, trav how far the blood has travelled (px)"""
    im=ART[int(round(cl(k)*(NK-1)))].copy();h=hw(round(cl(k)*(NK-1))/(NK-1));o=[]
    n=int(lp(46,30,k))
    for u,v,j,p in CEL[:n]:
        x=(u*380+trav*(1-.30*v*v))%380-40;o.append((x,CY+wob(x)+v*(h-(11 if k<.6 else 9))+1.2*math.sin(t*5+p),j,p))
    for x,y,j,p in o:M.spr(im,(RBS if k<.62 else RBM)[int(j+t*4+p)%8],x,y)
    # the beat: a bulge that runs along the wall, brightest at its front
    xf=-70+ph*2.0*440;A=push*np.where(np.arange(W)<xf,np.exp(-((np.arange(W)-xf)/78.)**2),np.exp(-((np.arange(W)-xf)/26.)**2))*(9.5-3.2*k)
    V=Y-CY-wob(X);a=np.abs(V);f=np.where(a<h,a/h,np.clip(1-(a-h)/105,0,1)**1.2);src=a-A[None]*f;im=cv2.remap(im,X.astype(np.float32),(CY+wob(X)+np.sign(V)*src).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE)
    if push>0:
        d=a-(h+A[None]);z=(np.abs(d)<7)&(np.abs(X-xf)<34)&(TL<hot*(1-np.abs(X-xf)/34)*(1.1-np.abs(d)/9));im[z]=np.clip(im[z]*.25+np.array([255,226,120])*.80,0,255)
    return im,h
# ------------------------------------------------ 2 the kidney's filter: a ball of tiny vessels in a cup. k 0 healthy .. 1 scarred
GC=(150,238)
def _loops(seed=6,n=15):
    r=np.random.default_rng(seed);o=[]
    for i in range(n):
        a=-1.57+r.uniform(-.25,.25)+i*2*math.pi/n;R=r.uniform(56,72);b=r.uniform(.24,.44);p0=(0,-46);p=[p0,(math.cos(a-b)*R*.62,math.sin(a-b)*R*.62),(math.cos(a-b*.7)*R*1.02,math.sin(a-b*.7)*R*1.02),(math.cos(a)*R*1.18,math.sin(a)*R*1.18),(math.cos(a+b*.7)*R*1.02,math.sin(a+b*.7)*R*1.02),(math.cos(a+b)*R*.6,math.sin(a+b)*R*.6),(r.uniform(-18,18),r.uniform(-26,22))];o.append((np.array(bez(p[:4],14)+0),np.array(bez(p[3:],14)),r.uniform(6.6,8.4)))
    r.shuffle(o);return o
def _tub():
    """neighbouring tubes cut across"""
    im=np.zeros((H,W,3),np.uint8);pt(im,np.ones((H,W),bool),'1c0a24 341238 501e4c 6e3060 8c4874',.45+.16*np.sin((X+Y*.6)*.32+2*n7)+.07*n2);r=np.random.default_rng(9);P=[]
    for _ in range(4000):
        x,y=r.uniform(-10,310),r.uniform(-10,530);R=r.uniform(24,35)
        if math.hypot(x-GC[0],y-GC[1])<104+R or any(math.hypot(x-a,y-b)<R+c+2 for a,b,c,_ in P):continue
        if abs(x-150)<34 and y<150:continue
        P.append((x,y,R,r.integers(3)))
    for x,y,R,j in P:
        a=np.arctan2(Y-y,(X-x)*1.0);d=np.hypot(X-x,Y-y)+1.5*np.sin(a*3+x);k=d<R;pal=['3a1238 6a2450 9c4066 c86a7c e89a98 fcccba','2c1850 4c2c78 7448a0 a070c4 caa2e0 ecd2f6','4a1a20 7c3430 b05a44 d88a64 f2b88c fee2bc'][j];c=max(6,int(R/3.1));q=(a/(2*np.pi)*c)%1
        pt(im,k,pal,.60-.30*((X-x)*.5+(Y-y)*.7)/R+.05*n2-.10*(np.abs(q-.5)>.38));im[k&(np.abs(q)<.045)&(d>R*.42)]=(40,8,34);nu=k&(((q-.5)*2*np.pi/c*d/4.6)**2+((d-R*.70)/4.2)**2<1);im[nu]=(70,22,90);im[nu&(d<R*.68)]=(140,84,164)
        k=d<R*.42;pt(im,k,'0c0616 1a0c28 2c163e',.5+.1*n2);im[np.abs(d-R*.42)<1]=(255,214,206);im[np.abs(d-R)<1.2]=(18,4,20)
    return im
LOOPS=_loops()
def glom(k,tub):
    im=tub.copy();x,y=X-GC[0],Y-GC[1];a=np.arctan2(y,x);D=np.hypot(x,y/1.02)+2.*np.sin(a*3+1)
    # feeding vessel in, vessel out (above); its own wall gets thick too
    for sx,rr,p in((-1,15,[(-1,-58),(-8,-92),(-34,-130),(-50,-190),(-52,-300)]),(1,11,[(1,-58),(10,-92),(34,-126),(56,-180),(66,-300)])):
        P=np.array(bez([(GC[0]+sx*14+q[0],GC[1]+q[1]) for q in p],22));d,u=polyd(X,Y,P);r=rr+0*u;w=(4.5+ (6 if sx<0 else 3)*k);z=(d<r+w);im[d<r+w+1.6]=L_;pt(im,z,'52102a 8c2a3c c4504e ea8468 ffc09c',.62+.2*np.sin(d*1.3)-.02*(X-GC[0]-sx*30)*.5+.05*n2);z=d<r-1.4*k*2;pt(im,z,'38061a 7a1226 b8262e e2483e',.7-.5*(d/r)**2+.06*n2);im[np.abs(d-r+2.8*k)<.9]=(255,214,196)
    cap=D<98;im[D<101]=L_;pt(im,cap,'6a2a50 a05070 d08894 f4c0b4 ffe8da',.62+.16*np.sin(D*(1.0+.0*k)+n7)-.12*(x*.5+y*.7)/98+.05*n2);inn=D<90-9*k;pt(im,inn,'180a2c 281244 3c1e5e 54307a',.50+.10*n3-.18*(x*.5+y*.7)/90);im[np.abs(D-(90-9*k))<1]=(255,226,214)
    c=int(26);q=(a/(2*np.pi)*c)%1;nu=((q-.5)*2*np.pi/c*D/6.)**2+((D-(94-4*k))/2.6)**2<1;im[nu]=(96,34,100)
    s=1-.34*k;y0=-10*k
    order=LOOPS;dead=[(i*7%len(order))/len(order) for i in range(len(order))]
    for i,(A,B,r) in enumerate(order):
        g=cl((k*1.55-dead[i]*.55));P=np.concatenate([A,B])*s+[GC[0],GC[1]+y0+ (1-s)*-20];d,u=polyd(X,Y,P);R=r*(1-.30*g);z=d<R;im[d<R+1.5]=(26,4,20) if g<.6 else (62,50,58)
        lt=light((R-d)*z,6);live=ramp(np.clip(.50+.30*lt+.04*n2,0,.99),hx('5a0c22 941a2c c8323a ec5c4e ff9474 ffd2b0'),.8);de=ramp(np.clip(.52+.28*lt+.10*np.sin(d*1.6+i)+.05*n2,0,.99),hx('6a5a60 8e7c80 b2a2a0 d2c6be ece4da fffaf0'),.8);w=(TL<g);im[z]=np.where(w[...,None],de,live)[z]
        # foot cells hugging the loop
        for j in(8,18):
            p=P[j]
            if g<.7:cv2.ellipse(im,(int(p[0]),int(p[1])),(5,4),i*40,0,360,(60,20,80),-1);cv2.ellipse(im,(int(p[0])-1,int(p[1])-1),(3,2),i*40,0,360,(170,110,190),-1)
    if k>.35:   # bands of scar across the ball
        z=(D<78*s)&(np.abs(np.sin((x*.8+y)*.085+n7*.5))<.30*(k-.35)/.65);pt(im,z,'8a7a7c b0a29e d4cac0 f2ece0',.6+.2*np.sin((x-y)*.5+n3))
    return im,LOOPS
def _gloms():t=_tub();return [glom(i/6,t)[0] for i in range(7)]
GPATH=[np.concatenate([A,B]) for A,B,_ in LOOPS]
def filt(t,k):
    im=GLO[int(round(cl(k)*6))].copy();s=1-.34*k
    for i,P in enumerate(GPATH):                          # red cells run through the loops that still live
        if (i*7%len(LOOPS))/len(LOOPS)*.55+.45<k*1.55:continue
        for j in range(3):
            q=P[int(((t*.9+j/3+i*.13)%1)*(len(P)-1))]*s+[GC[0],GC[1]-10*k-(1-s)*20];x,y=int(q[0]),int(q[1]);cv2.circle(im,(x,y),3,(110,8,26),-1);cv2.circle(im,(x,y),2,(255,120,96),-1);im[y-1,x-1]=(255,220,200)
    r=np.random.default_rng(2)
    for i in range(int(34*(1-k)*1)):                       # filtered drops
        a=r.uniform(0,6.28);q=(t*r.uniform(.7,1.1)+r.random())%1;R=lp(66,86,q);x,y=int(GC[0]+math.cos(a)*R),int(GC[1]+math.sin(a)*R)
        if not(y<GC[1]-50 and abs(x-150)<40):im[y-1:y+1,x-1:x+1]=(255,226,120)
    return im
# ------------------------------------------------ 3 back of the eye: stiff artery over a soft vein. k 0..1
VP=np.array(bez([(-30,120),(50,180),(120,226),(170,270),(240,330),(340,400)],50));AP_=np.array(bez([(330,60),(262,130),(196,196),(140,262),(84,340),(20,470),(-10,560)],50))
XP=(158.,247.)
def cross_(k):
    im=np.zeros((H,W,3),np.uint8);u=(X+Y*.35);v=.52+.06*n20+.04*n2+.05*np.sin((Y-X*.32+7*n7)*.62)*.9;pt(im,np.ones((H,W),bool),'7a1a0a b03812 da5c1e f28436 fcae5c ffd694',v,.9)
    r=np.random.default_rng(3)                             # small side vessels
    for i in range(12):
        x,y=r.uniform(0,300),r.uniform(0,520);a=r.uniform(0,6.28);P=np.array(bez([(x,y),(x+40*math.cos(a),y+40*math.sin(a)),(x+80*math.cos(a+.6),y+80*math.sin(a+.6)),(x+120*math.cos(a+.3),y+120*math.sin(a+.3))],12)).round().astype(np.int32);cv2.polylines(im,[P],False,(150,34,20),2);cv2.polylines(im,[P],False,(206,70,40),1)
    d,t_=polyd(X,Y,VP);g=np.hypot(X-XP[0],Y-XP[1]);side=(X-XP[0])*.7+(Y-XP[1])*.7        # vein flows from lower right to upper left (towards the disc)
    R=21*(1-.86*k*np.exp(-(g/(24+24*k))**2))+8*k*np.exp(-((side-84)/36.)**2)*(side>0)
    sh=np.hypot(0,0);k_=d<R+5;im[k_&(TL<.5)]=(im[k_&(TL<.5)]*.68).astype(np.uint8);im[d<R+1.6]=(40,4,24);z=d<R;lt=light((R-d)*z,9);pt(im,z,'2c0424 4c0a34 721644 962a50 b84a60 dc7c80',.44+.30*lt+.05*n2-.10*(d/R)**2);z=(d<2.0)&(R>8);im[z&(TL<.7)]=(236,150,150)
    d,t_=polyd(X,Y,AP_);R=15.;w=3+7.5*k;k_=(d<R+w+5);sk=np.roll(np.roll(k_,5,0),5,1)&~k_;im[sk]=(im[sk]*.6).astype(np.uint8)
    im[d<R+w+1.6]=(52,8,8);z=d<R+w;lt=light((R+w-d)*z,8);A=ramp(np.clip(.56+.30*lt+.05*n2,0,.99),hx('6a0c10 a41c18 d83c26 f46a40 ffa474 ffdcb8'),.8);C_=ramp(np.clip(.52+.30*lt+.05*n2+.09*np.sin(d*1.5),0,.99),hx('5a2408 8c4210 bc6a20 e29a3e f8c874 fff0c0'),.8);im[z]=np.where((TL<k*1.1)[...,None],C_,A)[z]
    z=d<R*(.72-.24*k);pt(im,z,'8c1016 c4261e ee4e30 ff8658',.75-.5*(d/R)**2*1.6+.05*n2);z=(d<2.6+1.6*k);im[z]=(255,214,150) if k<.5 else (255,244,204)
    return im
def _cros():return [cross_(i/7) for i in range(8)]
VL=np.r_[0,np.cumsum(np.hypot(*np.diff(VP,axis=0).T))];AL=np.r_[0,np.cumsum(np.hypot(*np.diff(AP_,axis=0).T))]
def on(P,L,s):return float(np.interp(s,L,P[:,0])),float(np.interp(s,L,P[:,1]))
def crossing(t,k):
    im=CRO[int(round(cl(k)*7))].copy();Lm=VL[-1];r=np.random.default_rng(8);sx=float(VL[int(np.argmin(np.hypot(*(VP-XP).T)))])
    MA=ACM
    for i in range(20):                                    # venous cells crowd before the pinch
        v=r.uniform(-1,1);u=(r.random()-t*lp(.26,.06,k))%1;s=u*Lm;x,y=on(VP,VL,s);q=RBM[int(i+t*3)%8]
        if abs(s-sx)<34+16*k:continue
        if k>.4 and s<sx and i%3:continue
        M.spr(im,VCE[int(i+t*3)%8],x-v*8*.7,y+v*8)
    for i in range(12):
        s=((r.random()+t*.62)%1)*AL[-1];x,y=on(AP_,AL,s);M.spr(im,RBT[int(i+t*5)%8],x+r.uniform(-3,3),y)
    return im
RBT=[rs(a,.52) for a in RB[0]]
def dk(a):b=a.copy();b[...,:3]=np.clip(a[...,:3]*np.array([.62,.50,.86]),0,255).astype(np.uint8);return b
VCE=[dk(rs(a,.60)) for a in RB[0]]
ACM=None
# ------------------------------------------------ 4 the heart cut across: left ventricle ring (viewer's right), thin right ventricle wrapped round it
HX,HY=172,248
def ring(k,sq):
    im=bgd('0a0a1c 121230 1c1e46 2a3062 3c4684',5,(150,250,140));x,y=X-HX,Y-HY;a=np.arctan2(y,x);D=np.hypot(x,y)
    Ro=104-3*sq+2.0*np.sin(a*3+.6);Ri=(64-34*k)*(1-(.20+.10*k)*sq)
    ri=Ri+(2.6-.8*k)*np.sin(a*9+1)+1.5*np.sin(a*14)+ (1.5)*n7*.6
    # right ventricle: crescent on his right (our left)
    xr,yr=X-(HX-62),Y-(HY+4);rv=np.hypot(xr/ (92.-4*sq),yr/(100.-4*sq));o=(rv<1);fat=(rv<1.07)|(D<Ro+7);im[(rv<1.095)|(D<Ro+10)]=L_;pt(im,fat,cells(H,W,11,10,hx('6e4210 a06c1c cc982e e8c050 f8de80 fff4bc'),(80,46,12),4)[0] if 0 else '6e4210 a06c1c cc982e e8c050 f8de80 fff4bc',.52+.14*n3+.10*n2-.10*(x*.5+y*.7)/110)
    im[(np.abs(rv-1)<.012)&(D>Ro)]=L_;m=o&(D>Ro-2);pt(im,m,'2c0812 581420 8a2830 b84440 dc6e58 f6a484',.52+.18*np.sin(rv*70+2*n7)+.05*n2-.12*(xr*.5+yr*.7)/100)
    c=(rv<.885)&(D>Ro+4)&(np.abs(yr)<84);pt(im,c,'0a0618 180e34 281a52 3c2c72 584690',.46+.10*n3-.16*(xr*.5+yr*.7)/90+.10*np.sin(Y/6.+n7));e=c&(cv2.erode(c.astype(np.uint8),np.ones((3,3)))==0);im[e]=(236,170,170)
    for j in range(7):
        yy=HY-62+j*20;xx=HX-62-int(80*math.sqrt(max(0,1-((yy-HY-4)/90.)**2)));cv2.line(im,(xx+2,yy),(xx+15,yy+5),(150,58,62),4);cv2.line(im,(xx+2,yy-1),(xx+13,yy+3),(222,120,106),1)
    # left ventricle: rings of muscle fibre that wind round
    m=D<Ro;im[D<Ro+1.6]=L_;q=(D-ri)/(Ro-ri);w=np.sin(D*(.92)+1.6*np.sin(a*3+D*.03)+n7*.9);st=np.sin(a*46+D*.10+2*n7)
    pt(im,m,'2a0510 560c1c 881c26 b83632 de5c44 f68c62 ffc294',.50+.20*w+.07*st+.05*n2-.15*(x*.5+y*.75)/104+.06*np.sin(np.clip(q,0,1)*3.14));im[m&(w<-.86)&(n3>.1)]=(70,10,26)
    c=D<ri;im[D<ri+1.8]=(255,196,170);im[D<ri+.4]=(40,4,16);pt(im,c,'1a0410 380a1c 5e1226 861e2e',.52+.06*n3-.30*(x*.5+y*.75)/60)
    for aa in(.95,2.75):                                    # papillary muscles
        rr=Ri*.70;px,py=HX+math.cos(aa)*rr,HY+math.sin(aa)*rr;s=.62+.38*(1-k*.45)
        z=((X-px)/(15*s))**2+((Y-py)/(14*s))**2;im[z<1.2]=L_;pt(im,z<1,'4a0c1a 8a2028 c44440 ee7a5c ffb890',.60-.28*((X-px)*.5+(Y-py)*.7)/12+.10*np.sin(z*9)+.04*n2)
    for (gx,gy) in((HX-46,HY-101),(HX-46,HY+100),(HX+104,HY-26)):            # coronary branches in the fat
        cv2.circle(im,(int(gx),int(gy)),7,L_,-1);cv2.circle(im,(int(gx),int(gy)),6,(196,48,48),-1);cv2.circle(im,(int(gx),int(gy)),3,(90,8,24),-1);cv2.circle(im,(int(gx)-2,int(gy)-2),1,(255,190,170),-1);cv2.circle(im,(int(gx)+11,int(gy)+4),5,L_,-1);cv2.circle(im,(int(gx)+11,int(gy)+4),4,(66,80,170),-1)
    return im
def _rings():return [[ring(i/7,j/4) for j in range(5)] for i in range(8)]
def cutheart(t,k,sq):
    im=RIN[int(round(cl(k)*7))][int(round(cl(sq)*4))].copy();R=(64-34*k)*(1-(.20+.10*k)*sq)-9;r=np.random.default_rng(4)
    for i in range(int(lp(26,7,k))):
        a=r.uniform(0,6.28)+t*.7;q=math.sqrt(r.random())*R;M.spr(im,RBT[int(i+t*4)%8],HX+math.cos(a)*q,HY+math.sin(a)*q)
    return im
# ------------------------------------------------ 5 a small artery deep in the brain; its wall balloons, then gives way
BP=np.array(bez([(120,560),(128,440),(150,350),(150,262),(146,170),(170,70),(168,-40)],50));BB1=np.array(bez([(150,330),(196,296),(250,280),(330,240)],20));BB2=np.array(bez([(148,200),(100,160),(56,120),(-20,100)],20));BX_,BY_=182,250
def _braintis():
    im=np.zeros((H,W,3),np.uint8);pt(im,np.ones((H,W),bool),'181230 281e4a 3c2e68 564688 7664a6',.46+.10*n20+.06*n2+.06*np.sin((X*.7-Y+9*n7)*.35));r=np.random.default_rng(12)
    for i in range(120):                                   # fibres
        x,y=r.uniform(-20,320),r.uniform(-20,540);a=r.uniform(-.9,.2);L=r.uniform(50,120);P=np.array(bez([(x,y),(x+L*.3*math.cos(a+.3),y+L*.3*math.sin(a+.3)),(x+L*.7*math.cos(a-.2),y+L*.7*math.sin(a-.2)),(x+L*math.cos(a),y+L*math.sin(a))],10)).round().astype(np.int32);c=[(92,80,148),(120,104,176),(70,58,120)][i%3];cv2.polylines(im,[P],False,c,1)
    cs=[]
    for i in range(400):
        x,y=r.uniform(0,300),r.uniform(0,520)
        if min(np.hypot(*(np.concatenate([BP,BB1,BB2])-[x,y]).T))<36 or math.hypot(x-BX_,y-BY_)<66 or any(math.hypot(x-a,y-b)<48 for a,b in cs):continue
        cs.append((x,y));star=i%3==0;n=7 if star else 5;c=((196,150,96),(236,200,140)) if star else ((214,140,190),(250,200,226))
        for j in range(n):
            a=j*6.28/n+r.uniform(-.3,.3);L=r.uniform(18,34);P=np.array(bez([(x,y),(x+L*.5*math.cos(a),y+L*.5*math.sin(a)),(x+L*math.cos(a+.3),y+L*math.sin(a+.3))],8)).round().astype(np.int32);cv2.polylines(im,[P],False,(20,10,36),4);cv2.polylines(im,[P],False,c[0],2);e=P[-1]
            for s in(-.5,.5):cv2.line(im,tuple(map(int,e)),(int(e[0]+8*math.cos(a+s)),int(e[1]+8*math.sin(a+s))),c[0],1)
        M.blob(im,x,y,9,8,hx('3a1a4a 7a4486 b47cb4 e0b0d8 fbe2f4') if not star else hx('4a2c14 8a5c2c c4924c ecc684 fff0c8'),(20,10,36),i);cv2.circle(im,(int(x),int(y)),3,(60,24,90),-1);im[int(y)-1,int(x)-1]=(200,150,220)
    return im
def bves(k,bt):
    im=bt.copy();D=np.full((H,W),99.)
    def u_(d,r):
        nonlocal D
        D=np.minimum(D,d-r)
    for P,r in((BP,15),(BB1,8),(BB2,8)):d,u=polyd(X,Y,P);u_(d,r*(1-.25*u*(r<10)))
    b=k;d=np.hypot((X-BX_+ (1-b)*24)/1.05,(Y-BY_)/1.0)-(8+27*b)
    kk=9.;hh=np.clip(.5+.5*(d-D)/kk,0,1);D2=d*(1-hh)+D*hh-kk*hh*(1-hh);bz=np.exp(-(np.maximum(0,d+3)/7.)**2)*b;w=6.5-4.2*bz
    sh=np.roll(np.roll(D2<w,6,0),5,1)&~(D2<w);im[sh]=(im[sh]*.55).astype(np.uint8)
    im[D2<w+1.6]=L_;z=D2<w;lt=light((w-D2)*z,12);pt(im,z,'520c20 8c1e2c c43c3c ea6a54 ffa47c ffd8b4',.52+.32*lt+.10*np.sin(D2*2.)+.05*n2);z=D2<0;pt(im,z,'30051a 5e0c20 961a28 c83232 ee5a48',np.clip(.34-.020*D2,0,.82)+.05*n2+.05*np.sin(Y/6+n7));im[np.abs(D2)<.9]=(255,206,186)
    if b>.4:z=(D2<w)&(d>-9)&(d<4)&(X>BX_)&(TL<(b-.4)*1.0);im[z]=(255,150,130)
    return im
def _bves():t=_braintis();return dict(tis=t,v=[bves(i/6,t) for i in range(7)])
_br=np.random.default_rng(3);SPL=[(_br.normal(0,.62),_br.uniform(.25,1.)**.7,_br.uniform(0,6.28),int(_br.integers(8))) for _ in range(190)]
def brainv(t,k,q=-1.,ph=0.):
    """k bulge, q seconds since it gave way"""
    kk=cl(k+.05*math.sin(ph*6.28)*(k<1));im=BRV['v'][int(round(kk*6))].copy();r=np.random.default_rng(8)
    if q>=0:
        # blood spreads between the cells (a dark, soft-edged pool, no spray)
        R=100*(1-math.exp(-q*3.2));d=np.hypot((X-BX_-22-.34*R),(Y-BY_+4)*1.06)-R+9*n7+5*n20;z=(d<0)&(TL<np.clip(-d/16,0,.93));pt(im,z,'3a0414 640a1c 921824 bc2c2e',.56+.10*n3+.10*n2-.10*np.clip(1+d/30,0,1));
        for a,s,p,j in SPL:
            f=s*(1-math.exp(-q*3.6));x,y=BX_+26+math.cos(a)*f*120,BY_-2+math.sin(a)*f*104
            if q>s*.12:M.spr(im,RBT[(j+int(t*3))%8],x+1.5*math.sin(t*4+p),y+1.5*math.cos(t*3+p))
    sp=.55
    for i in range(34):
        s=((r.random()+t*sp)%1);x,y=on(BP,BLn,s*BLn[-1]);o=r.uniform(-7,7)
        if q>=0 and y<BY_:                             # flow beyond the burst falls away
            if i%3:continue
        M.spr(im,RBT[int(i+t*5)%8],x+o,y)
    for i in range(int(9*k)):
        a=r.uniform(0,6.28)+t*1.6;R=r.uniform(4,20);M.spr(im,RBT[int(i+t*4)%8],BX_-4+math.cos(a)*R,BY_+math.sin(a)*R)
    return im
BLn=np.r_[0,np.cumsum(np.hypot(*np.diff(BP,axis=0).T))]
# ------------------------------------------------ 6 skin of the heel under a tight shoe, magnified
def skin(k):
    im=np.zeros((H,W,3),np.uint8);T=10+46*k;xs=236+2*np.sin(Y/40.);d=xs-X                     # depth from the surface, to the left
    pt(im,np.ones((H,W),bool),cells(H,W,10,10,hx('6e4a14 a07422 cca03a ecc860 fbe69a'),(88,54,20),3)[0] if 0 else '6a1c2a 9a3a42 c8645e e8948a fac4b4',.52+.20*np.sin((X*.35+Y*.9)*.35+3*n7)+.06*n2)
    f=cel(24,22,'7a4a10 ac7a22 d8a83c f2cc66 fdeaa2','x' and (92,54,18),5);z=d>150;im[z]=f[z]
    ed=T+22+9*np.sin(Y/9.+.4*np.sin(Y/31.));z=d<ed+0;pt(im,z&(d>=T),'4a1444 7a2a62 a84a7c d07a98 f0aeb8',.56+.05*n2-.010*(ed-d));c=cel(8,8,'4a1444 7a2a62 a84a7c d07a98 f0aeb8',(52,12,50),7,nuc=(2.,2.,((60,20,90),(90,40,120),(150,96,180)),1.));z2=z&(d>=T);im[z2]=c[z2];im[np.abs(d-ed)<1.2]=(60,10,46)
    z=(d<T)&(d>=0);pt(im,z,'8a5a34 b88654 deb884 f6e0b4 fffae2',.58+.26*np.sin(d*1.25+1.4*np.sin(Y/21.)+n7*.8)+.05*n2-.05*(d>T-5));im[np.abs(d-T)<1.]=(110,60,40)
    for y0 in(70,170,280,390,470):P=np.array(bez([(-10,y0+30),(40,y0+10),(xs[0,0]-T-52,y0+8),(xs[0,0]-T-40,y0),(xs[0,0]-T-52,y0-10),(40,y0-12),(-10,y0-2)],20)).round().astype(np.int32);cv2.polylines(im,[P],False,(60,6,26),6);cv2.polylines(im,[P],False,(222,60,60),4);cv2.polylines(im,[P-[0,1]],False,(255,160,140),1)
    im[d<0]=(12,8,14);return im
def shoe_in(im,push):
    x0=238-7*push;z=X>x0;q=X-x0;pt(im,z,'1a0c0c 3a1c14 623420 8c5230 b47848 daa474',.52-.004*q+.06*n2+.05*n3+.10*(q<4));im[z&(q<2)]=(18,8,10);z=(np.abs(q-15)<1.6)&(np.floor(Y/7)%2==0);im[z]=(250,226,180);z=(q>24)&(q<34);pt(im,z,'c0a888 e4d2b0 fff4d8',.5+.3*np.sin(Y*.8+q));return im
ART=cache('art.pkl',_arts);GLO=cache('glo.pkl',_gloms);CRO=cache('cro.pkl',_cros);RIN=cache('rin.pkl',_rings);BRV=cache('brv.pkl',_bves);SKI=cache('ski.pkl',lambda:[skin(i/6) for i in range(7)])
if __name__=='__main__':
    o=[vessel(.3,0,.25,100)[0],vessel(.3,1,.2,100)[0],filt(.2,0),filt(.2,1),crossing(.2,0),crossing(.2,1),cutheart(.2,0,0),cutheart(.2,1,.5),brainv(.2,.3),brainv(.2,1),brainv(.2,1,.5),shoe_in(SKI[6].copy(),.5)]
    cv2.imwrite(HERE+'t/an.png',np.concatenate([np.concatenate(o[:6],1),np.concatenate(o[6:],1)],0)[...,::-1])
