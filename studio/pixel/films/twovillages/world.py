"""two villages painted at any scale, seen from above at a slant. World units: 300 x 520"""
from kit import *
SAND=hx('2a1420 4a2430 6c3838 8c5040 a86c48 c28a58 d8aa74 ecca98')
WALLA=hx('32121a 5a2222 843a2a a85636 c87a4c e2a06c f4c894 ffe8c4')
ROOFA=hx('3a1a22 64302e 8c4c3a b06e4c cc9264 e4b684 f6d8ac fff0d0')
STON=hx('0e1a30 1a2c44 2a4256 3e5a6a 567480 72909a 94aeb4 bccfd0')
GRAS=hx('08201c 0e322a 164836 206044 317a50 4a945e 70b074 a4d098')
WALLB=hx('1c2440 38466a 5c6e92 8698b6 aebcd2 d0dae6 eaf0f4 ffffff')
ROOFB=hx('081e38 0e3052 164872 226494 3a84b2 5ea6cc 90c8e2 c8e8f4')
LEAF=hx('06180e 0c2c18 164624 246434 3a8446 5ca65c 8ac87e c4e8b0')
PALM=hx('0a1a10 143018 224a20 38682a 588a38 80ac4c aecc6c dcec9c')
WOODP=hx('1a0a0c 341614 522820 74402c 98603e bc8658 dcb080 f6dab0')
WAT=hx('08183c 0e2c5c 184a86 2670b0 44a0d4 7cccec b8ecfa f0ffff')
_n=[noise(512,512,s,k) for s,k in((14,1),(5,2),(1.6,3))]
class P:
    def __init__(s,S,W0=300,H0=520):
        s.S=S;s.h,s.w=int(H0*S),int(W0*S);s.im=np.zeros((s.h,s.w,3),np.uint8);s.Y,s.X=np.mgrid[0:s.h,0:s.w].astype(np.float32)/S
        s.B=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];s.e=1/S
    def nz(s,i,f=1.):return _n[i][(s.Y*f).astype(int)%512,(s.X*f).astype(int)%512]
    def box(s,x0,y0,x1,y1):
        S=s.S;return slice(max(0,int(y0*S)),max(0,min(s.h,int(math.ceil(y1*S))+1))),slice(max(0,int(x0*S)),max(0,min(s.w,int(math.ceil(x1*S))+1)))
    def fill(s,z,m,v,p):
        v=np.broadcast_to(np.asarray(v,np.float32),m.shape);q=np.clip(np.floor(np.clip(v,0,.99)*len(p)+(s.B[z]-.5)*.85),0,len(p)-1).astype(int);s.im[z][m]=p[q[m]]
    def dark(s,z,m,k=.5):s.im[z][m]=(s.im[z][m]*np.array([k,k,min(1,k*1.18)])).astype(np.uint8)
    def line(s,z,m,c=(20,8,16)):s.im[z][m]=c
    def rect(s,x0,y0,x1,y1,v,p,ol=True):
        e=s.e*(1.15 if s.S>1.5 else 1.);z=s.box(x0-e,y0-e,x1+e,y1+e);X,Y=s.X[z],s.Y[z]
        if not X.size:return
        if ol:s.line(z,(X>=x0-e)&(X<=x1+e)&(Y>=y0-e)&(Y<=y1+e))
        m=(X>=x0)&(X<=x1)&(Y>=y0)&(Y<=y1);s.fill(z,m,v(X,Y) if callable(v) else v,p)
    def ell(s,x,y,rx,ry,v,p,ol=True,cut=None):
        e=s.e*1.2;z=s.box(x-rx-2*e,y-ry-2*e,x+rx+2*e,y+ry+2*e);X,Y=s.X[z],s.Y[z]
        if not X.size:return
        d=np.hypot((X-x)/rx,(Y-y)/ry);k=np.ones(d.shape,bool) if cut is None else Y<cut
        if ol:s.line(z,(np.hypot((X-x)/(rx+e),(Y-y)/(ry+e))<=1)&k)
        u,w=(X-x)/rx,(Y-y)/ry;s.fill(z,(d<1)&k,v(u,w) if callable(v) else v,p)
    def shade(s,pts,k=.5):
        a=np.array(pts,float);z=s.box(a[:,0].min(),a[:,1].min(),a[:,0].max(),a[:,1].max());h,w=s.im[z].shape[:2]
        if not h*w:return
        m=np.zeros((h,w),np.uint8);cv2.fillPoly(m,[np.round(a*s.S-np.array([z[1].start,z[0].start])).astype(np.int32)],1);s.dark(z,m>0,k)
ball=lambda u,w:.62-.30*u-.34*w-.22*(u*u+w*w)
def houseA(q,x,y,w,d,h,sd=0,dome=False):
    r=np.random.default_rng(sd);sh=h*.75;q.shade([(x+w,y-h-d+4),(x+w+sh,y-d+6),(x+w+sh,y+sh*.34),(x+sh*.5,y+sh*.34),(x,y)],.5)
    f=r.uniform(-.05,.06)
    q.rect(x,y-h,x+w,y,lambda X,Y:.62+f-.16*(X-x)/w-.20*(Y-y+h)/h+.10*q_n(q,X,Y,1)+.05*q_n(q,X,Y,2)-.25*(Y>y-1.6),WALLA)
    for i in range(int(w//6)):q.ell(x+3.4+i*6,y-h+3.2,.9,.9,.12,WOODP,False)
    q.rect(x-1,y-h-d,x+w+1,y-h,lambda X,Y:.86-.10*(X-x)/w+.05*q_n(q,X,Y,2),ROOFA)
    q.rect(x+2.2,y-h-d+2.4,x+w-2.2,y-h-1.8,lambda X,Y:.60+f-.12*(X-x)/w+.12*q_n(q,X,Y,1)-.30*((Y<y-h-d+5)|(X<x+4.6)),ROOFA,False)
    if dome:
        q.shade([(x+w*.5,y-h-d*.25),(x+w*.95,y-h-d*.35),(x+w*.9,y-h-1),(x+w*.55,y-h-1)],.62);q.ell(x+w*.5,y-h-d*.42,w*.27,d*.50,ball,WALLB[2:],True,y-h-d*.10)
    else:
        q.rect(x+w*.60,y-h-d*.62,x+w*.84,y-h-d*.34,.40,WOODP);q.ell(x+w*.26,y-h-d*.45,2.6,2.8,ball,WALLA)
    c=x+w*r.uniform(.3,.62);q.rect(c-3.4,y-h*.62,c+3.4,y,lambda X,Y:.34+.14*(np.abs((X-c)%2.3-1.1)<.5),WOODP);q.ell(c,y-h*.62,3.4,3,.24,WOODP,True,y-h*.60)
    for a in(.12,.84):
        X0=x+w*a
        if abs(X0-c)>7:q.rect(X0-2,y-h*.72,X0+2,y-h*.42,lambda X,Y:.16+.5*((Y>y-h*.52)&(X<X0)),hx('180a20 3a1c30 7c4a30 ffc060 ffe8a0'))
def q_n(q,X,Y,i):return _n[i][(Y*(1 if i<2 else 2.)).astype(int)%512,(X*(1 if i<2 else 2.)).astype(int)%512]
def houseB(q,x,y,w,d,h,sd=0,chim=True):
    r=np.random.default_rng(sd);sh=h*.7;f=r.uniform(-.05,.05);q.shade([(x+w,y-h-d+4),(x+w+sh,y-d+6),(x+w+sh,y+sh*.34),(x+sh*.5,y+sh*.34),(x,y)],.5)
    q.rect(x,y-h,x+w,y,lambda X,Y:.74+f-.18*(X-x)/w-.18*(Y-y+h)/h+.06*q_n(q,X,Y,2)-.10*((((Y-y)%4)<.6)|(((X+((Y-y)//4%2)*4)%8)<.6))-.4*(Y<y-h+2.4),WALLB)
    mid=y-h-d*.52
    q.rect(x-2.5,y-h-d,x+w+2.5,mid,lambda X,Y:.42+f-.10*(X-x)/w-.16*(((Y-y)%3.2)<.8)+.05*q_n(q,X,Y,2),ROOFB)
    q.rect(x-2.5,mid,x+w+2.5,y-h+1.8,lambda X,Y:.66+f-.14*(X-x)/w-.20*(((Y-y)%3.2)<.9)-.10*(((X+((Y-y)//3.2%2)*2)%4)<.7)+.05*q_n(q,X,Y,2),ROOFB)
    q.rect(x-2.5,mid-.8,x+w+2.5,mid+.8,.88,ROOFB,False)
    if chim:q.rect(x+w*.72,mid-9,x+w*.72+5,mid+1,lambda X,Y:.6-.05*(X-x-w*.72),WALLB);q.rect(x+w*.72+1,mid-9,x+w*.72+4,mid-7,.05,WALLB,False)
    c=x+w*r.uniform(.3,.66);q.rect(c-3.2,y-h*.68,c+3.2,y,lambda X,Y:.42+.14*(np.abs((X-c)%2.1-1.)<.45),hx('2a0c14 5a1a1c 8c3024 b85034 e08058'))
    for a in(.13,.86):
        X0=x+w*a
        if abs(X0-c)>7:q.rect(X0-2.5,y-h*.74,X0+2.5,y-h*.36,lambda X,Y:.30+.35*((X<X0)&(Y<y-h*.55))-.3*((np.abs(X-X0)<.5)|(np.abs(Y-y+h*.55)<.5)),hx('10203c 1e3c60 3a6c94 74b0cc c8f0f8'))
def palm(q,x,y,h=26,R=13,sd=0):
    r=np.random.default_rng(sd);q.shade([(x+h*.55+R*math.cos(a)*.9,y+3+R*.4*math.sin(a)) for a in np.linspace(0,6.28,14)],.55)
    for i in range(int(h*2)):
        u=i/(h*2);X0=x+2.6*math.sin(u*2.);Y0=y-u*h;q.rect(X0-1.3,Y0-.5,X0+1.3,Y0,.66-.25*(i%4==0),WOODP,False)
    S=q.S;cx,cy=(x+2.4)*S,(y-h)*S
    for L,c,wd in((R,(10,22,14),1.),(R,None,.62)):
        for k in range(11):
            a=k*6.283/11+r.uniform(-.15,.15);n=9
            for j in range(n):
                u=j/n;px=cx+math.cos(a)*L*u*S;py=cy+(math.sin(a)*L*.72*u+u*u*5)*S;w=max(1,(2.6*(1-u)+.6)*wd*S*1.2)
                cv2.circle(q.im,(int(px),int(py)),max(1,int(w)) if c is None else max(1,int(w+1)),tuple(int(v) for v in(c or PALM[int(np.clip(3.4-2.2*math.cos(a+.8+3.14)*-1*u*.6-2.0*math.sin(a)*.8+(j%2)*.9,1,7))])),-1)
def tree(q,x,y,R=10,sd=0,p=LEAF):
    r=np.random.default_rng(sd);q.shade([(x+R*.9+R*1.05*math.cos(a),y+1+R*.5*math.sin(a)) for a in np.linspace(0,6.28,14)],.5);q.rect(x-1.4,y-R*.7,x+1.4,y,.5,WOODP)
    for dx,dy,k in((0,-1.35,.9),(-.55,-1.0,.62),(.55,-.95,.62),(0,-.85,.72),(-.15,-1.6,.5)):q.ell(x+dx*R,y+dy*R,R*k,R*k*.88,lambda u,w:ball(u,w)+.16*np.sin(u*11+sd)*np.cos(w*12+u*4),p)
def cypress(q,x,y,h=30):
    q.shade([(x,y),(x+h*.7,y-h*.10),(x+h*.8,y+1),(x+3,y+3)],.5);q.ell(x,y-h*.52,4.6,h*.52,lambda u,w:.56-.36*u-.10*w+.18*np.sin(w*22+u*5),LEAF)
def jar(q,x,y,r=3):q.shade([(x,y),(x+r*2.4,y-1),(x+r*2.4,y+1.4),(x,y+1.4)],.55);q.ell(x,y-r,r,r*1.15,ball,WALLA);q.ell(x,y-r*2.1,r*.55,r*.3,.1,WALLA)
def awning(q,x,y,w,c=((206,54,58),(250,236,210))):
    q.shade([(x,y),(x+w,y),(x+w+9,y+6),(x+8,y+6)],.5)
    for X0 in(x+1,x+w-2):q.rect(X0,y-13,X0+1.4,y+1,.5,WOODP)
    z=q.box(x-1,y-22,x+w+1,y-8);X,Y=q.X[z],q.Y[z];m=(X>x-1)&(X<x+w+1)&(Y>y-22)&(Y<y-9+1.5*np.sin(X*1.2));q.line(z,m);m=(X>x)&(X<x+w)&(Y>y-21)&(Y<y-10+1.5*np.sin(X*1.2));k=((X-x)//4%2)>0;sh=np.where(Y>y-13,.72,1.)
    for a,b in((k,c[0]),(~k,c[1])):q.im[z][m&a]=(np.array(b)[None]*sh[m&a][:,None]).astype(np.uint8)
def paintA(S):
    q=P(S);X,Y=q.X,q.Y;z=(slice(0,q.h),slice(0,q.w));sq=(X>18)&(X<282)&(Y>146)&(Y<424);one=np.ones(X.shape,bool)
    v=.60+.16*q.nz(0)+.07*q.nz(1)+.05*q.nz(2,2)-.10*X/300-.08*Y/520+.05*np.sin((Y+6*np.sin(X/23)+X*.2)*.9)*(~sq);q.fill(z,one,v,SAND)
    yy=Y/.8;r_=np.floor(yy/15);ix=np.floor((X+(r_%2)*9)/18);fx,fy=(X+(r_%2)*9)/18-ix,yy/15-r_;e=max(1.0,q.e)/18
    j=(((ix*7+r_*13)%5)/4-.5)*.11;v=.53+j+.10*q.nz(0,1.3)+.05*q.nz(2,2)-.13*((fx<e)|(fy<e*1.3))+.07*(((fx>e)&(fx<2.2*e))|((fy>e*1.3)&(fy<e*2.8)))-.10*X/300-.05*(Y-146)/280;q.fill(z,sq,v,SAND)
    b=(X>14)&(X<286)&(Y>142)&(Y<428)&~sq;q.fill(z,b,.80-.2*X/300-.2*(((X+Y)%12)<1.2),SAND)
    k=(np.abs(X-150-10*np.sin(Y/40))<26)&(Y>428);q.fill(z,k,.70+.10*q.nz(1)+.05*q.nz(2,2)-.12*(np.abs(np.abs(X-150-10*np.sin(Y/40))-11)<1.6),SAND)
    for i,(x,y,w,d,h,dm) in enumerate(((-8,62,52,22,24,0),(50,54,46,24,22,1),(104,60,58,22,28,0),(170,52,44,22,22,0),(220,62,52,24,26,1),(276,56,40,22,22,0),(-14,108,46,22,24,1),(36,116,54,24,26,0),(98,112,40,20,20,0),(146,118,56,24,28,1),(208,112,46,22,22,0),(258,118,56,24,26,0))):houseA(q,x,y,w,d,h,i+3,dm)
    for i,(x,y,h) in enumerate(((24,124,30),(96,130,26),(206,128,30),(288,132,28),(143,64,26))):palm(q,x,y,h,13,i)
    awning(q,64,140,30);awning(q,232,141,30,((40,120,150),(250,236,210)))
    for i,(x,y,w,d,h,dm) in enumerate(((-10,476,60,26,26,1),(212,472,50,24,24,0),(258,480,56,26,28,0),(56,506,48,22,22,0),(-14,526,50,24,24,0),(188,520,60,24,24,1))):houseA(q,x,y,w,d,h,i+23,dm)
    palm(q,104,470,30,14,9);palm(q,196,476,28,13,10);palm(q,10,500,26,13,12)
    return q.im
def paintB(S):
    q=P(S);X,Y=q.X,q.Y;z=(slice(0,q.h),slice(0,q.w));sq=(X>18)&(X<282)&(Y>146)&(Y<424);one=np.ones(X.shape,bool)
    v=.44+.20*q.nz(0)+.09*q.nz(1)+.10*q.nz(2,2)-.10*X/300+.05*(np.sin(Y*.55+2*np.sin(X/31))>.6);q.fill(z,one,v,GRAS)
    c=np.round(q.nz(1,.7)*2);gx,gy=X/14,Y/.8/14;ix,iy=np.floor(gx),np.floor(gy);best=np.full(X.shape,9.,np.float32);sec=best.copy();idv=np.zeros(X.shape,np.float32)
    for a in(-1,0,1):
        for b in(-1,0,1):
            i,j=ix+a,iy+b;h1=np.modf(np.abs(np.sin(i*12.99+j*78.23)*43758.5))[0];h2=np.modf(np.abs(np.sin(i*39.3+j*11.1)*24634.6))[0];d=np.hypot(gx-i-.15-.7*h1,gy-j-.15-.7*h2);n=d<best;sec=np.where(n,best,np.minimum(sec,d));idv=np.where(n,h1,idv);best=np.where(n,d,best)
    g=sec-best;v=.40+.13*(idv-.5)+.09*q.nz(0,1.3)+.04*q.nz(2,2)+.07*(g>.10)*(g<.24)-.17*(g<max(.09,q.e/14*1.2))-.10*X/300+.04;q.fill(z,sq,v,STON);k=sq&(g<.07)&(q.nz(1)>.25);q.fill(z,k,.42,GRAS)
    b=(X>14)&(X<286)&(Y>142)&(Y<428)&~sq;q.fill(z,b,.70-.2*X/300-.25*(((X+Y)%10)<1.2),STON)
    cx=150-14*np.sin((Y-428)/34);k=(np.abs(X-cx)<24)&(Y>428);q.fill(z,k,.46+.10*q.nz(1)+.05*q.nz(2,2),WOODP)
    w=470+6*np.sin(X/26);k=np.abs(Y-w)<11;q.fill(z,np.abs(Y-w)<13.5,.62+.1*q.nz(2,2),STON);q.fill(z,k,.48+.16*q.nz(1)+.18*(np.sin(X*.5+Y*1.1+4*np.sin(Y*.4))>.86),WAT)
    q.shade([(122,488),(178,488),(182,494),(126,494)],.5);q.rect(122,452,178,487,lambda X,Y:.60-.14*(((Y-452)%5)<1)+.08*q_n(q,X,Y,2),WOODP);q.rect(120,450,124,489,.75,WOODP);q.rect(176,450,180,489,.55,WOODP)
    for i,(x,y,w,d,h,dm) in enumerate(((-10,58,50,28,20,1),(52,50,48,28,20,0),(112,58,52,30,22,1),(176,50,44,28,20,1),(230,60,54,30,22,0),(-14,112,48,28,20,0),(44,118,50,30,22,1),(104,112,40,26,18,0),(154,118,50,30,22,1),(214,112,44,28,20,0),(266,118,50,28,22,1))):houseB(q,x,y,w,d,h,i+3,dm)
    for i,(x,y,r) in enumerate(((40,128,9),(98,132,8),(148,130,8),(210,130,9),(262,130,8),(106,60,9))):tree(q,x,y,r,i,LEAF if i%3 else hx('1c0a1c 401834 6c2c4c 9c4668 c86a88 ec98ac ffc8d0 fff0f0'))
    for i,(x,y,w,d,h,dm) in enumerate(((-12,458,54,28,20,1),(218,456,52,28,20,0),(268,460,50,28,20,1),(20,524,54,28,22,1),(204,520,52,28,22,1))):houseB(q,x,y,w,d,h,i+23,dm)
    for x,y in((58,452),(98,448),(204,450),(86,516),(272,520)):cypress(q,x,y)
    tree(q,190,520,10,6);tree(q,8,520,11,8)
    return q.im
LV=(1.,2.,4.)
def bake():
    o={}
    for k,f in(('A',paintA),('B',paintB)):
        for S in LV:o[k,S]=f(S)
    pickle.dump(o,open('/home/claude/px/vid/twovillages/world.pkl','wb'));return o
if __name__=='__main__':
    import time;t=time.time();o=bake();print(time.time()-t);cv2.imwrite('/home/claude/px/vid/twovillages/t.png',np.repeat(np.repeat(np.concatenate([o['A',1.],o['B',1.]],1),2,0),2,1)[...,::-1])
    cv2.imwrite('/home/claude/px/vid/twovillages/t2.png',np.concatenate([o['A',4.][300:780,200:900],o['B',4.][300:780,200:900]],1)[...,::-1])
