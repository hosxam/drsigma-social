"""kettle, twin bell clock, buttons: turned on a lathe, ray traced"""
from handrig import *
from hands import nrm
OUTD='/home/claude/px/vid/kettleclock/'
ENM=hx('04221e 0a3c36 125a50 1c7a6c 2e9a88 50b6a2 7cccba aae0d2 d4f2ea ffffff');WD=hx('200c06 42200e 6a3818 8e5426 b07438 cc944e e2b470 f2d29c fcecd0');ST_=hx('14161e 2c303c 484e5c 6a7282 8e98a8 b2bcc8 d2dae2 eaf0f4 ffffff');BR=hx('2a1606 543010 82501a ae7626 d29c38 eac05a f8dc8a fff2c4 ffffff');CRM=hx('6a5a50 988676 bcac98 d8cab6 ece0ce f6eee0 fcf8f0 ffffff');BT=hx('2a1a10 54381e 805a32 a87e4c c8a06c dfbe8e efd8b2 faeed6 ffffff');RDC=hx('300a10 5a1620 8a2630 b43c40 d25a54 e67e6e f4a892 fcd4c0 ffffff')
def lathe(p,n=72,k=3):
    p=np.array(p,float)
    for _ in range(k):q=[p[0]];[q.extend([a*.75+b*.25,a*.25+b*.75]) for a,b in zip(p,p[1:])];q.append(p[-1]);p=np.array(q)
    m=trimesh.creation.revolve(p,sections=n);v=m.vertices[:,[0,2,1]].copy();return trimesh.Trimesh(v,m.faces[:,::-1],process=True)      # axis = y
def tube(pts,r,n=14,k=3):
    p=np.array(pts,float);r=np.array(r if hasattr(r,'__len__') else [r]*len(p),float)
    for _ in range(k):q=[p[0]];s=[r[0]];[(q.extend([a*.75+b*.25,a*.25+b*.75]),s.extend([c*.75+d*.25,c*.25+d*.75])) for a,b,c,d in zip(p,p[1:],r,r[1:])];q.append(p[-1]);s.append(r[-1]);p=np.array(q);r=np.array(s)
    V=[];F=[];N0=np.array([.0,.0,1.])
    for i in range(len(p)):
        t=nrm(p[min(i+1,len(p)-1)]-p[max(i-1,0)]);a=nrm(np.cross(t,N0));b=np.cross(t,a)
        for j in range(n):an=j/n*2*np.pi;V.append(p[i]+r[i]*(np.cos(an)*a+np.sin(an)*b))
    for i in range(len(p)-1):
        for j in range(n):a=i*n+j;b=i*n+(j+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    for i,s in((0,0),(len(p)-1,1)):
        c=len(V);V.append(p[i]);F+=[[c,i*n+(j+s)%n,i*n+(j+1-s)%n] for j in range(n)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);trimesh.repair.fix_normals(m);return m
ball=lambda c,r:trimesh.Trimesh(trimesh.creation.icosphere(3).vertices*np.array(r)+np.array(c),trimesh.creation.icosphere(3).faces,process=False)
def T3(m,R=np.eye(3),t=(0,0,0)):return trimesh.Trimesh(m.vertices@R.T+np.array(t),m.faces,process=False)
rx=lambda a:rot(np.array([1.,0,0]),np.radians(a));ry=lambda a:rot(np.array([0,1.,0]),np.radians(a));rz=lambda a:rot(np.array([0,0,1.]),np.radians(a))
def rend(parts,R,c,ext,w,h,aon=20,aol=.5,edge=.05):
    V=[];F=[];Mt=[];o=0
    for i,(m,p,g) in enumerate(parts):V.append(m.vertices);F.append(m.faces+o);Mt.append(np.full(len(m.faces),i));o+=len(m.vertices)
    IR,t,N,P=cast(trimesh.Trimesh(np.concatenate(V),np.concatenate(F),process=False),R,np.array(c,float),ext,w,h);M=t>=0;mt=np.where(M,np.concatenate(Mt)[t],-1);A=ao(IR,t,N,P,aol,aon,1);X=P@R+np.array(c)
    L=nrm(np.array([-.48,.60,.64]));Hh=nrm(L+[0,0,1]);bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];rim=np.clip(1-N[...,2],0,1)**2.2*np.clip(N@np.array([.85,-.1,-.2])+.25,0,1);im=np.zeros((h,w,3));d=.07+.60*np.clip(N@L,0,1)*(.3+.7*A)+.13*A+.18*rim;sp=np.clip(N@Hh,0,1)
    for i,(m,p,g) in enumerate(parts):
        k=mt==i;v=d+g*sp**60+.18*g*sp**10+.10*g*np.sin(np.clip(N[...,1],-1,1)*7)*(g>.4);im[k]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*.7),0,len(p)-1).astype(int)][k]
    z=np.where(M,P[...,2],-9);e=M&~(cv2.erode(M.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8),borderValue=0)>0)
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):e|=M&(np.roll(z,(dy,dx),(0,1))-z>edge)
    im[e]=(20,8,18);return im.astype(np.uint8),M,X,mt
def kettle(open_=False):
    b=lathe([(0,-.70),(.74,-.70),(.84,-.62),(.92,-.30),(.84,.12),(.60,.40),(.40,.47),(.40,.53),(.34,.53)] if not open_ else [(0,-.70),(.74,-.70),(.84,-.62),(.92,-.30),(.84,.12),(.60,.40),(.40,.47),(.40,.55),(.34,.55),(.34,.30),(0,.30)]);band=lathe([(.855,-.62),(.865,-.60),(.875,-.57),(.865,-.55)],k=1)
    P=[(b,ENM,.55),(tube([(.62,-.25,0),(.95,-.12,0),(1.05,.22,0),(1.22,.40,0)],[.24,.18,.105,.085]),ENM,.5),(tube([(-.60,.30,0),(-.74,.62,0),(-.62,1.06,0),(-.44,1.16,0)],.035),ST_,.5),(tube([(.60,.30,0),(.74,.62,0),(.62,1.06,0),(.44,1.16,0)],.035),ST_,.5),(tube([(-.46,1.13,0),(-.2,1.20,0),(.2,1.20,0),(.46,1.13,0)],[.075,.095,.095,.075]),WD,.15)]
    if not open_:P+=[(lathe([(0,.66),(.10,.65),(.32,.58),(.385,.53),(.36,.50)]),ENM,.55),(ball((0,.74,0),(.10,.09,.10)),WD,.2)]
    im,m,X,mt=rend(P,nview_(0,14),(.14,.20,0),2.35,300,300);
    k=m&(mt==0)&(np.abs(X[...,1]+.44)<.028);im[k]=np.clip(im[k]*.35+np.array([250,240,214])*.62,0,255)
    k=m&(mt==0)&(np.abs(X[...,1]+.53)<.010);im[k]=np.clip(im[k]*.35+np.array([250,240,214])*.62,0,255);return im,m
def nview_(yaw,p):y,p=np.radians([yaw,p]);return np.array([[1,0,0],[0,np.cos(p),-np.sin(p)],[0,np.sin(p),np.cos(p)]])@np.array([[np.cos(y),0,np.sin(y)],[0,1,0],[-np.sin(y),0,np.cos(y)]])
def clock(sc=58.):
    f=rx(90);body=T3(lathe([(0,-.18),(.56,-.18),(.64,-.10),(.64,.12),(.60,.17),(.545,.17),(.535,.12)]),f);dial=T3(lathe([(0,.115),(.55,.115)],k=0),f);P=[(body,RDC,.5),(dial,CRM,.02)]
    for s in(-1,1):Q=rz(-s*32);P+=[(T3(lathe([(.27,.0),(.27,.04),(.20,.16),(0,.20)]),Q,(s*.36,.60,0)),BR,.7),(T3(lathe([(.27,.04),(.28,.02),(.27,.0),(0,.0)],k=1),Q,(s*.36,.60,0)),BR,.4),(tube([(s*.30,.50,0),(s*.44,.76,0)],.035),ST_,.5),(tube([(s*.36,-.48,0),(s*.52,-.74,0)],[.06,.045]),ST_,.5),(ball((s*.52,-.75,0),(.06,.05,.06)),ST_,.4)]
    P+=[(tube([(0,.6,0),(0,.86,0)],.03),ST_,.4),(ball((0,.88,0),(.11,.05,.05)),ST_,.5),(tube([(-.25,.80,-.15),(-.12,1.06,-.15),(.12,1.06,-.15),(.25,.80,-.15)],.028),ST_,.4)]
    s=sc;h=int(122*s/58);w=int(104*s/58);im,m,X,mt=rend(P,nview_(0,0),(0,.14,0),h/s,w,h);cx,cy=w/2,h/2+.14*s
    for i in range(60):
        a=i/60*6.283;r=.47*s;x,y=cx+r*np.sin(a),cy-r*np.cos(a)
        if i%5==0:cv2.line(im,(int(round(x)),int(round(y))),(int(round(cx+.41*s*np.sin(a))),int(round(cy-.41*s*np.cos(a)))),(60,30,34),2 if i%15==0 else 1)
    return im.astype(np.uint8),m,(cx,cy)
def button(yaw,pit):
    b=T3(lathe([(0,.02),(.52,.02),(.60,.08),(.72,.12),(.80,.06),(.80,-.04),(.72,-.09),(0,-.09)]),rx(90));R=nview_(yaw,pit);im,m,X,mt=rend([(b,BT,.4)],R,(0,0,0),1.8,64,64,edge=.12)
    for sx in(-.19,.19):
        for sy in(-.19,.19):r=np.hypot(X[...,0]-sx,X[...,1]-sy);k=m&(X[...,2]>-.02)&(r<.10);im[k]=(46,24,16);k=m&(X[...,2]>-.02)&(r>=.10)&(r<.125);im[k]=np.clip(im[k]*.7,0,255)
    for sy in(-.19,.19):k=m&(X[...,2]>-.02)&(np.abs(X[...,1]-sy)<.045)&(np.abs(X[...,0])<.20);im[k]=(250,244,232)
    return im.astype(np.uint8),m
if __name__=='__main__':
    o=dict(kettle=kettle(),kettleo=kettle(True),clock=clock(),clocks=clock(41.),b0=button(8,8),b1=button(48,14),b2=button(74,6));pickle.dump(o,open(OUTD+'a/prop.pkl','wb'));I=[]
    for q in o.values():a=np.full((300,q[1].shape[1],3),70,np.uint8);a[:q[1].shape[0]][q[1]]=q[0][q[1]];I.append(a)
    cv2.imwrite(OUTD+'t/prop.png',cv2.resize(np.concatenate(I,1),None,fx=1.5,fy=1.5,interpolation=0)[...,::-1])
