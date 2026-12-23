from base import *
G=LD('secm')
def _sponge(seed,pal,mar):
    a,_,_=art.cells(H,W,9,12,hx(mar),(0,0,0),seed,lw=0.,jit=.5);b=np.abs(noise(H,W,2.4,seed+3,.8));c=np.abs(noise(H,W,3.2,seed+9,.7));t=np.minimum(b,c);im=a.copy();k=t<.32;im[k]=ramp(np.clip(.66+.5*(.3-t)+.10*(X_<150),0,.99),hx(pal),.8)[k];e=(t>=.32)&(t<.40);im[e]=(74,28,32);return im
BNE='8a5a36 c09058 e4c088 f8e2b4 fff8e0'
SPG=_sponge(3,BNE,'6a1c26 8c2c30 b04a3e cc6a4e');SPE=_sponge(8,BNE,'7a2028 9c3434 c05444 dc7a58')
FEM,TIB,PAT,MEN=G['femur'],G['tibia'],G['patella'],G['meniscus']
_fill=lambda m:cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0
MEN=_fill(MEN);DT=lambda m:cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)
def plate(p):p=np.array(p);o=np.argsort(p[:,0]);return np.interp(np.arange(W),p[o,0],p[o,1])[None]
PF,PT_=plate(G['pf']),plate(G['pt'])
def bonecut(im,m,sp,ph=None):
    d=DT(m);im[m]=sp[m];k=m&(d<4.2);im[k]=ramp(np.clip(.72+.08*N1-.03*d+.12*(X_<150),0,.99),hx('8a744e b8a274 dccaa0 f4eace fffaec'),.6)[k];im[m&(np.abs(d-4.4)<.6)]=(104,58,44)
    if ph is not None:
        q=np.abs(Y_-ph);k=m&(q<3.1);im[k]=ramp(np.clip(.62+.10*N1+.10*np.sin(X_*1.1),0,.99),hx('1f7f96 44aac0 7ed0dc b8ecee ecfdfb'),.8)[k];im[m&(q>=3.1)&(q<4)]=(110,60,50)
    im[m&(d<1.3)]=(34,14,22)
BC=np.zeros((H,W,3),np.uint8);bonecut(BC,FEM,SPE,PF);bonecut(BC,TIB,SPG,PT_);PC=np.zeros((H,W,3),np.uint8);bonecut(PC,PAT,_sponge(5,BNE,'7a2028 9c3434 c05444 dc7a58'))
def _far():
    f=G['far'];im=np.zeros((H,W,3),np.uint8);m=f['part']>=0;v=f['v']*.80
    im[m]=ramp(np.clip(v,0,.99),hx('241a2c 443444 6a5458 94786a bc9c80 dcc09c f2e0c0'),.9)[m];k=np.isin(f['part'],(3,5));im[k]=ramp(np.clip(v+.1,0,.99),hx('14323e 2a5a68 4c8894 84b8bc c4e2de'),.8)[k];im[f['e']]=(20,8,18);im[ringout(m)&(X_>0)]=(20,8,18);pm=(f['part']==4);return im,m&~pm,pm
FAR,FM,FPM=_far()
CART=np.zeros((H,W),bool);k=ringout(FEM,5)&(((X_<150)&(Y_>204))|((X_>=150)&(Y_>214)));CART=k
CTB=ringout(TIB,4)&(Y_<TIB.argmax(0)[None]+4)&(X_>150)&(X_<218)&(Y_<300)
CPT=ringout(PAT,4)&(X_>np.interp(Y_,[219,286],[62,82]))&(Y_>224)&(Y_<280)
# joint bag: centre line and half width when empty / when full
JP_=np.array([(84,112),(82,140),(84,170),(88,205),(94,240),(108,272),(130,290),(152,288),(176,277),(203,266),(219,244),(216,216)],float);R0=np.array([2.5,3.5,4,5,6,8,8,5,4,5,5,4.]);R1=np.array([15,23,25,20,17,17,15,9,5,8,13,11.])
def polyf(P,X=X_,Y=Y_):
    d=np.full(X.shape,1e9);u=np.zeros(X.shape)
    for i in range(len(P)-1):
        a,b=P[i],P[i+1];ab=b-a;q=np.clip(((X-a[0])*ab[0]+(Y-a[1])*ab[1])/(ab@ab),0,1);e=np.hypot(X-a[0]-q*ab[0],Y-a[1]-q*ab[1]);k=e<d;d[k]=e[k];u[k]=i+q[k]
    return d,u
FATC,_,_=art.cells(H,W,11,10,hx('8a4a14 c07a24 e4a83c f8cc64 ffe89c fff6cc'),(120,58,24),6,lw=1.2,jit=.5)
BGS=bgd('05060f 0b1024 121c3a 1b2c54 27406e',4,(120,250,170))
for g_ in range(0,W,30):BGS[:,g_][DM[:,g_]<.35]=(34,56,98)
for g_ in range(0,H,30):BGS[g_][DM[g_]<.35]=(34,56,98)
LEAK=(70,160)
@functools.lru_cache(40)
def _sect(fi,si):
    f=fi/14;s=si/4;im=BGS.copy();dp=-15*f
    sw=np.exp(-((np.arange(H)-190)/88.)**2)*21*f
    fx=np.interp(np.arange(H),[0,120,200,250,290,330,365,440,519],[24,20,24,30,44,84,132,176,222])-sw;bx=np.interp(np.arange(H),[0,150,230,285,340,430,519],[208,226,247,258,276,300,330])+7*f*np.exp(-((np.arange(H)-245)/40.)**2);fx=gfl(fx,7);bx=gfl(bx,9);a=X_-fx[:,None];b=bx[:,None]-X_;leg=(a>0)&(b>0);e=np.minimum(a,b)
    # muscle with long fibres
    d0=np.where(a<b,a,b);mu=ramp(np.clip(.44+.17*np.sin(d0*.95+1.5*N2+Y_*.02)+.08*N1+.14*(X_<130)-.10*(X_>220),0,.99),hx('3c0a16 64141e 8e2228 b43a34 d25c48 ea8a68'),.9);im[leg]=mu[leg]
    k=leg&(((d0/6.5+.3*N2)%1)<.07);im[k]=(74,16,28)
    k=leg&(e<13);im[k]=FATC[k];k=leg&(e<5.5);im[k]=ramp(np.clip(.78-.03*e+.06*N1+.05*(X_<130),0,.99),hx('5e2a20 98543a c88058 e8ac7c f8cea0 ffe8c8'),.8)[k];im[leg&(np.abs(e-5.5)<.6)]=(120,52,44);im[ringout(leg)]=(24,8,18);im[leg&(np.abs(e-13)<.6)]=(110,36,36)
    im[FM]=FAR[FM]
    # tendons and the fat pad, carried forward with the kneecap
    sh=lambda p:np.array([(x+dp*w,y) for x,y,w in p],float)
    pad=sh([(78,284,.9),(120,292,.3),(150,300,0),(152,330,0),(140,330,.1),(104,312,.6)]);km=np.zeros((H,W),np.uint8);cv2.fillPoly(km,[np.round(pad).astype(np.int32)],1);km=km>0;im[km]=FATC[km];im[ringout(km)]=(96,40,30)
    for P,w in((sh([(48,-5,.2),(44,60,.5),(44,130,.9),(50,180,1),(56,222,1)]),7.5),(sh([(78,280,1),(104,312,.7),(136,340,.2),(166,362,0),(184,392,0)]),7)):
        d,u=polyf(P);q=d<w;v=.62+.16*np.sin(d*2.1)+.07*N1-.05*d/w;im[q]=ramp(np.clip(v,0,.99),hx('6a4a4c a47c70 d0ac94 ecd4b8 faf0dc ffffff'),.8)[q];im[(d>=w)&(d<w+1.3)]=(56,22,28)
    # the joint bag
    J=JP_.copy();wf=np.array([.5,.55,.6,.6,.6,.3,.1,0,0,0,0,0]);J[:,0]+=dp*wf;J[9:,0]+=np.array([0,4,3])*f;d,u=polyf(J);r=np.interp(u,range(12),R0)*(1-f)+np.interp(u,range(12),R1)*f+.6*N2;cav=d<r;th=3.6+4.5*s;wall=(d<r+th)&~cav
    q=(d-r)/th;vv=.66-.35*q+.10*N1+.10*(X_<J[2,0])
    c=ramp(np.clip(vv,0,.99),hx('5c1428 922a40 c4505c e8848a fab8b0 ffe2d6'),.8)
    if s>0:c2=ramp(np.clip(vv-.05,0,.99),hx('2e1014 562018 803a20 a85c34 cc8a58 e8b888'),.8);k=DM<s*1.1;c[k]=c2[k]
    im[wall]=c[wall];k=wall&(np.abs(np.sin(u*9+2*N2))<.16)&(q>.3);im[k]=(196,24,40);im[(d>=r+th)&(d<r+th+1.2)]=(60,14,28)
    im[cav]=ramp(np.clip(.55+.10*N2+.05*N1,0,.99),hx('8a6a2c b8923c dcb858 f4dc88 fff4c0'),.8)[cav]
    pm=np.roll(PAT,int(round(dp)),1);pf=np.roll(FPM,int(round(dp)),1);cp=np.roll(CPT,int(round(dp)),1)
    im[pf]=np.roll(FAR,int(round(dp)),1)[pf];im[pm]=np.roll(PC,int(round(dp)),1)[pm]
    bone=FEM|TIB;im[bone]=BC[bone]
    # cartilage, worn away step by step
    wear=lambda D:(D>5.2-3.6*s*(.6+.9*np.clip(N2+.4,0,1.4)))
    for K,B in((CART,FEM),(CTB,TIB),(cp,pm)):
        D=cv2.distanceTransform((~B).astype(np.uint8),cv2.DIST_L2,5);k=K&~wear(D);im[k]=ramp(np.clip(.86-.07*D+.05*N1,0,.99),hx('2c6a80 5aa4b4 96d2d8 ccf0ee f8fffd'),.7)[k];g_=K&~k;im[g_&~FEM&~TIB]=ramp(np.clip(.5+.2*N1,0,.99),hx('5a3a2a 8a5c3c b88858'),.8)[g_&~FEM&~TIB]
        if s>.2:h=B&(DT(B)<3+5*s)&(N2>.75-.5*s)&K.any()&(cv2.dilate(K.astype(np.uint8),np.ones((13,13)))>0);im[h]=(112,40,40)
    im[MEN]=ramp(np.clip(.6+.15*np.sin(X_*1.3+Y_)+.1*N1,0,.99),hx('3a5a70 6a94a4 a4c8cc dcf0ec'),.8)[MEN];im[ringout(MEN)&~bone]=(20,24,40)
    cv_=cav&~bone&~pm&~CART&~CTB&~cp&~MEN
    return im,cv_,dict(d=d,r=r)
def section(t,f,blood=None,scar=0.,leak=0.):
    """f 0..1 how full; blood = share of the bag that is already red (level climbs)"""
    fi=int(round(14*cl(f)));a,cv_,q=_sect(fi,int(round(4*cl(scar))));im=a.copy();blood=f if blood is None else blood
    lx,ly=LEAK[0]-9*f,LEAK[1]
    if blood>0:
        y=lp(302,92,blood)+1.6*np.sin(X_*.16+t*3);k=cv_&(Y_>y);v=.50+.16*np.sin(X_*.10+Y_*.07+t*1.1+2*N3)+.06*N1-.25*np.clip(1-(q['r']-q['d'])/5,0,1);im[k]=ramp(np.clip(v,0,.99),hx('4c0410 7c0a18 aa1624 d02c34 ec5450 ff9280'),.9)[k];e=cv_&(np.abs(Y_-y)<1.1);im[e]=(255,150,130)
        r=np.random.default_rng(7);n=0
        for i in range(90):
            x=r.uniform(40,226)+3*math.sin(t*1.3+i);yy=(r.uniform(96,302)+5*math.sin(t*.9+i*1.7))
            if 1<yy<H-2 and k[int(yy),int(x)] and k[int(yy),max(0,int(x)-3)] and k[int(yy),min(W-1,int(x)+3)]:cv2.ellipse(im,(int(x),int(yy)),(3,2),int(i*37)%180,0,360,(96,6,18),-1);cv2.ellipse(im,(int(x),int(yy)),(2,1),int(i*37)%180,0,360,(238,70,64),-1)
    if leak>0:
        for i in range(16):
            z=(t*1.5+i/16)%1;x=lx+4+24*z*(.7+.3*math.sin(i));yy=ly+46*z*z+6*math.sin(i*2.4)*z
            if z<leak:cv2.circle(im,(int(x),int(yy)),2,(110,8,20),-1);im[int(yy)-1,int(x)-1:int(x)+1]=(255,120,104)
        glow(im,lx,ly,15+3*math.sin(t*9),(255,70,60),.9)
    return im
if __name__=='__main__':
    import time;t=time.time();o=[section(1.,0,leak=0),section(1.,.5,leak=1),section(1.,1),section(1.,.45,scar=1.)];print((time.time()-t)/4);cv2.imwrite('/home/claude/px/vid/missinglink/w/t4.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
