import sys,os,time,pickle;sys.path[:0]=['/home/claude/px/vid/bathtub','/home/claude/px/vid/guestlist','/home/claude/px/mesh','/home/claude/px']
from props import *           # guestlist geometry helpers (read only)
from geom import *
from geom import ss_
HERE='/home/claude/px/vid/bathtub/';T0=time.time()
LK=np.array([-.48,.60,.64]);LK/=np.linalg.norm(LK);HH=LK+np.array([0,0,1]);HH/=np.linalg.norm(HH)
PN=[];PA=[]
def pal(n,s):PN.append(n);p=hx(s);assert len(p)==11,(n,len(p));PA.append(p);return n
pal('none','000000 '*11)
pal('sky','6a4a86 86589a a468a4 c27aa4 dc8e9e eea498 f6ba98 fbcea2 fde0b4 feeecc fff8e6')
pal('wall1','4a2430 6a3838 8c5244 ac6e54 c68a66 daa47c e8bc94 f2d0ac f9e2c6 fdf0de fffaf0')
pal('wall2','2e2440 463656 604c6c 7c6682 988296 b29eaa cab8bc deced0 ece0de f6eeea ffffff')
pal('dark','120a22 1c1032 281844 342256 402c66 4e3a76 5e4a88 725e9c 8a78b0 a698c6 c8bedc')
pal('teal','04242c 083840 0e4e54 186668 28807c 409a92 62b2a6 8acabc b2decf d6eee4 f4fcf8')
pal('floor','34203e 4a3050 624462 7c5c74 967686 b09298 c6acaa d8c4bc e8d8ce f4eae0 fffaf4')
pal('slab','241832 382844 503c58 6a546e 867084 a28c9a bca8b0 d2c2c6 e4d8d8 f2eaea ffffff')
pal('earth','0e0614 180a1c 241026 32182e 422236 542e3e 683c48 7e4e54 966464 b08078 cca494')
pal('brick','1e080e 34101a 4c1a24 662830 80383c 9a4c4a b0645c c48072 d89e8c e8beac f6decc')
pal('enamel','3c3a5a 5c5c7c 7e80a0 a0a4be bcc2d4 d2d8e4 e2e8ef eef3f7 f7fafc ffffff ffffff')
pal('cutf','6a2030 8a2c38 a83c42 c0504e d4685e e48474 f0a08c f8bca6 fcd4c2 feeae0 ffffff')
pal('brass','241004 442208 6a3a0e 925616 b87624 d6983a eab85a f6d484 fce8b0 fff6da ffffff')
pal('steel','101424 1e2638 323c52 4a566e 66748c 8492a8 a2b0c2 c0ccd8 dae2ea eef3f7 ffffff')
pal('red','30040c 540a16 7c1220 a41e2a c63236 de4e48 ee7060 f8967e fcbca4 fedccc ffffff')
pal('day','1c5a78 2c7c98 46a0b6 6cc0cc 96d8da bce8e2 d8f2e6 ecf8e8 f8fcee fffff6 ffffff')
pal('green','04180e 0a2c16 144420 22602c 367c38 52984a 76b264 9eca86 c4deac e2f0d0 f8fcf0')
pal('dusk','06061c 0a0c2c 10143e 181e52 222a68 303a7e 424e94 5a68aa 7a88c0 a2aed6 d2daee')
pal('wood','1e0c08 341610 4c2216 66301e 824228 9e5834 b87046 ce8c60 e0a980 f0c8a4 fae4cc')
ID={n:i for i,n in enumerate(PN)}
def cam(S):return dict(S=S,w=int(round((WX1-WX0)*S)),h=int(round((WY1-WY0)*S)))
RM=np.array([[1,0,0],[0,CP,-SP],[0,SP,CP]])
def rend(parts,S,win=(WX0,WX1,WY0,WY1),aon=20,aol=.30,edge=.03):
    """parts (mesh,palette,style) -> v, pid, X (world), line mask"""
    x0,x1,y0,y1=win;w=int(round((x1-x0)*S));h=int(round((y1-y0)*S));V=[];F=[];M=[];o=0
    for i,(m,p,s) in enumerate(parts):V.append(np.asarray(m.vertices));F.append(np.asarray(m.faces)+o);M.append(np.full(len(m.faces),i));o+=len(m.vertices)
    Q=np.concatenate(V)@RM.T;F=np.concatenate(F);M=np.concatenate(M);m=trimesh.Trimesh(Q,F,process=False);I=RayMeshIntersector(m)
    X,Y=np.meshgrid(x0+(np.arange(w)+.5)/S,y1-(np.arange(h)+.5)/S);O_=np.stack([X.ravel(),Y.ravel(),np.full(X.size,Q[:,2].max()+1)],1);D=np.tile([0,0,-1.],(len(O_),1));tri=I.intersects_first(O_,D);hit=np.flatnonzero(tri>=0);f=F[tri[hit]];a,b,c=Q[f[:,0]],Q[f[:,1]],Q[f[:,2]]
    n=np.cross(b-a,c-a);d=np.einsum('ij,ij->i',a-O_[hit],n)/(-n[:,2]+1e-12*(n[:,2]==0));p=O_[hit]+D[hit]*d[:,None];bc=np.clip(np.nan_to_num(trimesh.triangles.points_to_barycentric(np.stack([a,b,c],1),p),nan=.33),0,1);bc/=bc.sum(1,keepdims=True)
    N=(m.vertex_normals[f]*bc[...,None]).sum(1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;N[N[:,2]<0]*=-1;r=np.random.default_rng(1);ac=np.zeros(len(p))
    for i in range(aon):
        q=r.standard_normal((len(p),3));q/=np.linalg.norm(q,axis=1,keepdims=True);q=q+N;q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-9;t=I.intersects_first(p+N*.004,q);g=t>=0;tt=np.full(len(p),1e9);fq=F[t[g]];pa=Q[fq[:,0]];na=np.cross(Q[fq[:,1]]-pa,Q[fq[:,2]]-pa);den=np.einsum('ij,ij->i',na,q[g]);tt[g]=np.abs(np.einsum('ij,ij->i',pa-p[g],na)/np.where(np.abs(den)<1e-12,1e-12,den));ac+=np.clip(tt/aol,0,1)
    ac/=aon;ln=np.array([-.62,.70,.36]);ln/=np.linalg.norm(ln);sh=(I.intersects_first(p+N*.006,np.tile(ln,(len(p),1)))<0).astype(float)
    Z=lambda a,fl=0.:(lambda o:(o.__setitem__(hit,a),o.reshape((h,w)+a.shape[1:]))[1])(np.full((w*h,)+a.shape[1:],fl,dtype=float))
    pid=Z(M[tri[hit]].astype(float),-1).astype(int);H_=pid>=0;N=Z(N);A=Z(p@RM);ac=Z(ac);z=Z(p[:,2],-99.);sh=Z(sh)
    df=np.clip(N@LK,0,1);sp=np.clip(N@HH,0,1);rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N@np.array([.85,-.1,-.2])+.25,0,1);tint=np.zeros((h,w));gl=np.zeros((h,w));n0=vn(A,5,9);n1=vn(A,26,3)
    out=np.zeros((h,w),np.uint8)
    for i,(m_,p_,s) in enumerate(parts):
        k=pid==i
        if not k.any():continue
        out[k]=ID[p_]
        if s=='metal':gl[k]=(.55*sp**30+.22*np.exp(-((N[...,1]+.25)/.16)**2)-.12*np.exp(-((N[...,1]-.05)/.12)**2))[k]
        elif s=='enam':gl[k]=.35*sp[k]**50;tint[k]=(.012*n1)[k]
        elif s=='wall':tint[k]=(.05*n0+.03*n1)[k]
        elif s=='wood':tint[k]=(.07*np.sin(A[...,1]*70+4*n0))[k]
        elif s=='pave':
            u=A[...,0]/.24;v_=A[...,2]/.24;row=np.floor(v_);u=u+.5*(row%2);e=(np.abs(u-np.round(u))<.04)|(np.abs(v_-np.round(v_))<.055);tint[k]=(.05*np.sin(np.floor(u)*12.9+row*78.2)+.03*n1-.16*e)[k]
    v=.06+.46*df*(.35+.65*ac)*(.62+.38*sh)+.30*ac+.14*rim+gl+tint
    sl=np.minimum(2.2*np.hypot(N[...,0],N[...,1])/np.maximum(N[...,2],.08)/S,.16);e=np.zeros((h,w),bool)
    for s_ in((0,1),(1,0),(0,-1),(-1,0)):e|=H_&(np.roll(z,s_,(0,1))-z>edge+sl)
    return dict(v=np.where(H_,np.clip(v,0,.995),0).astype(np.float32),pid=out,e=e,A=A.astype(np.float32),z=z.astype(np.float32))
def tube(P,R,k=20):
    P=np.array(P,float);V=[];n=len(P);R=np.broadcast_to(R,(n,));pa=None
    for i in range(n):
        t=P[min(n-1,i+1)]-P[max(0,i-1)];t/=np.linalg.norm(t)
        a=np.cross(t,[0,0,1.]) if pa is None else pa-t*(pa@t);a/=np.linalg.norm(a)+1e-9;pa=a;b=np.cross(a,t)
        for q in np.linspace(0,2*np.pi,k,endpoint=False):V.append(P[i]+R[i]*(a*np.cos(q)+b*np.sin(q)))
    F=[]
    for i in range(n-1):
        for j in range(k):p,q=i*k+j,i*k+(j+1)%k;F+=[(p,q,p+k),(q,q+k,p+k)]
    V+=[P[0],P[-1]];c=len(V)-2
    for j in range(k):F+=[(c,(j+1)%k,j),(c+1,(n-1)*k+j,(n-1)*k+(j+1)%k)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();return m
def sm(P,n=60):
    from scipy.interpolate import CubicSpline
    P=np.array(P,float);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(d,P)(np.linspace(0,d[-1],n))
def tubM():
    TH=np.linspace(np.pi,2*np.pi,150);RR=np.concatenate([np.linspace(0,.8,30),np.linspace(.81,1,46)])
    def surf(o):
        def f(u,v):
            i=int(round(u*(len(TH)-1)));r=RR[int(round(v*(len(RR)-1)))];c,s=np.cos(TH[i]),np.sin(TH[i]);q=1/((abs(c))**NN+(abs(s))**NN)**(1/NN);x=AX*r*q*c;z=min(0,BZ*r*q*s);y=float(yin(x,z))
            if o:x*=1+.055/AX;z*=1+.055/BZ;y=y-.06*(1-r**6)-.0
            return (x,y,z)
        m=grid(f,len(TH),len(RR));c=np.asarray(m.triangles_center);k=np.hypot(c[:,0]-DX,c[:,2])>RP;return trimesh.Trimesh(m.vertices,np.asarray(m.faces)[k],process=False)
    # cut face: ring between inner and outer profile at z=0
    xs=np.linspace(-1,1,401);xi=AX*np.sign(xs)*np.abs(xs)**.6;yi=yin(xi,0*xi);xo=xi*(1+.055/AX);yo=yi-.06*(1-np.abs(xi/AX)**6);V=[];F=[]
    for i in range(401):V+=[(xi[i],yi[i],.001),(xo[i],yo[i],.001)]
    for i in range(400):
        if abs((xi[i]+xi[i+1])/2-DX)<RP:continue
        a=2*i;F+=[(a,a+1,a+2),(a+1,a+3,a+2)]
    cutm=trimesh.Trimesh(np.array(V),np.array(F),process=False)
    a=np.linspace(np.pi,2*np.pi,110);q=1/(np.abs(np.cos(a))**NN+np.abs(np.sin(a))**NN)**(1/NN);x=(AX+.045)*q*np.cos(a);z=(BZ+.045)*q*np.sin(a);z[[0,-1]]=0;rim=tube(np.stack([x,rimh(x)+.012,z],1),.058,18)
    return surf(0),surf(1),cutm,rim
def foot(x,s):
    leg=tube(sm([(x,-.60,-.06),(x+s*.10,-.70,-.05),(x+s*.09,-.80,-.05),(x+s*.02,-.86,-.04),(x+s*.03,-.90,-.02)],24),np.interp(np.linspace(0,1,24),[0,.4,.8,1],[.085,.06,.035,.05]),16);return cat(leg,ball((x+s*.03,-.905,.0),(.065,.045,.06)),*[ball((x+s*.03+d,-.915,.045),(.022,.032,.03)) for d in(-.04,0,.04)])
def pipes():
    A=[((DX,-.70),(DX,-1.12)),((DX,-1.12),(NX[0],-1.40)),((NX[0],-1.40),(NX[0],-1.84)),((DX,-1.12),(NX[1],-1.40)),((NX[1],-1.40),(NX[1],-1.84))];h=.0095
    x=np.arange(NX[0]-.16,NX[1]+.16,h);y=np.arange(-1.90,-.66,h);z=np.arange(-.15,.05,h);G=np.stack(np.meshgrid(x,y,z,indexing='ij'),-1)
    d=np.min([np.linalg.norm(G-(lambda a,b,u:a+u[...,None]*(b-a))(np.array(a+(0,)),np.array(b+(0,)),np.clip(((G-np.array(a+(0,)))@(np.array(b+(0,))-np.array(a+(0,))))/np.sum((np.array(b)-np.array(a))**2),0,1)),axis=-1) for a,b in A],0)
    f=np.maximum(np.maximum(np.maximum(d-.108,RP-d),G[...,2]-.012),np.maximum(-1.84-G[...,1],G[...,1]+.755));v,fc,_,_=marching_cubes(f,0.);v=v*h+np.array([x[0],y[0],z[0]]);m=trimesh.Trimesh(v,fc,process=False)
    if m.volume<0:m=trimesh.Trimesh(v,fc[:,::-1],process=False)
    fl=[]
    for (px,py) in((DX,-.86),(NX[0],-1.50),(NX[0],-1.80),(NX[1],-1.80)):
        a=np.linspace(np.pi,2*np.pi,30);fl+=[tube(np.stack([px+.128*np.cos(a),np.full(30,py),.128*np.sin(a)+.01],1),.024,10)]
    return m,cat(*fl)
def tap():
    x=WH[0];P=sm([(x,-.93,-.60),(x,-.2,-.60),(x,.4,-.60),(x,.86,-.60),(x-.03,1.05,-.57),(x-.14,1.20,-.48),(x-.27,1.215,-.36),(x-.41,1.12,-.25),(MOUTH[0],.93,-.20),(MOUTH[0],.72,-.20)],90);R=np.full(90,.066);b=tube(P,R,24)
    dn=lathe([(0,.0),(.100,.0),(.108,.02),(.108,.05),(.092,.07),(.080,.13),(.070,.16),(0,.16)],40);noz=mv(dn,(MOUTH[0],MOUTH[1],-.20))
    body=cat(mv(lathe([(.066,-.2),(.10,-.17),(.128,-.10),(.138,0),(.128,.10),(.10,.17),(.066,.2)],40),(x,.52,-.60)),mv(lathe([(.066,0),(.105,.01),(.105,.05),(.066,.06)],40),(x,.93,-.60)),mv(lathe([(.066,0),(.16,.01),(.17,.05),(.08,.08)],40),(x,-.93,-.60)),mv(lathe([(.066,0),(.10,.01),(.10,.04),(.066,.05)],40),(x,.20,-.60)))
    stem=cyl((x,.52,-.60),(x,.52,WH[2]-.02),.036,20);col=cyl((x,.52,-.50),(x,.52,-.44),.085,24);return cat(b,noz,body,stem,col)
def wheel(q):
    a=np.linspace(0,2*np.pi,72,endpoint=False);x,y,z=WH;c=np.stack([x+WR*np.cos(a),y+WR*np.sin(a),np.full(72,z)],1);V=[];F=[];k=12
    for i in range(72):
        n=np.array([np.cos(a[i]),np.sin(a[i]),0]);w=1+.10*np.cos(a[i]*12-q*12)
        for u in np.linspace(0,2*np.pi,k,endpoint=False):V.append(c[i]+.034*w*(n*np.cos(u)+np.array([0,0,1.])*np.sin(u)))
    for i in range(72):
        for j in range(k):p,r=i*k+j,i*k+(j+1)%k;p2,r2=((i+1)%72)*k+j,((i+1)%72)*k+(j+1)%k;F+=[(p,r,p2),(r,r2,p2)]
    t=trimesh.Trimesh(np.array(V),np.array(F),process=False);t.fix_normals();sp=[cyl((x,y,z),(x+WR*np.cos(q+i*np.pi/2),y+WR*np.sin(q+i*np.pi/2),z),.021,12) for i in range(4)];return cat(t,*sp),cat(ball((x,y,z+.02),(.062,.062,.05)),cyl((x,y,z),(x,y,z+.075),.022,14))
def building(x0,x1,z,y1,wins,arch=(),tower=False):
    B=[(BX(x0,x1,-.95,y1,z-1.,z),'wall1','wall'),(BX(x0-.03,x1+.03,y1,y1+.05,z-1.,z+.03),'wall1','wall')];n=int((x1-x0)/.11)
    B.append((cat(*[BX(x0+(i+.12)*(x1-x0)/n,x0+(i+.66)*(x1-x0)/n,y1+.05,y1+.12,z-.05,z+.02) for i in range(n)]),'wall1','wall'))
    def ar(cx,y0,w,h):
        a=np.linspace(0,np.pi,14);p=[(cx+w,y0),(cx+w,y0+h)]+[(cx+w*np.cos(q),y0+h+w*1.15*np.sin(q)) for q in a]+[(cx-w,y0+h),(cx-w,y0)];c=(cx,y0+h*.5);V=[(q[0],q[1],z+.012) for q in p]+[(c[0],c[1],z+.012)];m=trimesh.Trimesh(np.array(V),np.array([(i,(i+1)%len(p),len(p)) for i in range(len(p))]),process=False);m.fix_normals();return m
    for (cx,y0,w,h) in wins:B+=[(ar(cx,y0-.02,w+.03,h+.02),'wall2','x'),(trimesh.Trimesh(np.asarray(ar(cx,y0,w,h).vertices)+np.array([0,0,.008]),ar(cx,y0,w,h).faces,process=False),'dark','x'),(BX(cx-w,cx-w*.12,y0,y0+h,z+.02,z+.03),'teal','x')]
    if tower:
        xm=(x0+x1)/2;w=.17;B+=[(BX(xm-w,xm+w,y1,y1+.80,z-.55,z-.2),'wall1','wall'),(BX(xm-w-.03,xm+w+.03,y1+.80,y1+.85,z-.58,z-.17),'wall1','wall')]+[(BX(xm+d-.028,xm+d+.028,y1+.34,y1+.72,z-.2,z-.19),'dark','x') for d in(-.105,0,.105)]
        B.append((cat(*[cyl((xm+d,y1+.24,z-.3),(xm+d,y1+.24,z-.08),.014,8) for d in(-.12,0,.12)]),'wood','x'))
    return B
def palm(x,z,h,sd=0):
    r=np.random.default_rng(sd);tr=tube(sm([(x,-.95,z),(x+.03,-.95+h*.5,z),(x-.02,-.95+h,z)],26),.035+.008*np.sin(np.arange(26)*2.1),12);top=np.array([x-.02,-.95+h,z]);L=[]
    for i in range(13):
        a=i*2*np.pi/13+r.uniform(-.2,.2);l=.42*r.uniform(.8,1.1);dv=np.array([np.cos(a),0,np.sin(a)*.8]);side=np.cross(dv,[0,1,0])
        def f(u,v,dv=dv,l=l,side=side):w=(v-.5)*.13*np.sin(np.pi*min(1,u*.93+.07))**.6*(1+.3*np.sin(u*60));return top+dv*l*u+np.array([0,.16*np.sin(u*2.4)-.24*u*u,0])+side*w-np.array([0,.25*abs(w),0])
        L.append(grid(f,22,5))
    return [(tr,'wood','wood'),(cat(*L),'green','x')]
def scene_bg():
    B=[(BX(-3,3,-1.0,-.95,-4.3,0),'floor','pave')]
    B+=building(-2.3,-1.02,-3.1,.36,[(-1.52,-.95,.12,.42),(-1.18,-.95,.10,.36),(-1.52,-.20,.075,.16),(-1.22,-.20,.075,.16)],tower=False)
    B+=building(-1.00,.02,-3.7,.12,[(-.75,-.95,.10,.36),(-.42,-.95,.10,.36),(-.10,-.95,.10,.36),(-.72,-.22,.06,.12),(-.42,-.22,.06,.12),(-.12,-.22,.06,.12)],tower=True)
    B+=building(.42,2.3,-3.3,.30,[(.68,-.95,.12,.40),(1.02,-.95,.12,.40),(1.36,-.95,.12,.40),(.68,-.22,.07,.15),(1.02,-.22,.07,.15),(1.36,-.22,.07,.15)])
    B+=palm(-.36,-3.0,1.32,3)+palm(-1.36,-2.3,1.10,5)+palm(1.40,-2.5,1.3,8)
    return B
def soil(g,S):
    """sky, cut ground and the two arches, painted in world coordinates"""
    h,w=g['v'].shape;X,Y=np.meshgrid(WX0+(np.arange(w)+.5)/S,WY1-(np.arange(h)+.5)/S);y=Y/CP;P3=np.stack([X,Y,0*X],-1);n0=vn(P3,3,4);n1=vn(P3,11,5);n2=vn(P3,42,6);v,pid,e=g['v'],g['pid'],g['e']
    k=pid==0;c=np.clip(vn(P3*np.array([.8,2.4,1]),1.7,12)+.5*vn(P3*np.array([.8,2.4,1]),4.5,13)-.10,0,1);v[k]=(.30+.52*np.clip((1.9-Y)/1.7,0,1)+.34*c)[k];pid[k]=ID['sky']
    d=y<-.95
    def put(m,p,q,ed=None):
        m=m&d;pid[m]=ID[p];v[m]=np.clip(np.broadcast_to(q,v.shape),0,.99)[m];e[m]=False
    put(d,'earth',.40+.10*n0+.08*n1+.05*n2-.05*(y+.95)*-1+.05*np.sin(y*16+3*n0))
    r=np.random.default_rng(7)                               # stones, lit from the upper left
    for i in range(190):
        cx,cy=r.uniform(WX0,WX1),r.uniform(-4.0,-1.12);a,b=r.uniform(.022,.085),r.uniform(.015,.05);t=r.uniform(-.6,.6);u=((X-cx)*np.cos(t)+(y-cy)*np.sin(t))/a;q=(-(X-cx)*np.sin(t)+(y-cy)*np.cos(t))/b;D=np.hypot(u,q)+.12*n1
        put(D<1.18,'earth',.10);put(D<1,('slab','brick','earth')[i%3],.40+.22*(-u*.6+q)*.8+.06*n2+(.12 if i%3==2 else -.08))
    u=X/.30;s=np.abs(u-np.round(u))*.30;put(y>-1.085,'slab',.62+.06*np.sin(np.floor(u+.5)*7.7)+.05*n1+.5*np.clip((y+.985)/.03,0,1)*.4-.6*(s<.008)-.3*(y<-1.065))
    for i,cx in enumerate(NX):
        w0=.30;yb=-2.62;yt=-2.02;dx=X-cx;R=np.where(y>yt,np.hypot(dx,y-yt),np.abs(dx));ins=(R<w0)&(y>yb);ring=(R<w0+.10)&(y>yb-.0)&~ins
        a=np.where(y>yt,np.arctan2(y-yt,dx)*3.4,(y-yt)/.105*np.sign(dx));j=np.abs(a-np.round(a));put((R<w0+.125)&(y>yb-.03),'brick',.08);put(ring,'brick',.50+.09*np.sin(np.round(a)*9.1)+.06*n2-.5*(j>.43)-.10*dx/w0+.14*np.exp(-((R-w0-.085)/.012)**2))
        put(ins,('day','dusk')[i],np.clip((.42+.40*(yt+.25-y)/.8+.10*vn(P3*np.array([1,3,1]),6,21)) if i==0 else (.10+.42*np.clip((yt+.1-y)/.6,0,1)),0,.99))
        if i==0:
            put(ins&(np.hypot(dx+.12,y-(yt+.06))<.055),'sky',.97)
            for a_,b_,s_,q_ in((-2.28,.05,5,.62),(-2.34,.06,8,.42)):put(ins&(y<a_+b_*np.sin(dx*s_*2+a_*9)),'green',q_+.10*n1+.06*n2)
        else:
            put(ins&(np.hypot(dx-.12,y-(yt+.08))<.050)&(np.hypot(dx-.098,y-(yt+.094))>.044),'sky',.93)
            for st in range(14):put(ins&(np.abs(dx-r.uniform(-.25,.25))<.6/S*1.2)&(np.abs(y-r.uniform(-2.2,-1.8))<.6/S*1.2),'dusk',.95)
            put(ins&(y<-2.31+.03*np.sin(dx*11)),'dusk',.16+.04*n1)
        put(ins&((R>w0-.03)&(dx<0)),'earth',.12)
    # lip under each arch
    for cx in NX:put((np.abs(X-cx)<.44)&(y<-2.62)&(y>-2.71),'slab',.66+.05*n1-.35*(y<-2.69)+.2*(y>-2.635))
    e[(np.abs(y+.95)<.7/S)]=True
    return g
def comp(a,b):
    k=b['pid']>0;o={q:a[q].copy() for q in('v','pid','e')}
    for q in o:o[q][k]=b[q][k]
    return o
if __name__=='__main__':
    w=sys.argv[1:]
    for S in(120,240):
        if 'bg' in w:
            g=soil(rend(scene_bg(),S,aon=14,aol=.5,edge=.05),S);pickle.dump({k:g[k].astype(t) for k,t in(('v',np.float32),('pid',np.uint8),('e',bool))},open(HERE+f'a/bg{S}.pkl','wb'));print('bg',S,time.time()-T0,flush=True)
        if 'fg' in w:
            a,b,c,r=tubM();p,fl=pipes();aa=np.linspace(np.pi,2*np.pi,30);fl=cat(fl,tube(np.stack([DX+.088*np.cos(aa),np.full(30,-.716),.088*np.sin(aa)],1),.020,10));g=rend([(p,'steel','x'),(fl,'brass','metal'),(foot(-.72,-1),'brass','metal'),(foot(.72,1),'brass','metal'),(tap(),'brass','metal'),(a,'enamel','enam'),(b,'red','enam'),(c,'cutf','x'),(r,'enamel','enam')],S,aon=22)
            inn=(g['pid']==ID['enamel'])&(np.abs(g['A'][...,1]-yin(g['A'][...,0],g['A'][...,2]))<.02)
            pickle.dump(dict(v=g['v'],pid=g['pid'],e=g['e'],inn=inn,wy=np.where(inn,g['A'][...,1],9).astype(np.float32)),open(HERE+f'a/fg{S}.pkl','wb'));print('fg',S,time.time()-T0,flush=True)
        if 'cl' in w:
            cw=hx('3a4668 5a6888 7a88a4 98a6bc b4c0d0 ccd6e0 e0e7ed eef2f6 f8fafc ffffff ffffff');o=[]
            for j,(ww,hh) in enumerate(((.30,.62),(.26,.50),(.30,.70))):
                B=[(BX(-ww,ww,0,hh,-.5,0),'enamel','enam'),(BX(-ww-.03,ww+.03,hh,hh+.045,-.52,.03),'teal','x'),(BX(-.075,.075,0,.22,0,.012),'dark','x'),(BX(-.10,.10,.24,.27,0,.06),'teal','x')]
                for a_ in(-1,1):
                    for y_ in ((.06,.30) if hh>.55 else (.06,)):B+=[(BX(a_*ww*.66-.055,a_*ww*.66+.055,y_+.04,y_+.16,0,.010),'day','x')]
                yc=hh-.135;B+=[(ball((0,yc,0),(.095,.095,.02)),'day','x'),(cat(BX(-.062,.062,yc-.021,yc+.021,.0,.045),BX(-.021,.021,yc-.062,yc+.062,.0,.035)),'green','x')]
                win=(-.42,.42,-.08,1.0);g=rend(B,S,win,aon=14,aol=.2);o.append({k:g[k] for k in('v','pid','e')})
            pickle.dump(dict(F=o,win=win),open(HERE+f'a/cl{S}.pkl','wb'));print('cl',S,time.time()-T0,flush=True)
        if 'wh' in w:
            win=(WH[0]-.27,WH[0]+.27,sy(WH[1],WH[2])-.27,sy(WH[1],WH[2])+.27);o=[]
            for i in range(10):
                rim,hub=wheel(i/10*np.pi/2);g=rend([(rim,'red','metal'),(hub,'brass','metal')],S,win,aon=12,aol=.12);o.append({k:g[k] for k in('v','pid','e')})
            pickle.dump(dict(F=o,win=win),open(HERE+f'a/wh{S}.pkl','wb'));print('wh',S,time.time()-T0,flush=True)
    pickle.dump((PN,np.array(PA)),open(HERE+'a/pal.pkl','wb'))
