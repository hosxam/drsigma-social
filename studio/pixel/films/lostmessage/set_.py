"""the hallway: hook, shelf with seven jugs, bench, chequered floor; helmet; one jug; the boy"""
from byk import *
import time
T0=time.time()
def tick(s):print(s,round(time.time()-T0,1),flush=True)
WAL,WAI,RAIL,SHF,FLA,FLB,BRS,BNC,HRED,HCRM,HBLK,HSTR,JUG,BOT,CAPB=range(100,115)
PAL.update({WAL:hx('5a2c3a 8a4648 b4685a d48e70 ecb48c f8d2ae ffe8cc fff6e6'),WAI:hx('12302e 1e4c44 30705e 4c947a 74b698 a2d2b6 cce8d4 eefaf0'),RAIL:hx('1c0e14 3a1a1c 642e24 90482e b86a40 dc9460 f6c290 ffe6c4'),SHF:hx('1c0e14 3a1a1c 642e24 90482e b86a40 dc9460 f6c290 ffe6c4'),
 FLA:hx('4a3a4a 7a6470 a89290 cebaa8 e8d8be f8ecd6 fffaee'),FLB:hx('10242c 1a3c44 285a60 3e7c7e 60a09c 8cc4ba bce2d6'),BRS:hx('2a1408 5a3410 90601c c0902e e4be54 f8e294 fffbe0'),BNC:hx('201018 441e22 743430 a25040 cc7452 eaa274 fccfa2 fff0d6'),
 HRED:hx('2c040e 5e0a1a 98142a cc2836 ee4c46 fc7e66 ffb49a fff0e4'),HCRM:hx('5a4a58 907e84 c0b0a8 e2d6c4 f6eedc ffffff'),HBLK:hx('06060c 12121e 24243a 3e3e5a 60607e 9292aa'),HSTR:hx('0a0a14 1a1a2c 303048 50506c 7c7c98'),
 BOT:hx('0a2a4c 124a7a 2076ac 44a4d2 80cce8 bce8f6 f0fcff'),CAPB:hx('0c2050 16387e 2656ae 4a80d4 86b0ee c8defc')})
PAL.update({HOOD:hx('1a0c34 30185a 4c2a88 6c42b0 8e64d0 b28ee6 d6bef6 f4eaff'),HTR:hx('6a3a08 a86414 e0982a f8c654 fee694 fffbd8'),SHO:hx('24303a 3c5060 5a7486 7e9aaa a6bec8 ccdce0 eef6f6'),SHOE:hx('0c2c2c 164a46 247066 3c9a8a 68c0aa a2e0cc e0faf0')})
def cbox(S,x0,x1,y0,y1,z0,z1,mid,n=26):v,f=sbox(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),n=n);addw(S,v,f,mid)
# ------------------------------------------------------------- bicycle helmet: shell with vents, units = head units; x side, y up, z front
def helmet(S,M=np.eye(3),T=(0,0,0),k=1.):
    a,b,c=1.0,.86,1.36;n,m=240,110;th=np.linspace(0,2*np.pi,n,endpoint=False);ph=np.linspace(0,np.pi/2,m);t,p=np.meshgrid(th,ph,indexing='ij');X=np.cos(p)**.85*np.sin(t);Z=np.cos(p)**.85*np.cos(t);Y=np.sin(p)
    # lower rim dips at the back, lifts over the ears
    rim=-.16*np.clip(-Z,0,1)**2+.10*np.exp(-(Z/.35)**2)*np.abs(X)
    def vent(x,z):
        d=np.full(x.shape,9.)
        for cx,cz,rx,rz in((0,.42,.085,.36),(0,-.46,.085,.34),(.30,.36,.080,.34),(-.30,.36,.080,.34),(.30,-.44,.080,.32),(-.30,-.44,.080,.32),(.60,.20,.075,.30),(-.60,.20,.075,.30),(.58,-.42,.070,.24),(-.58,-.42,.070,.24)):
            d=np.minimum(d,np.hypot((x-cx)/rx,(z-cz)/rz))
        return d
    v=vent(X,Z);inn=ss(v,1.12,.80);rdg=.035*np.cos(X*21)*np.clip(1.3-np.hypot(X,Z*.7),0,1)
    r=1+rdg-.26*inn;P=np.stack([a*X*r,b*Y*r+rim*(1-Y),c*Z*r],-1)
    A=np.stack([X,Y,Z,v],-1);G=lambda q:((q*k)@M.T+np.array(T))*np.array([1,-1,1])
    S.grid(np.concatenate([G(P),G(P[:1])],0),np.concatenate([A,A[:1]],0),HRED)
    # inner liner and rim band
    Pi=np.stack([a*X*.80,b*Y*.74+rim*(1-Y)-.01,c*Z*.82],-1);S.grid(np.concatenate([G(Pi),G(Pi[:1])],0)[:, ::-1],np.concatenate([A,A[:1]],0)[:,::-1],HBLK)
    w=np.linspace(0,1,5);R0=P[:,0][:,None]*(1-w[None,:,None])+Pi[:,0][:,None]*w[None,:,None];R0[...,1]-=.03*np.sin(np.pi*w);R0=np.concatenate([R0,R0[:1]],0);S.grid(G(R0),np.zeros(R0.shape[:2]+(4,)),HCRM)
    # peak
    u=np.linspace(-1,1,40);q=np.linspace(0,1,8);U,Q=np.meshgrid(u,q,indexing='ij');px=.80*np.sin(U*1.05);pz=1.36*np.cos(U*.95)*(1+.02)+.34*Q*np.cos(U*1.2)**.6;py=.16+.05*Q-.12*U*U;top=np.stack([px,py,pz-.12],-1);S.grid(G(top),np.zeros((40,8,4)),HBLK);S.grid(G(top-np.array([0,.05,0]))[:,::-1],np.zeros((40,8,4)),HBLK);
    # straps
    for s in(1,-1):
        C=np.array([[s*.80,.0,.42],[s*.78,-.45,.20],[s*.40,-.92,.16],[0,-1.05,.18]]);u_=np.linspace(0,3,26);C=np.stack([np.interp(u_,range(4),C[:,i]) for i in range(3)],1);C=np.stack([gf(C[:,i],1.8,mode='nearest') for i in range(3)],1);S.tube(G(C),.045*k,HSTR,k=8)
        C=np.array([[s*.78,-.02,-.55],[s*.76,-.25,-.15],[s*.70,-.55,.18]]);u_=np.linspace(0,2,16);C=np.stack([np.interp(u_,range(3),C[:,i]) for i in range(3)],1);S.tube(G(C),.042*k,HSTR,k=8)
def shadeH(q,scale,pid,v):
    pt,A=q['part'],q['A'];k=pt==HRED;b=light(q['N'],q['ao'],None,.20,.18,.52);v[k]=b[k];x,y,z,vv=[A[...,i] for i in range(4)];w=k&(vv<.86);pid[w]=HBLK;v[w]=np.clip(b[w]*.75,0,.99);e=k&(np.abs(vv-.92)<.07);v[e]*=.72
    st=k&(vv>1.0)&(np.abs(np.abs(x)-.15)<.035);pid[st]=HCRM;st=k&(vv>1.)&(y<.10);pid[st]=HCRM;v[st]=np.clip(b[st],0,.99)
    for m,g in((HBLK,.3),(HCRM,.2),(HSTR,.1)):k=pt==m;b=light(q['N'],q['ao'],None,g,.2,.56);v[k]=b[k]
def hall(S,jugs=True):
    zw=-2.
    cbox(S,-16,16,-1.2,22,zw-1,zw,WAL,60);cbox(S,-16,16,0,4.6,zw-1,zw+.18,WAI,60);cbox(S,-16,16,4.5,4.9,zw-1,zw+.42,RAIL,40);cbox(S,-16,16,0,.7,zw-1,zw+.4,RAIL,40);cbox(S,-16,16,-1.,0,zw-1,22,FLA,60)
    cbox(S,-5.3,5.3,9.9,10.25,zw-.2,zw+2.1,SHF,30)
    cbox(S,3.05,3.45,14.1,15.0,zw-.1,zw+.30,SHF,20);S.tube(np.array([[3.25,-14.5,zw+.2],[3.25,-14.35,zw+.7],[3.25,-14.45,zw+1.0],[3.25,-14.8,zw+1.15]]),.10,BRS,k=10)
    for x in(-4.4,4.4):cbox(S,x-.16,x+.16,8.4,9.9,zw-.1,zw+.35,SHF,20);cbox(S,x-.16,x+.16,9.55,9.9,zw-.1,zw+1.7,SHF,20)
def shadeR(q,scale):
    pt,A,N,ao=q['part'],q['A'],q['N'],q['ao'];x,y,z=A[...,0],A[...,1],A[...,2];P=np.stack([x,y,z],-1)+60;n1=vn(P,.35,3);n2=vn(P,1.4,5);n3=vn(P,5.,6);pid=np.where(pt<0,255,pt);v=light(N,ao,.03*scale*n3*.3,.05,.20,.54)+.04*n1+.03*n2
    k=pt==WAL;v[k]+=.03;# paper: small diamonds
    fx,fy=(x*.8)%1-.5,(y*.8)%1-.5;d=k&(np.abs(fx)+np.abs(fy)<.13);v[d]+=.13;d=k&(np.abs(np.abs(fx)+np.abs(fy)-.5)<.025);v[d]-=.08
    k=pt==WAI;g=np.abs((x*.62)%1-.5);v[k]+=.10;v[k&(g>.46)]-=.30;v[k&(g>.42)&(g<=.46)]+=.10
    for m in(RAIL,SHF,BNC):k=pt==m;v[k]+=(.07*np.sin(vn(np.stack([x*.5,y*6,z*6],-1)+40,1.,8)*9))[k]
    k=(pt==FLA);cc=(np.floor(x*.42)+np.floor(z*.42))%2;fb=k&(cc>0);pid[fb]=FLB;v[k]+=.10;j=k&((np.abs((x*.42)%1)<.03)|(np.abs((z*.42)%1)<.03));v[j]-=.18
    e=edges(q['P'],q['m'],.16*scale)&~np.isin(pt,(FLA,WAL));pid[e]=OUTL;return pid,np.clip(v,0,.99)
CU=np.array([0,6.0,0.]);SCU=26.;RU=rot(0,17)
pu=lambda p,sc=SCU,c=CU,w=300,h=520:((np.asarray(p,float)-c)@RU.T*sc*[1,-1,1]+[w/2,h/2,0])[:2]
def castU(S,sc=SCU,c=CU,w=300,h=520,aon=20,aol=3.):setdim(w,h);return S.cast(R=RU,c=(c[0],-c[1],c[2]),w=w,h=h,aon=aon,aol=aol*sc,scale=sc)
def jugmesh(S,T=(0,0,0),k=1.):
    """round-shouldered jug, 1 litre, handle on the right"""
    pr=[(0,.0),(.50,.0),(.60,.05),(.64,.2),(.66,.9),(.62,1.25),(.46,1.55),(.36,1.70),(.36,1.92),(.42,2.0),(.38,2.02),(.0,2.02)];pr=np.array(pr);u=np.linspace(0,len(pr)-1,60);r=np.interp(u,range(len(pr)),pr[:,0]);y=np.interp(u,range(len(pr)),pr[:,1]);r=gf(r,1.2,mode='nearest');th=np.linspace(0,2*np.pi,60);G=np.stack([r[:,None]*np.sin(th),np.repeat(y[:,None],60,1),r[:,None]*np.cos(th)],-1)
    sp=ss(G[...,1],1.7,2.0)*np.exp(-((np.arctan2(G[...,2],-G[...,0]-0.)-.0)/.4)**2);G[...,0]-=.16*sp
    S.grid((G*k+T)*np.array([1,-1,1]),np.concatenate([G,np.repeat(np.repeat(np.sin(th)[None,:,None],60,0),1,2)],-1),JUG)
    C=np.array([[.40,1.82,0],[.86,1.80,0],[.98,1.45,0],[.92,1.0,0],[.62,.72,0]]);u=np.linspace(0,4,30);C=np.stack([np.interp(u,range(5),C[:,i]) for i in range(3)],1);C=np.stack([gf(C[:,i],1.6,mode='nearest') for i in range(3)],1);A=np.zeros((30,4));S.tube((C*k+T)*np.array([1,-1,1]),.085*k,BRS,k=12)
JC=[-4.12+i*1.34 for i in range(7)];JK=.76;SHY=10.25;SHZ=-.9
if __name__=='__main__':
    S=Scene();hall(S);q=castU(S,aon=12);pid,v=shadeR(q,SCU);im=color(pid,v,PAL)
    S=Scene();helmet(S,rot(35,18));setdim(200,200);q=S.cast(R=np.eye(3),c=(0,0,0),w=200,h=200,aon=12,aol=60,scale=60);p=np.where(q['part']<0,255,q['part']);v=light(q['N'],q['ao'],None,.2,.2,.56);shadeH(q,60,p,v);h=color(p,np.clip(v,0,.99),PAL);h[p==255]=90
    S=Scene();helmet(S,rot(-50,-30));q=S.cast(R=np.eye(3),c=(0,0,0),w=200,h=200,aon=12,aol=60,scale=60);p=np.where(q['part']<0,255,q['part']);v=light(q['N'],q['ao'],None,.2,.2,.56);shadeH(q,60,p,v);h2=color(p,np.clip(v,0,.99),PAL);h2[p==255]=90
    S=Scene();jugmesh(S);q=S.cast(R=RU,c=(.1,-1,0),w=100,h=120,aon=12,aol=60,scale=50);p=np.where(q['part']<0,255,HCRM);p[q['part']==BRS]=BRS;v=light(q['N'],q['ao'],None,.2,.2,.56);j=color(p,np.clip(v,0,.99),PAL)
    c=np.zeros((520,560,3),np.uint8);c[:,:300]=im;c[:200,300:500]=h;c[200:400,300:500]=h2;c[400:520,300:400]=j;cv2.imwrite('w/t.png',cv2.resize(c[...,::-1],None,fx=2,fy=2,interpolation=0));tick('ok')
