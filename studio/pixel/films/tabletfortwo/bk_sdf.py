"""the embryo at five weeks (a tiny folded disc on its yolk sac, not a baby), the border with the villi, the seed on a fingertip"""
import sys;sys.path.insert(0,'/home/claude/px/vid/tabletfortwo')
from r3 import *
import film3 as F3
ramp=F3.ramp;W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);lp=lambda a,b,k:a+(b-a)*k
EMB=hx('3a1020 662034 943c48 bc5c5c d98074 eea48c f8c4a6 fedcc2 fff0e0 ffffff');NEU=hx('401428 702a40 a04858 c86c70 e6968a f6bca4 fcd8c0 ffeedc ffffff')
YOL=hx('3a1c08 6a380e 98581a c07e2c deA248 f2c26c fadc98 fff0c4 ffffff'.lower());STK_=hx('3a1a2c 603048 8c5068 b47888 d4a0a4 ecc4bc f8e0d4 fff4ea')
VIL=hx('2c0a1c 561430 842844 aa4458 c96470 e2888a f2aea6 fad0c4 ffeae0 ffffff')
RV=rotm(-24,4,-14)
def ctr(u):                                # u 0 tail .. 1 head : the back line
    return np.array([0,-1.55+3.2*u,.22+.62*math.sin(u*math.pi*.92)-.30*max(0,u-.80)*4*max(0,u-.8)*4*.25])
def embryo(SC=72.,ox=150,oy=262,w=W,h=H):
    s=S();s.at(RV)
    wd=lambda u:float(np.interp(u,[0,.12,.35,.6,.8,.93,1],[.20,.38,.52,.58,.74,.74,.54]))
    for i in range(14):
        u=i/13;c=ctr(u);s.ell((c[0],c[1],c[2]-.16),(wd(u),.24,.26),1,0,.20 if i else 0)
    g=lambda u:float(np.interp(u,[0,.10,.30,.50,.62,.80,.92,1],[.12,.15,.07,.035,.13,.34,.34,.10]))     # half width of the groove: still open at the head
    for sd in(-1,1):
        P=[];R=[]
        for i in range(26):u=i/25;c=ctr(u);P.append((sd*(g(u)+.075),c[1],c[2]+.13+.10*float(np.interp(u,[.5,.8,1],[0,1,.5]))));R.append(float(np.interp(u,[0,.1,.5,.8,1],[.06,.09,.105,.17,.11])))
        s.chain(P,R,2,1,.05)
    for sd in(-1,1):
        for i in range(5):u=.27+.062*i;c=ctr(u);s.ell((sd*.33,c[1],c[2]+.075),(.115,.088,.10),1,2,.03)
    s.ell((0,.02,-1.35),(1.42,1.58,1.18),3,3,0)
    c=ctr(0);s.chain([(0,c[1]+.1,c[2]-.2),(-.1,c[1]-.42,.05),(-.28,c[1]-.95,.10),(-.50,c[1]-1.7,.0),(-.62,c[1]-3.4,-.1)],[.19,.18,.19,.21,.24],4,4,.08)
    o=s.render(w,h,(150-ox)/SC,(oy-260)/SC,SC,6,.45);P=o['P']@RV;m=o['m'];n=noise(h,w,3,2);n1=noise(h,w,1.2,5)
    im,M=shade(o,{1:(EMB,.30,1.03),2:(NEU,.42,1.10),3:(YOL,.16,.80),4:(STK_,.2,1.0)},dz=.8,edge=.07,ol=(44,10,26),tint=np.where(m==3,.05*n,.02*n1))
    # first blood islands on the yolk sac
    r=np.random.default_rng(8);k3=m==3
    for i in range(16):
        a=r.uniform(0,6.28);q=r.uniform(.75,1.35);cx,cy=q*math.cos(a),q*1.08*math.sin(a);d=np.hypot((P[...,0]-cx)/.10,(P[...,1]-cy)/.055);k=k3&(d<1+.2*n1);im[k]=im[k]*.35+np.array([168,40,40])*.65
    u=np.clip((P[...,1]+1.55)/3.2,0,1);gr=(m==1)&(np.abs(P[...,0])<.32)&(u>.02);xg=np.interp(u,[0,.10,.30,.50,.62,.80,.92,1],[.12,.15,.07,.035,.13,.34,.34,.10]);k=gr&(np.abs(P[...,0])<xg*.95+.02);im[k]=im[k]*.62+np.array([90,20,50])*.10
    brain=((m==2)|k)&(u>.60);neur=(m==2)|k
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=M,brain=brain,neur=neur,yolk=k3,u=u.astype(np.float32),x=P[...,0].astype(np.float32),c=(ox,oy),SC=SC)
# ---------------------------------------------------------------- the border
def tree(s,x0,y0,L,seed,paths):
    r=np.random.default_rng(seed);sw=r.uniform(-.25,.25);T_=[(x0,y0+.35,0),(x0+.05*sw,y0,0),(x0+sw*.5,y0-L*.35,.05),(x0+sw,y0-L*.68,.1),(x0+sw*1.3,y0-L,.12)];s.chain(T_,[.40,.29,.25,.23,.24],1,0,.14);paths.append(T_[::-1]);n=5
    for i in range(n):
        u=.30+.62*i/(n-1);k=u*3+1;j=min(3,int(k));a=np.array(T_[j]);b=np.array(T_[min(4,j+1)]);p=a+(b-a)*(k-j);sd=1 if (i+seed)%2 else -1;l=r.uniform(.42,.66)*(1.1-.3*u);z=r.uniform(-.25,.35);q=p+np.array([sd*l*.75,-l*.30,z*.6]);e=p+np.array([sd*l*1.12,-l*.95,z]);s.chain([p,q,e],[.17,.155,.18],1,0,.10);paths.append([tuple(e),tuple(q),tuple(p)]+[tuple(T_[z_]) for z_ in range(min(j,3),-1,-1)])
        if r.random()<.75:f=q+np.array([sd*.30,.22,.1]);s.chain([q,f],[.13,.15],1,0,.08)
SCB,PLY=54.,232
def border():
    s=S();paths=[];xs=[-2.15,-1.0,.12,1.22,2.3];Ls=[2.7,3.2,2.8,3.3,2.6]
    for i,(x,L) in enumerate(zip(xs,Ls)):tree(s,x,0,L,i+3,paths)
    s.box((0,.42,-.2),(3.4,.26,.9),.12,2,1,.10)
    o=s.render(W,H,0,(PLY-260)/SCB,SCB,6,.4);n=noise(H,W,2,4);n1=noise(H,W,1.1,7);im,M=shade(o,{1:(VIL,.30,1.02),2:(STK_,.15,.94)},dz=.8,edge=.12,ol=(34,6,22),tint=.03*n+.02*n1)
    # knobbly outer lining of the villi
    e=cv2.distanceTransform((o['m']==1).astype(np.uint8),cv2.DIST_L2,3);k=(e>1.5)&(e<3.2)&(np.sin(X*1.1+Y*.9+n*2)>.25);im[k]=im[k]*.72+np.array([110,30,70])*.28
    px=lambda p:(150+p[0]*SCB,PLY-p[1]*SCB);pp=[[px(q) for q in p] for p in paths]
    v=im.copy()
    for i,p in enumerate(pp):                                # capillary loops shining through
        q=np.array(p);t=np.linspace(0,len(q)-1,30);c=np.stack([np.interp(t,range(len(q)),q[:,j]) for j in(0,1)],1);c=gaussian_filter(c,(2,0),mode='nearest')
        for dx,col in((-2,(196,44,54)),(3,(74,84,176))):
            l=np.zeros((H,W),np.uint8);cv2.polylines(l,[(c+[dx,0]).astype(np.int32)],False,1,2);k=(l>0)&(o['m']==1)&(e>2.5);v[k]=v[k]*.25+np.array(col)*.75
        pp[i]=c
    return dict(im=v.astype(np.uint8),m=M,paths=pp)
def seed():
    s=S();s.at(rotm(20,30,-28));s.ell((0,-.18,0),(.62,.80,.36),1);s.ell((0,.42,0),(.36,.62,.25),1,0,.4);s.cone((0,.85,0),(0,1.12,0),.13,.05,1,0,.25);o=s.render(120,150,0,.1,52,5,.4);n=noise(150,120,1.3,3);im,M=shade(o,{1:(hx('5a3a18 865c28 b08440 cea860 e4c888 f2dcac faecce fffaea ffffff'),.35,1.0)},dz=.8,ol=(50,26,12),tint=.04*n);return dict(im=im,m=M)
if __name__=='__main__':
    e=embryo();b=border();sd=seed();se=embryo(SC=30.,ox=150,oy=110);pickle.dump(dict(e=e,b=b,s=sd,se=se),open(AD+'sdf.pkl','wb'));show([rgba(q['im'],q['m']) for q in(e,b,sd,se)],D+'t/sdf.png',k=2)
