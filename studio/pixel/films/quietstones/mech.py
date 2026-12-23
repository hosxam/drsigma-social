"""an unbranded road motorbike, a cracked shin guard, a stopwatch body, a scalpel: all ray traced"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
HERE='/home/claude/px/vid/boneclock/';T_=trimesh.Trimesh
TYR=hx('08080c 101016 1a1a22 262630 343440 464654 5c5c6c 787888 9a9aa8 c0c0ca e8e8ee')
MET=hx('1a2030 343e54 566278 7a889c 9caabc bccad6 d6e0e8 eaf0f4 f8fbfd ffffff ffffff')
PNT=hx('2a0a02 541404 862408 b83a0c dc5814 f47a22 ff9c40 ffbc6c ffd89c fff0d0 ffffff')
SEA=hx('0a0808 161214 241e22 342c32 463c44 5a4e58 74666e 948890 b8aeb4 dcd6da ffffff')
GLS=hx('3a2c10 6a5420 a08838 d0b858 ecd880 faeeb0 fffad8 ffffff ffffff ffffff ffffff')
def torus(R,r,c=(0,0,0),n=72,m=14,ax=2,bump=0,nb=0,sq=1.):
    a=np.linspace(0,2*np.pi,n,endpoint=False);b=np.linspace(0,2*np.pi,m,endpoint=False);A,B_=np.meshgrid(a,b,indexing='ij');q=r*(1+(bump*(np.sin(A*nb+np.sign(np.sin(B_))*1.0)>0)*(np.cos(B_)>.35) if nb else 0));d=R+q*np.cos(B_);P=np.stack([d*np.cos(A),d*np.sin(A),q*np.sin(B_)*sq],-1).reshape(-1,3)
    i=np.arange(n*m).reshape(n,m);p,q_,s,t=i,np.roll(i,-1,0),np.roll(np.roll(i,-1,0),-1,1),np.roll(i,-1,1);F=np.concatenate([np.stack([p.ravel(),q_.ravel(),s.ravel()],1),np.stack([p.ravel(),s.ravel(),t.ravel()],1)]);return T_(P+np.array(c),F,process=False)
def tube(P,r,n=12,cap=1):
    P=np.asarray(P,float);r=np.broadcast_to(r,(len(P),)).astype(float);t=np.gradient(P,axis=0);t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9;V=[];u=np.array([0.,0,1.]) if abs(t[0][2])<.9 else np.array([1.,0,0])
    for p,d,q in zip(P,t,r):u=u-d*(d@u);u/=np.linalg.norm(u);w=np.cross(d,u);a=np.linspace(0,2*np.pi,n,endpoint=False);V.append(p+q*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w))
    V=np.concatenate(V+[P[:1],P[-1:]]);F=[];k=len(P)
    for j in range(k-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    for i in range(n):F+=[[i,k*n,(i+1)%n],[(k-1)*n+i,(k-1)*n+(i+1)%n,k*n+1]]
    m=T_(V,np.array(F),process=False);m.fix_normals();return m
def cur(P,n=24,s=2.):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return gaussian_filter(np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1),(s,0),mode='nearest')
def ell(c,r,p=1.,n=40,m=24,rz=0.):
    a=np.linspace(0,2*np.pi,n,endpoint=False);b=np.linspace(-np.pi/2,np.pi/2,m);sg=lambda q:np.sign(q)*np.abs(q)**p;V=np.array([[r[0]*sg(np.cos(y))*sg(np.cos(x)),r[1]*sg(np.sin(y)),r[2]*sg(np.cos(y))*sg(np.sin(x))] for y in b for x in a]);z=np.radians(rz);V=V@np.array([[np.cos(z),np.sin(z),0],[-np.sin(z),np.cos(z),0],[0,0,1]])+np.array(c);F=[]
    for j in range(m-1):
        for i in range(n):q,w=j*n+i,j*n+(i+1)%n;F+=[[q,q+n,w],[w,q+n,w+n]]
    m_=T_(V,np.array(F),process=False);m_.fix_normals();return m_
cat=lambda *m:trimesh.util.concatenate(list(m))
WF_,WR=np.array([-.72,.31,0]),np.array([.70,.31,0])
def wheel(c,spin=0.,front=1,flex=0.):
    a0=np.radians(spin);tr=torus(.262,.052,n=144,m=16,bump=.10,nb=36);rim=cat(torus(.206,.013,m=10,sq=2.0),torus(.214,.006,m=8,c=(0,0,.030)),torus(.214,.006,m=8,c=(0,0,-.030)))
    sp=[]
    for i in range(10):
        a=2*np.pi*i/10;d=np.array([np.cos(a),np.sin(a),0]);e=np.array([-np.sin(a),np.cos(a),0])
        for s in(-1,1):sp.append(tube([d*.035+[0,0,s*.030],d*.12+e*.010*s+[0,0,s*.018],d*.205+[0,0,s*.006]],[.012,.009,.008],8))
    hub=cat(tube([[0,0,-.055],[0,0,.055]],.040,20),tube([[0,0,-.075],[0,0,.075]],.014,12));dk=[torus(.115,.012,c=(0,0,s*.046),m=8,sq=.25) for s in((-1,1) if front else (-1,))]+[torus(.09,.004,c=(0,0,s*.046),m=6,sq=.5) for s in(-1,1)]
    dots=[tube([np.array([.115*np.cos(q),.115*np.sin(q),.048]),np.array([.115*np.cos(q),.115*np.sin(q),.051])],.004,6) for q in np.linspace(0,2*np.pi,10,endpoint=False)]
    R=np.array([[np.cos(a0),-np.sin(a0),0],[np.sin(a0),np.cos(a0),0],[0,0,1]]);f=lambda m:T_(m.vertices@R.T+c,m.faces,process=False)
    return [(f(tr),TYR,'x','tyre'),(f(cat(rim,*sp)),PNT if 0 else MET,'smooth','rim'),(f(hub),MET,'smooth','hub'),(f(cat(*dk)),MET,'smooth','disc'),(f(cat(*dots)),TYR,'x','dot')]
def bike(spin=0.,turn=0.):
    P=[]
    P+=wheel(WR,spin,0)
    fr=wheel(WF_,spin,1)
    hd=np.array([-.44,.86,0])
    fork=[tube([WF_+[0,0,s*.085],hd+[-.03,.10,s*.085]],.021,14) for s in(-1,1)]+[tube([WF_+[-.02,0,s*.085],WF_+(hd-WF_)*.45+[0,0,s*.085]],.028,14) for s in(-1,1)]
    clamp=[ell(hd+[-.02,.0,0],(.045,.022,.115),.5),ell(hd+[-.05,.11,0],(.045,.018,.115),.5)]
    a=np.linspace(np.radians(20),np.radians(165),22);mg=[]
    for z in np.linspace(-.062,.062,9):mg.append(np.stack([.335*np.cos(a)*(1-abs(z)*.5)+WF_[0],.335*np.sin(a)*(1-abs(z)*.7)+WF_[1],np.full(22,z)],1))
    G=np.array(mg);i=np.arange(9*22).reshape(9,22);p,q,r,s=[k.ravel() for k in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];mud=T_(G.reshape(-1,3),np.concatenate([np.stack([p,q,r],1),np.stack([p,r,s],1)]),process=False)
    bar=tube(cur([(-.40,1.02,-.36),(-.43,1.05,-.22),(-.47,.99,0),(-.43,1.05,.22),(-.40,1.02,.36)],40),.013,12);gr=[tube([(-.39,1.02,s*.24),(-.375,1.015,s*.38)],.022,12) for s in(-1,1)];mir=[cat(tube([(-.42,1.05,s*.20),(-.46,1.18,s*.28)],.006,8),ell((-.46,1.20,s*.29),(.018,.040,.062),.8)) for s in(-1,1)]
    lamp=ell((-.60,.92,0),(.085,.088,.088),.9);gl=ell((-.662,.92,0),(.034,.074,.074),1.)
    front=fr+[(cat(*fork,*clamp,bar),MET,'smooth','fork'),(mud,PNT,'smooth','mud'),(cat(*gr,*mir),SEA,'smooth','grip'),(lamp,TYR,'smooth','lamp'),(gl,GLS,'smooth','glass')]
    th=np.radians(turn);R=np.array([[np.cos(th),0,np.sin(th)],[0,1,0],[-np.sin(th),0,np.cos(th)]]);P+=[(T_((m.vertices-hd)@R.T+hd,m.faces,process=False),p,s,n) for m,p,s,n in front]
    tank=ell((-.14,.82,0),(.27,.125,.135),.78,rz=-8);tail=ell((.62,.86,0),(.20,.045,.075),.7,rz=14);side=ell((.27,.68,0),(.16,.075,.105),.7,rz=-14);P.append((cat(tank,tail,side),PNT,'smooth','body'))
    P.append((cat(ell((-.14,.84,0),(.20,.03,.139),.8,rz=-8)),GAU_,'smooth','stripe'))
    P.append((cat(ell((.24,.83,0),(.25,.045,.12),.65,rz=4),ell((.50,.885,0),(.13,.040,.10),.7,rz=10)),SEA,'smooth','seat'))
    fr_=[tube(cur(q),.020,12) for z in(-.11,.11) for q in([(-.42,.84,z*.4),(-.10,.70,z),(.28,.62,z),(.34,.40,z)],[(-.42,.80,z*.4),(-.30,.42,z),(-.10,.27,z),(.34,.30,z)],[(.30,.40,z),(.50,.36,z),(.70,.31,z*.9)],[(.28,.62,z),(.62,.82,z*.6)])];P.append((cat(*fr_),TYR,'smooth','frame'))
    fins=[ell((-.10+.012*i,.47+.024*i,0),(.105,.0075,.135),.45,rz=-14) for i in range(7)];P.append((cat(ell((.06,.36,0),(.20,.10,.15),.55),ell((-.07,.53,0),(.075,.10,.11),.5,rz=-14),*fins,*[tube([(x,y,.0),(x,y,s*.172)],r,22) for s in(-1,1) for x,y,r in((.12,.36,.075),(-.03,.35,.058))]),MET,'smooth','eng'))
    P.append((cat(tube(cur([(-.16,.52,.09),(-.28,.44,.10),(-.24,.25,.12),(.05,.19,.15),(.34,.24,.17)],36),.022,14),tube(cur([(.34,.24,.17),(.44,.27,.175),(.86,.40,.18)],16),np.r_[.026,.034,np.full(13,.046),.040],16)),MET,'smooth','pipe'))
    P.append((cat(*[tube(cur([(.62,.40,s*.13),(.50,.72,s*.13)]),.026,12) for s in(-1,1)],*[tube([(.10,.24,s*.12),(.10,.24,s*.27)],.014,10) for s in(-1,1)]),SEA,'smooth','shock'));P.append((ell((.83,.87,0),(.022,.03,.05),.7),hx('30040c 580a16 841222 ae1c2e d03040 e84c54 f4706c fc9a8c ffc4b4 ffe6dc ffffff'),'smooth','tail'))
    return P
GAU_=hx('3a3a44 5a5a66 7c7c88 a0a0aa c0c0c6 dadade eaeaea f6f4ee fffdf6 ffffff ffffff')
def rx(d,ax=0):
    a=np.radians(d);c,s=np.cos(a),np.sin(a);return [np.array([[1,0,0],[0,c,-s],[0,s,c]]),np.array([[c,0,s],[0,1,0],[-s,0,c]]),np.array([[c,-s,0],[s,c,0],[0,0,1]])][ax]
def shot(P,M=None,t=(0,0,0),**cam):
    for i,(m,p,s,n) in enumerate(P):O._C[f'b{i}']=[(n,T_(m.vertices@M.T+np.array(t),m.faces,process=False) if M is not None else m)]
    kk=dict(w=300,h=300,ext=1.9,cen=(0,.6,0),yaw=0,pitch=12,aon=10,aol=.12,edge=.006);kk.update(cam);d=sprite([(f'b{i}','.',p,s) for i,(m,p,s,n) in enumerate(P)],**kk);d['nm']=np.array(d['names']+['bg'])[d['pid']];return d
def guard(piece=None):
    """hard shin guard: ribbed shell, padding behind, two buckles. piece -1/1 = halves of a jagged crack"""
    n,m=44,70;u=np.linspace(-1,1,n);v=np.linspace(-1,1,m);U,V=np.meshgrid(u,v,indexing='ij');w=.42+.10*V-.05*V**2;w=w*np.sqrt(np.clip(1-np.abs(V)**9,0,1)*.86+.14);a=U*1.15;X=w*np.sin(a);Z=.55*w*np.cos(a)*1.25-.1;Y=V*.95+.06*np.cos(U*2)*np.sign(V)*(np.abs(V)>.8)
    Z=Z+.045*(np.abs(U)<.20)+.028*(np.abs(np.abs(U)-.56)<.10)+.03*np.maximum(0,np.sin(V*17))*(np.abs(U)>.70)*0+.035*(np.abs(V-.62)<.07)+.035*(np.abs(V+.55)<.05);P=np.stack([X,Y,Z],-1);Q=P.copy();Q[...,2]-=.07;Q[...,0]*=.93
    i=np.arange(n*m).reshape(n,m);jag=.06*np.sign(np.sin(U*21))*np.abs(np.sin(U*10.5+.6))+.16*U+.03*np.sin(U*40);k=np.ones((n-1,m-1),bool) if piece is None else ((V-jag)[:-1,:-1]*piece>0)
    p,q,r,s=[t[k] for t in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];F=np.concatenate([np.stack([p,q,r],1),np.stack([p,r,s],1)]);A=T_(P.reshape(-1,3),F,process=False);B=T_(Q.reshape(-1,3),F[:,::-1],process=False)
    # edge walls
    e=np.sort(np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1);z,c=np.unique(e,axis=0,return_counts=True);b=z[c==1];N=n*m;W=T_(np.concatenate([P.reshape(-1,3),Q.reshape(-1,3)]),np.concatenate([np.stack([b[:,0],b[:,1],b[:,1]+N],1),np.stack([b[:,0],b[:,1]+N,b[:,0]+N],1)]),process=False)
    bk=[(tube([(sx*.40,y,.02),(sx*.62,y,-.16)],.045,10),SEA,'x','strap') for y in((.62,) if piece==1 else (-.5,) if piece==-1 else (.62,-.5)) for sx in(-1,1)]
    return [(A,GD,'cartilage','shell'),(cat(W,B),SEA,'x','pad')]+bk
GD=hx('0a1a20 12303a 1c4a56 2a6874 3c8894 56a8b0 7cc4c6 a6dcd8 ccf0e8 ecfdf6 ffffff')
def lathe(prof,n=72):
    V=[];F=[]
    for r,y in prof:V+=[(r*np.cos(a),r*np.sin(a),y) for a in np.linspace(0,2*np.pi,n,endpoint=False)]
    for j in range(len(prof)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[(a,a+n,b),(b,a+n,b+n)]
    m=T_(np.array(V),np.array(F),process=False);m.fix_normals();return m
def watch():
    R=1.;c=lathe([(0,-.25),(R*.9,-.25),(R,-.15),(R,.10),(R*.985,.16),(R*.93,.20),(R*.87,.18),(R*.855,.08),(R*.855,.05)]);di=lathe([(0,.05),(R*.86,.05)]);T=lambda ang,r0,r1,w:tube([(r0*np.sin(ang),r0*np.cos(ang),0),((r0+r1)/2*np.sin(ang),(r0+r1)/2*np.cos(ang),0),(r1*np.sin(ang),r1*np.cos(ang),0)],w,20)
    knurl=[tube([(.17*np.cos(q),1.14,.17*np.sin(q)),(.17*np.cos(q),1.32,.17*np.sin(q))],.022,6) for q in np.linspace(0,2*np.pi,18,endpoint=False)]
    return [(c,MET,'cartilage','case'),(di,GAU_,'x','dial'),(cat(T(0,.96,1.16,.10),torus(.20,.035,c=(0,1.42,0),n=40,m=10)),MET,'cartilage','stem'),(cat(T(0,1.12,1.34,.17),*knurl),PNT,'smooth','crown'),(cat(T(np.radians(38),.96,1.13,.075),T(np.radians(38),1.10,1.20,.11),T(np.radians(-38),.96,1.13,.075),T(np.radians(-38),1.10,1.20,.11)),MET,'smooth','btn')]
def scalpel():
    """pointing down-left: handle with grip lines, slot, curved blade"""
    n=60;y=np.linspace(0,2.3,n);w=np.interp(y,[0,.12,.35,.7,1.6,2.2,2.3],[.075,.10,.085,.10,.115,.105,.07]);V=[];k=16;a=np.linspace(0,2*np.pi,k,endpoint=False);sg=lambda q,p:np.sign(q)*np.abs(q)**p
    for yy,ww in zip(y,w):g=1+(.05*np.sign(np.sin(yy*95)) if .35<yy<.85 else 0);V.append(np.stack([ww*sg(np.cos(a),.6),np.full(k,yy),.042*g*sg(np.sin(a),.6)],1))
    V=np.concatenate(V);F=[]
    for j in range(n-1):
        for i in range(k):p,q=j*k+i,j*k+(i+1)%k;F+=[[p,q,p+k],[q,q+k,p+k]]
    H_=T_(V,np.array(F),process=False);H_.fix_normals()
    yy=np.linspace(-.72,.10,40);u=(yy+.72)/.82;left=-.10*np.sqrt(np.clip(u*3.2,0,1))*np.where(u>.75,np.interp(u,[.75,1],[1,.62]),1)-.0;right=np.interp(u,[0,1],[-.02,.075]);cz=.012
    A=np.stack([left,yy,np.zeros(40)],1);M_=np.stack([left*.55+right*.45,yy,np.full(40,cz)],1);R=np.stack([right,yy,np.full(40,cz)],1);G=np.array([A,M_,R]);i=np.arange(120).reshape(3,40);p,q,r,s=[t.ravel() for t in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];B=T_(G.reshape(-1,3),np.concatenate([np.stack([p,q,r],1),np.stack([p,r,s],1)]),process=False);B2=T_(B.vertices*[1,1,-1],B.faces[:,::-1],process=False)
    return [(H_,MET,'cartilage','handle'),(cat(B,B2),MET,'smooth','blade')]
