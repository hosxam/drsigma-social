"""tension: body geometry (real HRA meshes + a rib cage fitted round the lungs) and the deformations"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ,hrt
from organ import *
from scipy.spatial import ConvexHull,cKDTree
D_='/home/claude/px/vid/halfsentence/a/'
SEG='(?i)(bronchopulmonary|lingul.*segment)'
LG=[(n,np.asarray(m.vertices,float),np.asarray(m.faces)) for n,m in organ._load('lung') if re.search('(?i)segment',n)]
LV=np.concatenate([v for _,v,_ in LG])
HILR=np.array([-.030,.512,-.008])
_YS=np.arange(.40,.615,.012);_TH=np.linspace(0,np.pi,49);AXZ=-.008
def _table():
    T=[]
    for y in _YS:
        p=LV[np.abs(LV[:,1]-y)<.014];x=np.abs(p[:,0]);z=p[:,2]-AXZ
        d=np.stack([np.sin(_TH),-np.cos(_TH)],1);  # th 0 = back
        q=np.concatenate([np.stack([x,z],1),np.stack([-x,z],1)]);h=q[ConvexHull(q).vertices];T.append((h@d.T).max(0))
    return gaussian_filter(np.array(T),(1.6,1.6),mode='nearest')
_T=_table()
def cage(th,y,off=.009):
    """point on the inner chest wall; th 0 back .. pi front, right side is x<0 (handled by caller). support function -> envelope point"""
    from scipy.ndimage import map_coordinates
    th=np.atleast_1d(np.asarray(th,float));y=np.asarray(y,float)*np.ones_like(th)
    iy=np.clip((np.asarray(y)-_YS[0])/.012,0,len(_YS)-1);f=lambda t:map_coordinates(_T,[iy,np.clip(np.abs(t),0,np.pi)/np.pi*48],order=1,mode='nearest')
    e=.06;h=f(th);g=(f(th+e)-f(np.maximum(th-e,0)))/(2*e);x=np.sin(th)*h+np.cos(th)*g;z=-np.cos(th)*h+np.sin(th)*g
    return np.stack([x+off*np.sin(th),np.asarray(y)*np.ones_like(x),z-off*np.cos(th)+AXZ],-1)
def tube(P,ra,rb,n=10):
    """elliptic tube along P: rb along body y, ra perpendicular"""
    P=np.asarray(P,float);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;up=np.array([0,1.,0]);U=up-(T@up)[:,None]*T;U/=np.linalg.norm(U,axis=1,keepdims=True)+1e-9;S=np.cross(T,U);a=np.linspace(0,2*np.pi,n,endpoint=False)
    ra=np.broadcast_to(ra,len(P));rb=np.broadcast_to(rb,len(P));V=(P[:,None]+S[:,None]*(np.cos(a)[None,:,None]*ra[:,None,None])+U[:,None]*(np.sin(a)[None,:,None]*rb[:,None,None])).reshape(-1,3);F=[]
    for i in range(len(P)-1):
        for j in range(n):k=(j+1)%n;F+=[(i*n+j,i*n+k,i*n+n+j),(i*n+k,i*n+n+k,i*n+n+j)]
    c0,c1=len(V),len(V)+1;V=np.concatenate([V,P[:1],P[-1:]]);
    for j in range(n):k=(j+1)%n;F+=[(c0,k,j),(c1,(len(P)-1)*n+j,(len(P)-1)*n+k)]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
YP=.625-np.cumsum(np.r_[0,np.linspace(.0205,.0250,11)])      # T1..T12 heights
DR=np.array([.030,.056,.074,.086,.096,.104,.108,.108,.102,.090,.05,.03])
YST=[.557,.540,.518,.498,.479,.464,.452]
def ribc(i,n=60):
    """centre line of right rib i (1-based), th 0..pi, returns pts (x<0) and th"""
    end=[.93,.93,.90,.87,.84,.81,.78,.74,.70,.66,.50,.38][i-1]*np.pi;th=np.linspace(.10,end,n);u=th/(np.pi*.80);y=YP[i-1]+.004-DR[i-1]*np.clip(u,0,1.1)**1.15;P=cage(th,y,.011 if i>1 else .004);P[:,0]*=-1
    zb=cage(np.array([0.]),min(max(YP[i-1],.40),.61),0)[0,2];h=np.array([(-.018,YP[i-1]+.006,zb+.012),(-.034,YP[i-1]+.004,zb-.004)]);j=np.linspace(0,1,7)[:,None];a=(1-j)**2*h[0]+2*j*(1-j)*h[1]+j**2*P[0]
    return np.concatenate([a[:-1],P]),np.concatenate([np.linspace(.0,.09,6),th])
def cages(front=True):
    """parts: list of (name,mesh)"""
    o=[]
    for i in range(1,13):
        P,th=ribc(i);w=np.interp(np.linspace(0,1,len(P)),[0,.1,.9,1],[.0042,.0062,.0066,.0056])
        for s,nm in((1,'R'),(-1,'L')):
            Q=P*np.array([s,1,1]);k=th<1.62
            o.append((f'ribback{nm}{i}',tube(Q[k],.0034,w[k])));k=th>1.50;
            if k.sum()>3:o.append((f'ribfront{nm}{i}',tube(Q[k],.0034,w[k])))
            if i<=7:
                e=Q[-1];st=np.array([-.016*s,YST[i-1],cage(np.array([np.pi]),YST[i-1],.012)[0,2]]);mid=(e+st)/2+np.array([0,-.006 if i>4 else 0,.003]);t=np.linspace(0,1,14)[:,None];C=(1-t)**2*e+2*t*(1-t)*mid+t**2*st;o.append((f'cartfront{nm}{i}',tube(C,.0036,.0058)))
            elif i<=10:
                e=Q[-1];st=np.array([-(.030+.018*(i-8))*s,YST[6]-.012-.016*(i-8),cage(np.array([2.75]),.42,.012)[0,2]-.004*(i-8)]);t=np.linspace(0,1,12)[:,None];mid=(e+st)/2+np.array([0,-.008,.002]);C=(1-t)**2*e+2*t*(1-t)*mid+t**2*st;o.append((f'cartfront{nm}{i}',tube(C,.0034,.005)))
    ys=np.linspace(.574,.430,18);zz=cage(np.full(18,np.pi),ys,.013)[:,2];S=np.stack([0*ys,ys,zz],1);w=np.interp(ys,[.43,.446,.49,.546,.556,.575],[.004,.012,.015,.012,.022,.026]);m=tube(S[:, [0,1,2]],.0045,.001)
    # sternum: flat box strip
    V=[];
    for (x,y,z),a in zip(S,w):V+=[(-a,y,z-.004),(a,y,z-.004),(a,y,z+.004),(0,y,z+.006),(-a,y,z+.004)]
    F=[]
    for i in range(17):
        for j in range(5):k=(j+1)%5;F+=[(i*5+j,i*5+k,i*5+5+j),(i*5+k,i*5+5+k,i*5+5+j)]
    m=trimesh.Trimesh(np.array(V),np.array(F),process=False);m.fix_normals();o.append(('sternfront',m))
    for i in range(-5,17):                                        # spine
        y=.625-.0215*i if i<0 else np.interp(i,range(12),YP) if i<12 else YP[-1]-.028*(i-11);r=.0145+.0006*max(0,i) if i>=0 else .0098;c=np.array([0,y,cage(np.array([0.]),min(max(y,.40),.61),0)[0,2]+(.020 if i>=0 else .030)]);
        m=trimesh.creation.cylinder(radius=1,height=1,sections=20);v=np.asarray(m.vertices);v=np.stack([v[:,0]*r*1.25,v[:,2]*.0165,v[:,1]*r],1);b=trimesh.Trimesh(v+c,m.faces,process=False);b.fix_normals();o.append((f'vert{i}',b))
        for s in(1,-1):o.append((f'verttp{i}',tube(np.array([c+[s*.010,.001,-.012],c+[s*.022,.003,-.018],c+[s*.033,.004,-.020]]),.004,.0048)))
        o.append((f'disc{i}',trimesh.Trimesh(np.stack([v[:,0]*.94,v[:,1]*.45,v[:,2]*.94],1)+c-[0,.0112,0],m.faces,process=False)))
    for s in(1,-1):                                               # clavicles
        P=np.array([(s*.020,.574,.068),(s*.055,.586,.072),(s*.100,.602,.050),(s*.150,.606,.012)]);t=np.linspace(0,1,24);B=sum(np.array([1,3,3,1])[k]*((1-t)**(3-k)*t**k)[:,None]*P[k] for k in range(4));o.append((f'clavfront{s}',tube(B,.0062,.0066)))
    return o
def reg(name,parts):organ._C[name]=parts
reg('cage',cages())
sm=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
SH=.036
def shift(v,s,kind):
    """push the middle of the chest to the patient's left (x+) by s"""
    v=v.copy();x,y=v[:,0],v[:,1]
    if kind=='air':w=1-sm(y,.545,.665)
    elif kind=='heart':w=(1-sm(y,.552,.612))*sm(y,.385,.445)
    elif kind=='lung':w=np.clip((.122-x)/.075,0,1)
    v[:,0]+=SH*s*w;return v
def rlung(v,k,b=0.):
    """right lung falls in towards its root; b = breath in"""
    d=v-HILR;q=.56*k;w=1-q*(1-.10*np.sin(v[:,1]*95+v[:,2]*40));d=d*w[:,None]*np.array([1+.03*b,1+.045*b,1+.04*b]);return HILR+d
def llung(v,s,b=0.):
    d=v-np.array([.035,.52,-.01]);d=d*np.array([1+.03*b,1+.045*b,1+.04*b]);return shift(d+np.array([.035,.52,-.01]),s,'lung')

def cagebr(v,b):
    """ribs swing out and up as he breathes in"""
    v=v.copy();lat=np.clip(np.abs(v[:,0])/.12,0,1);fr=np.clip((v[:,2]+.03)/.1,0,1);v[:,0]*=1+.030*b*lat;v[:,1]+=.005*b*np.maximum(lat*.6,fr);v[:,2]+=.006*b*fr;return v
def skinbr(v,b):
    v=v.copy();y=v[:,1];ar=np.clip(np.abs(v[:,0])/.2,0,1);w=(1-sm(y,.60,.70))*sm(y,.20,.42);v[:,0]*=1+.022*b*w;v[:,2]+=.007*b*w*(v[:,2]>-.02);v[:,1]+=.010*b*(1-sm(y,.615,.69))*sm(y,.42,.60);return v
def ring():
    a=cage(np.linspace(.0,np.pi,200),np.full(200,.43),.002);a=a[(a[:,0]>.03)];a=np.concatenate([[[0,.43,a[0,2]+.012]],a,[[0,.43,a[-1,2]]]]);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(a,axis=0),axis=1))];u=np.linspace(0,d[-1],37);h=np.stack([np.interp(u,d,a[:,i]) for i in range(3)],1);l=h*np.array([-1,1,1]);return np.concatenate([l[::-1],h[1:]])
def diaph(flatR=0.,b=0.):
    """dome of muscle, seen from the front; flatR pushes the right half down"""
    th=np.linspace(-np.pi,np.pi,73);r=np.linspace(0,1,17);V=[];cz=ring()
    for q in r:
        x=cz[:,0]*q*.99;z=(cz[:,2]+.01)*q*.99-.01;side=np.clip(-x/.05,-1,1);H=.071+.006*side-.030*np.exp(-(x/.022)**2)*.5-.010*b;H=H-np.clip(side,0,1)*.066*flatR
        yb=.372+.045*np.clip(z/.08,-.6,1.)-.012*(np.abs(x)/.12)**2;V.append(np.stack([x,yb+H*(1-q**2.4),z],1))
    V=np.concatenate(V);n=73;F=[]
    for i in range(16):
        for j in range(n-1):F+=[(i*n+j,i*n+n+j,i*n+j+1),(i*n+j+1,i*n+n+j,i*n+n+j+1)]
    m=trimesh.Trimesh(V,np.array(F),process=False);
    if m.vertex_normals[5*n+20][1]<0:m.invert()
    return [('dia',m)]
MUS=hx('1a060c 340c14 54141c 742026 94302e b0443a c85e4c dc7e64 eca286 f8cab0 ffeadc')
CC=dict(w=300,h=520,ext=.56,cen=(0,.505,0),yaw=0,pitch=0)
CP=dict(w=300,h=520,ext=.70,cen=(0,.585,0),yaw=0,pitch=0)
# ---- heart: HRA heart + great vessels, empties and is shoved as q goes 0..1
_cap={}
_cast=hrt.cast
def _c(*a):
    r=_cast(*a);_cap['z']=np.where(r[1]>=0,r[3][...,2],-9);return r
hrt.cast=_c
def pinch(V,q,win):
    """squeeze the big veins (mat 4) round their own axis inside height window(s)"""
    ids=np.unique(hrt.F0[hrt.M0==4]);P=hrt.V0[ids];V=V.copy()
    for y0,hw in win:
        y=P[:,1];k=np.abs(y-y0)<hw*2.2;I=ids[k];yy=y[k];x0=hrt.V0[I];
        if not len(I):continue
        A=np.stack([np.ones(len(I)),yy-y0],1);c,_,_,_=np.linalg.lstsq(A,x0[:,[0,2]],rcond=None);ax=A@c;g=np.exp(-((yy-y0)/hw)**2)*q
        d=x0[:,[0,2]]-ax;D=V[I]-x0;V[I,0]=ax[:,0]+d[:,0]*(1-.86*g)+D[:,0];V[I,2]=ax[:,1]+d[:,1]*(1-.55*g)+D[:,2]
    return V
_CH=np.unique(hrt.F0[(hrt.M0==1)|(hrt.M0==2)]);_OT=np.unique(hrt.F0[(hrt.M0>=3)&(hrt.M0<=6)]);_cd,_ci=cKDTree(hrt.V0[_CH]).query(hrt.V0[_OT])
def empty(V,q):
    """less filling: the chambers fall in round the long axis, vessel roots go with them"""
    M_=hrt.M0;ids=np.unique(hrt.F0[(M_==1)|(M_==2)|(M_==7)|(M_==8)]);x=V[ids]-hrt.BASE;a=x@hrt.AX;rad=x-a[:,None]*hrt.AX;w=sm(a/hrt.AL,-.45,.25);U=V.copy();U[ids]-=rad*(w*.27*q)[:,None];U[ids]-=hrt.AX*(hrt.AL*.12*q*sm(a/hrt.AL,.2,1.))[:,None]
    d=(U-V)[_CH][_ci];U[_OT]+=d*np.exp(-(_cd/.013)**2)[:,None];return U
def heartim(ph,q,cam,s=None,pin=None,aon=8):
    s=q if s is None else s;V=hrt.deform(ph*1.);V=empty(V,q);V=pinch(V,q if pin is None else pin,((.537,.015),(.424,.013)));V=shift(V,s,'heart');im,m=hrt.paint(V,w=cam['w'],h=cam['h'],ext=cam['ext'],cen=cam['cen'],yaw=cam['yaw'],pitch=cam['pitch'],aon=aon,pal_shift=.0);return im,m,_cap['z'].astype(np.float16)
def pk(d):return d['im'],d['m'],np.where(d['m'],d['P'][...,2],-9).astype(np.float16)

SK=np.asarray(organ._load('skinm')[0][1].vertices)
def armw(side=-1):
    """harmonic arm weight over the skin mesh: 1 on the arm, 0 on the trunk, smooth across shoulder and armpit"""
    f=D_+'armw.npy'
    if os.path.exists(f):return np.load(f)
    import scipy.sparse as sp;from scipy.sparse.linalg import spsolve
    m=organ._load('skinm')[0][1];_,inv=np.unique(np.round(SK,6),axis=0,return_inverse=True);inv=inv.ravel();n=inv.max()+1;P=np.zeros((n,3));P[inv]=SK;E=np.sort(inv[m.edges_unique],1);E=np.unique(E[E[:,0]!=E[:,1]],axis=0)
    lat=side*P[:,0];y=P[:,1];g=.185+np.clip(.38-y,0,1)*.31;A=((y<.36)&(lat>g)&(y>-.15))|((y<.50)&(lat>.215)&(y>-.15));B=(lat<.135)|((y<.37)&(lat<g))|(y<-.15);w=A.astype(float);U=~(A|B)
    W_=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr();L=sp.diags(np.asarray(W_.sum(1)).ravel()+1e-9)-W_;i=np.flatnonzero(U);k=np.flatnonzero(~U);w[i]=spsolve(L[i][:,i].tocsc(),-(L[i][:,k]@w[k]));w=w[inv];np.save(f,w);return w
def arm(v,deg,side=-1):
    """lift the arm sideways about the shoulder"""
    J=np.array([.160*side,.575,-.02]);p=v-J;a=np.radians(deg)*sm(armw(side),.05,.95)*side;c,s_=np.cos(a),np.sin(a);q=p.copy();q[:,0]=c*p[:,0]-s_*p[:,1];q[:,1]=s_*p[:,0]+c*p[:,1];return q+J
_kd=cKDTree(SK)
def onskin(P,n=40):
    """curve through control points, dropped onto the skin"""
    P=np.asarray(P,float);u=np.linspace(0,len(P)-1,n);C=np.stack([np.interp(u,range(len(P)),P[:,i]) for i in range(3)],1);C=gaussian_filter(C,(2,0),mode='nearest');return SK[_kd.query(C)[1]]
JUG=[[(s*.066,.722,.004),(s*.062,.695,.020),(s*.056,.665,.030),(s*.050,.640,.036),(s*.052,.618,.040),(s*.056,.603,.045)] for s in(-1,1)]
JC=[onskin(j) for j in JUG];_jd=[cKDTree(np.stack([np.interp(np.linspace(0,39,300),range(40),gaussian_filter(j[:,i],3,mode='nearest')) for i in range(3)],1)) for j in JC]
def jdist(P):return np.minimum(*[d.query(P)[0] for d in _jd])
def jugout(v,q,nrm):
    d=jdist(v);return v+nrm*(.0088*q*np.exp(-(d/.0052)**2))[:,None]
def ijv(q):
    """deep neck veins and arm veins that join the chest veins"""
    r=.0052+.0042*q;o=[]
    for s,p0 in((-1,(-.043,.604,.026)),(1,(.046,.608,.031))):
        p0=np.array(p0);A=np.array([p0+[0,-.004,0],p0+[s*.002,.03,.002],p0+[-s*.002,.065,.0],p0+[-s*.004,.115,-.012],p0+[-s*.004,.16,-.02]]);u=np.linspace(0,4,34);A=np.stack([np.interp(u,range(5),A[:,i]) for i in range(3)],1);A=gaussian_filter(A,(2.5,0),mode='nearest');w=r*(1+.10*np.sin(np.linspace(0,9,34)));o.append(('ijv',tube(A,w,w,14)))
        B=np.array([p0+[-s*.004,-.004,0],p0+[s*.03,.0,-.002],p0+[s*.07,-.012,-.012],p0+[s*.12,-.045,-.02]]);u=np.linspace(0,3,30);B=np.stack([np.interp(u,range(4),B[:,i]) for i in range(3)],1);B=gaussian_filter(B,(2.5,0),mode='nearest');o.append(('scv',tube(B,r*.95,r*.95,14)))
    return o

from lib import MAN
def isk(v):return len(v)==len(SK)
def crop(t):
    im,m,z=t[:3];ys,xs=np.nonzero(m);a,b,c,d=ys.min(),ys.max()+1,xs.min(),xs.max()+1;return (a,c,im[a:b,c:d].copy(),m[a:b,c:d].copy(),z[a:b,c:d].copy())
def face(d,open_=1.,look=0.,cyan=0.,mouth=0.):
    """paint eyes, lash lines and lips on the skin sprite, using body coordinates"""
    im=d['im'].astype(float);P=d['P'];k0=d['m']&(P[...,2]>.055);x,y=P[...,0],P[...,1]
    for s in(-1,1):
        u=(x*s-EY[0])/EY[2];top=EY[1]+EY[3]*open_*(1-np.abs(u)**2.2)-.0006;bot=EY[1]-EY[3]*.55*(1-np.abs(u)**2)-.0006;k=k0&(np.abs(u)<1)
        a=k&(y<top)&(y>bot);im[a]=(236,226,216);im[a&(y>top-.0022)]=(176,160,158);r=np.hypot((x*s-EY[0]-look*s*.004),(y-EY[1]-.0008));im[a&(r<.0062)]=(66,40,26);im[a&(r<.0030)]=(12,8,10);im[a&(np.hypot(x-s*EY[0]-look*.004+.002,y-EY[1]-.003)<.0014)]=(255,255,250)
        im[k&(y>=top)&(y<top+.0022)]=(38,16,16);im[k&(y<=bot)&(y>bot-.0012)]*=.62;c=k&(y>=top+.0052)&(y<top+.0066)&(np.abs(u)<.9);im[c]*=.66
    u=x/.0255;up=LY+.0075*(1-np.abs(u)**1.7)-.0022*np.exp(-(u/.13)**2);lo=LY-.0092*(1-np.abs(u)**2.2);k=k0&(np.abs(u)<1)&(y<up)&(y>lo);t=np.array([186,86,84])*(1-cyan)+np.array([128,96,140])*cyan;im[k]=im[k]*.34+t*.60;kk=k&(y<LY-.0025)&(y>LY-.0055)&(np.abs(x+.004)<.010);im[kk]=np.clip(im[kk]*1.22+14,0,255);g=.0011+.0036*mouth*(1-np.abs(u)**2);j=k&(np.abs(y-LY)<g);im[j]=(44,12,20)
    d=dict(d);d['im']=np.clip(im,0,255).astype(np.uint8);return d
EY=(.0325,.806,.0150,.0056);LY=.7385
