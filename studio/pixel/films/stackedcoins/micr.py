from scen import *
# ---------------------------------------------------------- section through the lower shin bone, painted on the real cut face
G=LD('glass');SE=G['sec']
def _sponge(seed,pal,mar):
    a,_,_=art.cells(H,W,10,13,hx(mar),(0,0,0),seed,lw=0.,jit=.5);b=np.abs(noise(H,W,2.6,seed+3,.8));c=np.abs(noise(H,W,3.4,seed+9,.7));t=np.minimum(b,c);im=a.copy();k=t<.30;im[k]=ramp(np.clip(.62+.5*(.3-t)-.10*N1*0+.10*(X_<150),0,.99),hx(pal),.8)[k];e=(t>=.30)&(t<.38);im[e]=(70,26,30);return im
SPG=_sponge(3,'8a5a36 c09058 e4c088 f8e2b4 fff8e0','6a1c26 8c2c30 b04a3e cc6a4e');SPE=_sponge(8,'8a5a36 c89a60 eccb94 fce8bc fffbe8','7a2028 9c3434 c05444 dc7a58')
def _paint():
    o={}
    for n in('shaft','epi','disc'):
        d=SE[n];im=d['im'].copy();cut=d['cut']&d['m'];cut=cv2.morphologyEx(cut.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3)))>0
        dd=cv2.distanceTransform(d['m'].astype(np.uint8),cv2.DIST_L2,5)
        if n=='disc':
            y=_mid();q=(Y_-y);im[cut]=ramp(np.clip(.62+.10*N1+.10*np.sin(X_*1.1+N2)-.02*np.abs(q),0,.99),hx('0e5468 1f7f96 44aac0 7ed0dc b8ecee ecfdfb'),.8)[cut]
            for c in range(0,W,5):       # hint of the stacks
                k=cut&((X_.astype(int)%5)==2)&((Y_.astype(int)%2)==0)&(np.abs(q)<7);im[k]=(150,70,140)
        else:
            t=np.interp(Y_,[0,90,200,250],[24,15,6,4]) if n=='shaft' else 4.;im[cut]=(SPG if n=='shaft' else SPE)[cut]
            if n=='shaft':k=cut&(Y_<70+8*N2);im[k]=ramp(np.clip(.5+.10*N2+.10*N1,0,.99),hx('8a3a28 b8603c dc9450 f4c478 ffe6a8'),.8)[k]
            e=cut&(dd<t);im[e]=ramp(np.clip(.70+.08*N1-.02*dd+.10*(X_<150),0,.99),hx('8a744e b8a274 dccaa0 f4eace fffaec'),.6)[e];im[cut&(np.abs(dd-t)<.7)]=(96,50,40)
        e=d['m']&(dd<1.6);im[e]=(30,14,24);o[n]=(im,d['m'])
    return o
def _mid():
    m=SE['disc']['m']&SE['disc']['cut'];x=np.arange(W);c=np.array([np.flatnonzero(m[:,i]).mean() if m[:,i].any() else np.nan for i in x]);g=~np.isnan(c);return np.interp(x,x[g],c[g])[None]
SP=_paint();DY=float(np.median(_mid()));_x=np.flatnonzero((SE['disc']['m']&SE['disc']['cut']).any(0));DX=(_x[0],_x[-1])
SBG=glassbg('04070f 0a1420 10243a 183a56 20506e',(150,300,140))
def _sbase():
    im=SBG.copy();g=dict(skm=SE['skm'],fr=SE['fr'].astype(float)*.34);im=glasslay(im,g,False);b=SE['back'];a=b['im'];m=b['m'];im[m]=(a[m]*.72+np.array([4,16,34])).clip(0,255).astype(np.uint8);return im
SB=_sbase()
def section(t,up=0.,sq=0.,lit=0.,dead=0.):
    """up = px the shaft has been pushed up; sq = squeeze 0..1"""
    im=SB.copy();h=18
    def lay(n,dy):
        a,m=SP[n];dy=int(round(dy));q=np.roll(m,dy,0);
        if dy<0:q[dy:]=m[-1:]&False
        im[q]=np.roll(a,dy,0)[q]
    s=int(round(9*sq))
    lay('epi',0)
    a,m=SP['disc']                       # disc stretches between the bones
    ys=Y_-0;tp=int(round(up))-s
    B=im.copy();rows=max(4,h+tp)
    c=int(DY)
    for j in range(-14,15):pass
    A=np.float32([[1,0,0],[0,(h+10)/max(3,(h+10+tp)),0]]);A[1,2]=(DY+h/2+5)-(DY+h/2+5)*A[1,1];M_=cv2.WARP_INVERSE_MAP
    aa=cv2.warpAffine(a,A,(W,H),flags=cv2.INTER_NEAREST|M_);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=cv2.INTER_NEAREST|M_)>0
    if dead>0:
        g_=(aa@np.array([.3,.59,.11]))[...,None]*np.array([.62,.56,.66]);w=np.round((dead+(DM-.5)*.4)*4)[...,None]/4;aa=np.where(np.clip(w,0,1)>0,(aa*(1-np.clip(w,0,1))+g_*np.clip(w,0,1)),aa).astype(np.uint8)
    im[mm]=aa[mm];lay('shaft',-tp)
    if lit>0:
        q=np.abs(Y_-_mid()+tp/2);k=mm&(DM<.30*lit*(1+.5*math.sin(t*7)));im[k]=(236,255,252);R=11+3*math.sin(t*7);k=(q<R+5)&(q>8)&(X_>DX[0]-8)&(X_<DX[1]+8)&(DM<.42*lit);im[k]=np.clip(im[k]*.5+np.array([70,190,210])*.6,0,255).astype(np.uint8)
    return im
# ---------------------------------------------------------- inside the disc : stacks of cells
CEL=hx('3a0a34 661650 962a68 c4487c e4748e f8a6a4 ffd4c4');GOL=hx('4a2604 84500a bc8010 e8b428 fcd84c fff09c fffce0');DED=hx('1a1420 302838 4a4052 665a6c 847888 a69aa6 c8c0c6')
NC=8;CX=[22+i*36.6 for i in range(NC)]
@__import__('functools').lru_cache(4000)
def coin(rx,th,pal,tilt=0,nuc=1):
    """flat cell seen slightly from above: rim + face"""
    P={'c':CEL,'g':GOL,'d':DED}[pal];rx=rx/2;th=th/2;ry=max(1.6,rx*.27);w=int(rx+4)*2+1;h=int(ry*2+th+7);cx=w//2;y,x=np.mgrid[0:h,0:w].astype(float);x-=cx;y0=ry+2;u=x/rx;e=np.sqrt(np.clip(1-u*u,0,1))*ry;m=(np.abs(u)<=1)&(y>=y0-e)&(y<=y0+e+th);top=(np.abs(u)<=1)&(np.abs(y-y0)<=e);v=np.where(top,.66-.16*u-.03*(y-y0),.40-.30*u-.06*(y-y0-e)*0);
    r=np.hypot(u,(y-y0)/ry);v=np.where(top&(r>.80),.90-.12*u,v)
    if pal=='g':v=np.where(~top&((x.astype(int)%3)==0),v-.14,v);v=np.where(top&(r<.45)&(r>.28),.42,v)
    b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=P[np.clip(np.floor(np.clip(v,0,.999)*len(P)+b*.6),0,len(P)-1).astype(int)].copy()
    if nuc and pal!='g':
        k=top&((u/.42)**2+((y-y0)/ry/.48)**2<1);im[k]=(70,22,104) if pal=='c' else (40,32,48);k=top&(((u+.10)/.16)**2+((y-y0+.4)/ry/.2)**2<1);im[k]=(168,96,196) if pal=='c' else (92,84,100)
    m2=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[m2&~m]=(24,8,30) if pal!='g' else (50,24,4);m=m2
    if tilt:A=cv2.getRotationMatrix2D((w/2,h/2),tilt,1);H2=h+16;A[1,2]+=8;im=cv2.warpAffine(im,A,(w,H2),flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,(w,H2),flags=0)>0;y0+=8
    return im,m,cx,int(y0)
def pc(im,x,y,rx,th,pal,tilt=0,nuc=1):
    a,m,cx,cy=coin(int(round(rx*2)),int(round(th*2)),pal,int(tilt),nuc);x,y=int(round(x))-cx,int(round(y))-cy;h,w=m.shape;x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x];im[y0:y1,x0:x1][q]=a[y0-y:y1-y,x0-x:x1-x][q]
def _matrix(pal):
    v=.50+.07*N3+.06*NV0+.03*N1+.06*(X_<150)
    for c in CX:v=v+.17*np.exp(-((X_-c-18.3)/4.2)**2)-.16*np.exp(-((X_-c)/15.)**2)
    return ramp(np.clip(v,0,.99),hx(pal),.9)
NV0=cv2.resize(noise(H//12+1,W,1.4,31),(W,H),interpolation=cv2.INTER_LINEAR)
MAT=_matrix('0c3446 145064 1f7086 3692a4 5cb4bc 90d4d2 c8f0e8');MATD=_matrix('16161f 262632 3a3a48 535262 706e7e 928f9c b6b3bc')
BONE=_sponge(14,'8a5a36 c89a60 eccb94 fce8bc fffbe8','7a1c28 a03036 c8504a e07a5c');BASE_Y=418
def _front(x):return 9*np.sin((x-CX[0])/36.6*2*np.pi+np.pi/2)+2.5*np.sin(x*.21)
FR=_front(np.arange(W,dtype=float))
PIT=12.
def stacks(t,ph,top,cr=0.,gold=0.,dead=0.,split=True,base=BASE_Y):
    """ph: number of divisions so far (float); top: y of the bone front; cr: crush 0..1"""
    im=(MATD if dead>.5 else MAT).copy()
    if 0<dead<=.5 or .5<dead<1:k=DM<dead;im=np.where(k[...,None],MATD,MAT)
    # quiet reserve cells near the bone end
    r=np.random.default_rng(5);b=base+cr*0
    for i in range(20):
        x=r.uniform(4,W-4);y=base+r.uniform(12,34);pc(im,x+1.0*math.sin(t*1.7+i),y,6.5,5,'d' if dead>.6 else 'c')
    L=base-top;n=int(L/PIT)+3
    for c in range(NC):
        o=(ph+(.37*c)%1 if split else ph);f=o%1;k0=int(o);sw=1.1*math.sin(t*1.3+c*1.9)*(1-cr);n_=n
        P=[];y=base
        for j in range(n_+1):
            # j=0 is the cell being born: it opens from zero spacing
            hgt=(j-1+f if j>0 else 0)*PIT;q=hgt/max(60,L)
            if hgt>L+4:break
            g=S_(q,.60,.98);rx=12.6-1.6*g;th=5.0+6.5*g;yy=base-hgt
            if j==0:rx=12.6;th=5
            P.append((yy,rx,th,q,j))
        for yy,rx,th,q,j in P:
            x=CX[c]+sw*(q**.6);ti=0
            if cr>0:
                a=math.sin((j+k0)*12.9898+c*78.2);bq=math.sin((j+k0)*39.3+c*11.1);x+=cr*(9*math.sin(q*7+c*1.3)*.6+5.5*a);yy+=cr*2.5*bq;ti=round(cr*22*a/2)*2;rx=rx*(1+.22*cr);th=th*(1-.62*cr)
            gl=gold>0 and (gold>=1 or (c+j*.35)/(NC+4)<gold);pc(im,x,yy,rx,th,'g' if gl else ('d' if dead>(.15+.7*((c*7+j*3)%10)/10) else 'c'),ti)
    # bone being laid down on top (the shaft side) and the bone end below
    fr=top+FR[None]*(1-.5*cr);k=Y_<fr;sh=int(round(top));bn=np.roll(BONE,sh%H,0);im[k]=bn[k];d=fr-Y_;e=(d>=0)&(d<5);im[e]=ramp(np.clip(.80-.06*d+.08*N1,0,.99),hx('8a5a36 c89a60 eccb94 fce8bc fffbe8'),.7)[e];im[(d<0)&(d>-1.6)]=(40,16,28);k=(d<-1.6)&(d>-9)&(DM<.5);im[k]=(im[k]*.6).astype(np.uint8)
    lo=base+44+3*np.sin(X_*.09);k=Y_>lo;im[k]=SPE[k];d=Y_-lo;e=(d>=0)&(d<5);im[e]=ramp(np.clip(.84-.06*d+.08*N1,0,.99),hx('8a5a36 c89a60 eccb94 fce8bc fffbe8'),.7)[e];im[(d<0)&(d>-1.6)]=(40,16,28)
    return im
