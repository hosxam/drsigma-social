"""slice through the wrist (left hand, palm up, thumb side on the left)"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/carpal']
from kit import *
DM=np.tile(B8+.5,(66,38))[:H,:W];S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
N1=noise(H,W,2.2,41);N2=noise(H,W,7,42);N3=noise(H,W,18,43)
def glow(im,x,y,r,c,a,mask=None,pw=1.):
    h,w=im.shape[:2];x0,x1,y0,y1=int(max(0,x-r)),int(min(w,x+r+1)),int(max(0,y-r)),int(min(h,y+r+1))
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];d=np.hypot(xx-x,yy-y)/r;k=(np.clip(1-d,0,1)**pw*a>np.tile(DM,(2,2))[y0:y1,x0:x1]*.9)
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.62,0,255).astype(np.uint8)
# ---- geometry
CX,CY=147.,236.
ysk=lambda x:66+.0017*(x-150)**2
def top(x,b=0.,o=0.):
    """underside of the band / roof of the tunnel"""
    q=1-((x-147)/92)**2;return 184-12*q+11*b*np.clip(q,0,1)-15*o*np.clip(q,0,1)**1.5
def cav(x,y,b=0.,o=0.):
    """signed px, <0 inside the tunnel"""
    u=(x-CX)/92;v=(y-196)/110;r=(np.abs(u)**2.6+np.abs(np.maximum(v,0))**2.6)**(1/2.6);return np.maximum((r-1)*92,top(x,b,o)-y)
def bones():
    x,y=X_,Y_;C=cav(x,y)
    u=(x-CX)/(142+7*np.sin(y*.05));v=(y-230)/(178+5*np.sin(x*.045+1));r=(np.abs(u)**2.5+np.abs(np.maximum(v,0))**2.5)**(1/2.5);out=(r<1)
    rin=((np.abs((x-CX)/92)**2.6+np.abs(np.maximum((y-196)/110,0))**2.6)**(1/2.6)-1)*92
    tl=np.minimum(176+.012*(x-34)**2,232);tr=np.minimum(174+.045*(x-256)**2,240);U=out&(rin>6)&(y>np.where(x<150,tl,tr))&~((x>300-32*S_(y,310,250))&(x>150)&(y<310))
    an=np.degrees(np.arctan2(y-215,x-150))+5*np.sin(np.hypot(x-150,y-215)*.055);g=np.zeros((H,W),bool)
    for a in(141,108,60):g|=np.abs((an-a+180)%360-180)*np.hypot(x-150,y-215)/57.3<2.6
    return U&~g,U&g,rin
def static():
    im=np.zeros((H,W,3),np.uint8);im[:]=(8,10,22)
    F1,_,_=cells(H,W,19,16,hx('5c2a18 8e4a26 c07a44 e0a468 f4cc92 fde6bc'),(70,28,16),9);sk=Y_-ysk(X_);bk=(478-.0014*(X_-150)**2)-Y_
    k=(sk>0)&(bk>0);im[k]=(F1*.92).astype(np.uint8)[k]
    # muscle bellies either side of the band (thumb side / little finger side)
    MU,_,_=cells(H,W,11,9,hx('4a0a16 7a1622 a42a30 c84a42 e27860'),(52,6,18),5)
    ml=((X_-34)/62)**2+((Y_-146)/36)**2;mr=((X_-292)/46)**2+((Y_-138)/34)**2
    for q in(ml,mr):
        k=(q<1)&(sk>20);im[k]=MU[k];k=(np.abs(q-1)<.07)&(sk>20);im[k]=(232,190,160);k=(q>1.07)&(q<1.15)&(sk>20);im[k]=(70,20,24)
    # skin
    for d in(sk,bk):
        k=(d>0)&(d<14);im[k]=ramp(np.clip(.60+.10*N1+.06*N2-.02*(d-7)[...],0,.99),hx('8a3c34 b45e48 d68a68 eeb48c fad6b2'),.8)[k];k=(d>0)&(d<4);im[k]=ramp(np.clip(.7+.1*N1,0,.99),hx('a05840 d09068 f2c49a ffe6c8'),.6)[k];k=np.abs(d-14)<.9;im[k]=(110,48,40);im[(d<=0)&(d>-2)]=(20,6,14)
    # veins on the back of the wrist
    for x,y,r in((92,446,9),(150,452,7),(212,444,10)):
        d=np.hypot((X_-x)/1.4,Y_-y);im[d<r+2]=(20,14,40);k=d<r;im[k]=ramp(np.clip(.55-.05*(Y_-y)+.1*N1,0,.99),hx('1c2458 304488 5672b8 8ca6da'),.7)[k]
    B,G,rin=bones();TRb,_,_=cells(H,W,9,8,hx('6a4a34 a07850 c8a074 e4c498'),(250,236,204),31,lw=2.1,jit=.48)
    o=cv2.dilate((B|G).astype(np.uint8),np.ones((7,7)))>0;o&=(rin>0);im[o]=ramp(np.clip(.55+.12*np.sin((X_+Y_)*.8+N2*2)+.05*N1,0,.99),hx('6e5a64 9c8890 c6b4b4 e8dcd4'),.7)[o]
    dt=cv2.distanceTransform(B.astype(np.uint8),cv2.DIST_L2,5);im[G]=ramp(np.clip(.6+.1*N1,0,.99),hx('5a8aa0 90bcc8 c4e2e4 eefafa'),.6)[G]
    lt=-.0016*(X_-150)-.0010*(Y_-300);im[B]=TRb[B];k=B&(dt<7);im[k]=ramp(np.clip(.62+.09*N1+lt*1.5+.05*(dt-3),0,.99),hx('7e6448 ae9468 d6bf94 f0e2bc fffaea'),.7)[k];k=B&(dt<1.5);im[k]=(66,38,34);k=B&(np.abs(dt-7.5)<.8);im[k]=(120,80,52);k=B&(dt>7)&(lt<-.15);im[k]=(im[k]*.86).astype(np.uint8)
    # floor ligament
    k=(rin>0)&(rin<6)&(Y_>186);im[k]=ramp(np.clip(.55+.16*np.sin(rin*2)+.06*N1+lt,0,.99),hx('8a7470 b8a49a dccfc0 f6f0e2'),.6)[k];k=np.abs(rin-6.4)<.7;im[k&(Y_>186)]=(80,46,44)
    return im
ST0=static()
# little finger nerve + artery in their own small canal, outside the band
UN=(222.,145.);UA=(199.,147.)
# ---- nine tendons, evenly packed
def pack():
    r=np.random.default_rng(3);P=np.array([(80,226),(154,200),(192,202),(124,236),(214,236),(104,264),(140,274),(176,256),(204,268)],float);xx,yy=np.meshgrid(np.arange(60,241,3.),np.arange(170,308,3.));k=(cav(xx,yy)<-1)&(((xx-108)/31)**2+((yy-192)/17)**2>1);G=np.stack([xx[k],yy[k]],1);Pn=[]
    for _ in range(60):
        a=np.argmin(((G[:,None]-P[None])*np.array([1,1.12]))**2@np.ones(2),1);P=np.array([G[a==i].mean(0) for i in range(9)])
    return P
TP=pack();TRX=[16.5,20.,18.6,19.,17.6,19.,20.5,20.,19.];TRY=[15.5,15.6,16.,17.,16.6,16.8,16.6,18.,16.6]
NV=(106.,191.)
def tex(n,seed,pal,dot,k):
    """round cut face with bundles; normalised -1..1"""
    r=np.random.default_rng(seed);y,x=np.mgrid[0:n,0:n];x=(x-n/2+.5)/(n/2);y=(y-n/2+.5)/(n/2);P=[]
    while len(P)<k:
        q=r.uniform(-.9,.9,2)
        if np.hypot(*q)<.86:P.append(q)
    P=np.array(P)
    for _ in range(12):
        g=np.stack([x[np.hypot(x,y)<.95],y[np.hypot(x,y)<.95]],1);a=np.argmin(((g[:,None]-P[None])**2).sum(-1),1);P=np.array([g[a==i].mean(0) if (a==i).any() else P[i] for i in range(len(P))])
    d=np.sort(np.hypot(x[...,None]-P[:,0],y[...,None]-P[:,1]),-1);return x,y,d[...,0],d[...,1]-d[...,0],np.argmin(np.hypot(x[...,None]-P[:,0],y[...,None]-P[:,1]),-1),P
_t=[tex(48,s,None,None,17) for s in range(9)];_n=tex(64,77,None,None,9)
TPAL=hx('4a5474 7c88a8 a8b4cc ccd6e4 e8eef4 ffffff');NLIVE=hx('6a3a04 a86c08 e0a414 ffd034 ffec84 fffbd8');NDEAD=hx('2c2a38 4a4858 6a6878 8a8894 a8a6ae c4c2c6')
UPAL=hx('04302e 0a6a62 1ca894 52dcc0 a8f8e0 f0fffa');TGL=hx('5a5a20 9a9430 d8d050 fff48c ffffd0 ffffff')
def nerve(im,x,y,a,b,live,t,rot=0.,pal=None):
    """median nerve: straw coat, golden cables inside; live 0..1"""
    n=int(max(a,b)+5);X0,X1,Y0,Y1=int(max(0,x-n)),int(min(W,x+n+1)),int(max(0,y-n)),int(min(H,y+n+1));xx,yy=np.meshgrid(np.arange(X0,X1),np.arange(Y0,Y1));c,s=math.cos(rot),math.sin(rot);dx,dy=xx-x,yy-y;u=(dx*c+dy*s)/a;v=(-dx*s+dy*c)/b;r=(np.abs(u)**2.2+np.abs(v)**2.2)**(1/2.2);S=im[Y0:Y1,X0:X1];d=DM[Y0:Y1,X0:X1]
    o=((np.abs(dx*c+dy*s)/(a+2))**2.2+(np.abs(-dx*s+dy*c)/(b+2))**2.2)<1;S[o]=(40,16,10);k=r<1
    i=np.clip(((v+1)*32).astype(int),0,63);j=np.clip(((u+1)*32).astype(int),0,63);d1,gap,idn=_n[2][i,j],_n[3][i,j],_n[4][i,j];lt=.10*(-u-v)
    wv=.5+.5*np.sin(t*9+idn*2.1);q=np.where(gap>.13,.60+.22*(.3-d1)+lt+.16*wv*live,.30+lt);p=live>d*.98
    A=ramp_(np.clip(q,0,.99),NLIVE if pal is None else pal,d);B_=ramp_(np.clip(q-.05,0,.99),NDEAD,d);S[k]=np.where(p[...,None],A,B_)[k];e=k&(r>.86);S[e]=np.where(p[...,None],np.array([250,214,110] if pal is None else [150,250,226]),np.array([150,146,156]))[e];e=k&(r>.86)&(u+v>.5);S[e]=(S[e]*.7).astype(np.uint8)
def ramp_(v,pal,d):return pal[np.clip(np.floor(v*len(pal)+(d-.5)*.7),0,len(pal)-1).astype(int)].astype(np.uint8)
def rmp(v,p,d):return ramp_(v,p,d)
def tpos(b=0.,o=0.,t=0.,s=0.):
    P=TP.copy();P[:,1]-=b*8*np.clip((300-P[:,1])/100,0,1);P[:,1]+=o*2;P+=np.stack([np.sin(t*2.1+np.arange(9)*1.7),np.cos(t*1.8+np.arange(9)*2.3)],1)*.6*(1-.8*b);return P
def tunnel(t,s=0.,b=0.,o=0.,live=1.,hot=-1,guy=0.,gap=0.):
    """s lining swollen, b wrist bent, o band opened, live nerve signal, hot = tendons lit (count), guy = highlight the outside nerve"""
    im=ST0.copy();x0,x1,y0,y1=48,252,146,312;x,y=X_[y0:y1,x0:x1],Y_[y0:y1,x0:x1];d=DM[y0:y1,x0:x1];S=im[y0:y1,x0:x1];C=cav(x,y,b,o);ins=C<0
    P=tpos(b,o,t,s);flat=cl(.55*s+.62*b)*(1-o);na=lp(28,35,flat)+2*o;nb=lp(12.6,4.6,flat)+2.5*o;nx=NV[0]+4*o+.5*math.sin(t*1.3);tp=float(top(np.array(nx),b,o));ny=tp+nb+3.2+1.5*o
    best=np.full(x.shape,99.);idx=np.zeros(x.shape,int);UU=np.zeros(x.shape);VV=np.zeros(x.shape);sh=1.07-.17*s-.05*b
    for i in range(9):
        u=(x-P[i,0])/(TRX[i]*sh);v=(y-P[i,1])/(TRY[i]*sh);q=(np.hypot(u,v)-1)*TRY[i]*sh;k=q<best;best[k]=q[k];idx[k]=i;UU[k]=u[k];VV[k]=v[k]
    # soft bed
    pal=hx('2a0a1c 4a1428 702038 98344c') if s<.5 else hx('4a0a18 7c1424 ac2434 d44848');S[ins]=ramp_(np.clip(.42+.10*N1[y0:y1,x0:x1]+.10*N2[y0:y1,x0:x1]-.002*(y-240),0,.99),pal,d)[ins]
    th=4.2+6.2*s*(1+.05*math.sin(t*4));wob=1.3*s*np.sin(np.arctan2(VV,UU)*7+idx+t*1.6);k=ins&(best<th+wob)&(best>=0);lum=np.clip(.40+.34*np.sin(np.clip(best/np.maximum(th,1),0,1)*3.1)+.10*(-UU-VV)*.7+.08*N1[y0:y1,x0:x1],0,.99)
    A=ramp_(lum,hx('5a1c38 8c3454 bc5a72 e08c94 f8c0b8'),d);B_=ramp_(lum,hx('74081c b01428 e03038 fc6450 ffa888'),d);S[k]=np.where((s*1.1>d)[...,None],B_,A)[k];k=ins&(np.abs(best-th-wob)<.7);S[k]=(74,8,28)
    if gap>0:k=ins&(best>=th+wob)&(d<gap*(.35+.35*math.sin(t*11)));S[k]=(255,96,60)
    # tendons
    k=ins&(best<0);i=np.clip(((VV+1)*24).astype(int),0,47);j=np.clip(((UU+1)*24).astype(int),0,47);g=np.stack([z[3] for z in _t])[idx,i,j];v=.60+.16*(-UU-VV)-.22*(g<.07)+.05*N1[y0:y1,x0:x1];col=ramp_(np.clip(v,0,.99),TPAL,d)
    if hot>0:
        ord_=np.array([0,3,1,7,2,4,5,6,8]);rk=np.argsort(ord_);L=(rk[idx]<hot);NW=(rk[idx]>=hot-1)&L;c2=ramp_(np.clip(v+.08,0,.99),hx('0c4a60 1a7e92 3cb4bc 80dcd8 c6f6ec ffffff'),d);col=np.where(L[...,None],c2,col);col=np.where(NW[...,None],np.minimum(255,col.astype(int)+40).astype(np.uint8),col)
    S[k]=col[k];k=ins&(np.abs(best)<.8);S[k]=(30,22,48)
    S[(np.abs(C)<1)&(y>186)]=(60,14,26)
    # band
    full=im;im=full[118:206];xx=X_[118:206];yy=Y_[118:206];n1=N1[118:206];n2=N2[118:206];dd=DM[118:206];tt=top(xx,b,o);bt=13.;og=o*46;m=(yy<tt)&(yy>tt-bt)&(xx>56)&(xx<246);
    if o>0:
        cut=np.abs(xx-150)<og*(1+.12*np.sin(yy*.9));lift=0;m&=~cut;k=(yy<tt)&(yy>tt-bt-3)&cut&(np.abs(xx-150)<70);im[k]=rmp(np.clip(.52+.1*n1+.1*n2,0,.99),hx('5c2a18 8e4a26 c07a44 e0a468'),dd)[k]
    im[(yy<tt)&(yy>tt-bt-2)&(xx>54)&(xx<248)&(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m]=(50,22,28)
    u=(tt-yy)/bt;v=.66+.14*np.sin(u*13+np.sin(xx*.06)*1.5+n2*.8)+.10*(u-.5)+.05*n1-.0010*(xx-150);im[m]=rmp(np.clip(v,0,.99),hx('6c5c70 a094a4 cfc8cc f0ece6 ffffff'),dd)[m]
    if b>.05:
        k=m&(dd<.45*b);im[k]=np.clip(im[k]*.6+np.array([255,120,90])*.4,0,255).astype(np.uint8)
    # canal outside the band: artery, nerve
    ux,uy=UN;ax,ay=UA;q=((xx-211)/27)**2+((yy-146)/16)**2;k=q<1;im[k]=rmp(np.clip(.4+.1*n1+.1*n2,0,.99),hx('5a2420 8a4434 b87050 dca078'),dd)[k];im[np.abs(q-1)<.09]=(226,196,176)
    r=np.hypot(xx-ax,yy-ay);p=1+.12*max(0,math.sin(t*7.5))**3;im[r<9*p]=(40,4,12);k=r<8*p;im[k]=rmp(np.clip(.6-.03*(xx-ax)-.03*(yy-ay),0,.99),hx('8a1420 c42c34 ec6054 ffa088'),dd)[k];im[r<4.6*p]=(90,6,18);im[r<3*p]=(150,16,26)
    if guy>0:im=full;glow(im,ux,uy,34+3*math.sin(t*9),(90,240,220),.8*guy)
    im=full;nerve(im,ux,uy,10+1.5*guy,8+1.5*guy,1.,t,pal=UPAL)
    # median nerve
    nerve(im,nx,ny,na,nb,live,t);return im,(nx,ny,na,nb),P
if __name__=='__main__':
    import time;t0=time.time();o=[tunnel(1.,**k)[0] for k in(dict(),dict(hot=5),dict(s=1.,live=.8),dict(s=1.,b=1.,live=.1),dict(s=.3,o=1.))];print((time.time()-t0)/5,TP)
    cv2.imwrite('/tmp/cp/c.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0));cv2.imwrite('/tmp/cp/c1.png',cv2.resize(o[0][...,::-1],None,fx=3,fy=3,interpolation=0))
