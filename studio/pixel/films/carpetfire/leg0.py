"""left lower leg: real skin, tibia, fibula; a clean window cut in the skin; fracture; trouser cloth; gauze, film, splint"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import organ as O
from organ import *
from trimesh.ray.ray_pyembree import RayMeshIntersector
HERE='/home/claude/px/vid/carpetfire/'
T_=trimesh.Trimesh
def cut(m,o,n):r=trimesh.intersections.slice_faces_plane(np.asarray(m.vertices),np.asarray(m.faces),np.array(n,float),np.array(o,float));return T_(r[0],r[1],process=False)
_s=O._load('skinm')[0][1];_s=T_(_s.vertices,_s.faces,process=True)
SK0=cut(cut(_s,(0.012,0,0),(1,0,0)),(0,-.30,0),(0,-1,0))
def _mh():
    L=[l.split() for l in open('/home/claude/px/mesh/mh.obj')];V=np.array([[float(x) for x in l[1:4]] for l in L if l and l[0]=='v']);F=[];g=''
    for l in L:
        if not l:continue
        if l[0]=='g':g=l[1]
        if l[0]=='f' and g=='body':i=[int(q.split('/')[0])-1 for q in l[1:]];F+=[[i[0],i[k],i[k+1]] for k in range(1,len(i)-1)]
    F=np.array(F);u=np.unique(F);h=np.ptp(V[u,1]);V*=1.83/h;V[:,1]+=-.915-V[u,1].min();c=V[F].mean(1);k=(c[:,0]>0)&(c[:,1]<-.20);m=T_(V,F[k],process=False);m.remove_unreferenced_vertices()
    v,f=trimesh.remesh.subdivide_loop(m.vertices,m.faces,2);return T_(v,f,process=False)
MH=_mh()
def _fit(M,S):
    ys=np.linspace(-.80,-.312,46);a=[];b=[]
    for m,o in((M,a),(S,b)):
        for y in ys:v=m.vertices[np.abs(m.vertices[:,1]-y)<.009];o.append((v[:,0].min(),v[:,0].max(),v[:,2].min(),v[:,2].max()))
    a,b=[gaussian_filter(np.array(q),(2,0),mode='nearest') for q in(a,b)];v=M.vertices.copy();y=v[:,1];A=[np.interp(y,ys,a[:,i]) for i in range(4)];B=[np.interp(y,ys,b[:,i]) for i in range(4)];lo=np.clip((-.76-y)/.05,0,1)
    for ax_,i in((0,0),(2,2)):
        s=(B[i+1]-B[i])/(A[i+1]-A[i]);s=s*(1-lo)+1.0*lo;v[:,ax_]=(v[:,ax_]-(A[i]+A[i+1])/2)*s+(B[i]+B[i+1])/2
    return T_(v,M.faces,process=True)
SK0=cut(_fit(MH,SK0),(0,-.305,0),(0,-1,0))
B0={n:T_(m.vertices,m.faces,process=True) for n,m in O._load('knee')}
for _m in B0.values():_v=np.array(_m.vertices);_v[:,0]-=.016*np.clip((-.45-_v[:,1])/.35,0,1);_m.vertices=_v
TIB,FIBU,PAT,FEM=[B0['VH_M_'+k+'_L'] for k in('tibia','fibula','patella','femur')]
FEM=cut(FEM,(0,-.32,0),(0,-1,0))
SKN=(P_['skin'].astype(float)*.60+P_['skindark']*.40).astype(np.uint8)
MUS=hx('2a0610 4c0f1a 701a24 922830 b03c3e c6554e d87464 e8968007 f2b8a0 fbd8c4 fff0e4'.replace('e8968007','e89680'))
FAT=hx('3a2408 6a4a14 957026 b8923a d4b050 e6c86c f2dc90 faeab4 fff6d6 fffbea ffffff')
BON=hx('3a2c1c 63503a 8c7656 b09a74 ccb68e e0cea8 eedfc0 f8eed6 fffae8 ffffff ffffff')
MAR=hx('3a0a10 641820 8c2a2c b04438 cc6448 e08a62 f0b088 f8d0b0 fce6d2 fff4ea ffffff')
CLO=hx('0a0e1a 141a2c 1e2840 2a3856 3a4a6e 4e6088 667aa2 8496bc a6b4d2 c8d2e6 e8eef8')
GAU=hx('5a6470 7c8690 9aa4ac b4bcc2 cad0d4 dce0e2 eaecec f4f5f3 fcfcfa ffffff ffffff')
BLU=hx('071a34 0c2c54 144478 1e5e9c 2e7abc 4a96d2 70b2e4 98cbf0 c0e0f8 e0f1fc ffffff')
BLK=hx('08090e 10121a 1a1d28 262a38 363c4c 4c5464 687284 8c98a8 b4bfcb dce4ea ffffff')
_I=RayMeshIntersector(SK0)
def zf(x,y):
    """front surface of the skin at x,y"""
    x,y=np.broadcast_arrays(np.asarray(x,float),np.asarray(y,float));o=np.stack([x.ravel(),y.ravel(),np.full(x.size,.5)],1);t=_I.intersects_first(o,np.tile([0,0,-1.],(len(o),1)));V=SK0.vertices[SK0.faces[np.clip(t,0,None)]];n=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]);d=((V[:,0]-o)*n).sum(1)/(n[:,2]-(n[:,2]==0)*1e-9);z=.5+d;z[t<0]=np.nan;return z.reshape(x.shape)
def grid(P,close=False):
    a,b=P.shape[:2];i=np.arange(a*b).reshape(a,b);p,q,r,s=[k.ravel() for k in(i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:])];return T_(P.reshape(-1,3),np.concatenate([np.stack([p,q,r],1),np.stack([p,r,s],1)]),process=False)
# window: x range follows the leg axis
WY=(-.735,-.545);FY=-.640
def ax(y):
    y=np.atleast_1d(y);o=[]
    for q in y:
        k=np.abs(SK0.vertices[:,1]-q)<.008;v=SK0.vertices[k];o.append((v[:,0].min(),v[:,0].max()))
    return np.array(o)
def wx(y):
    A=ax(np.array([-.55,-.60,-.65,-.70,-.735]));ys=np.array([-.55,-.60,-.65,-.70,-.735]);a=np.interp(-np.asarray(y),-ys,A[:,0]);b=np.interp(-np.asarray(y),-ys,A[:,1]);w=b-a;return a+w*.16,b-w*.16
def rr(u,v,k=.16):   # rounded-rectangle squeeze: param square -> rounded
    a=np.clip((np.abs(v)-(1-k))/k,0,1);s=1-k*.9*(1-np.sqrt(1-a*a*.98));return u*s
def patch(n=46,m=60,off=0.,grow=1.):
    v=np.linspace(-1,1,m)*grow;u=np.linspace(-1,1,n)*grow;U,V=np.meshgrid(u,v,indexing='ij');U=rr(U,np.clip(V/grow,-1,1));y=(WY[0]+WY[1])/2+V*(WY[1]-WY[0])/2;x0,x1=wx(y);x=(x0+x1)/2+U*(x1-x0)/2;z=zf(x,y);z=np.where(np.isnan(z),np.nanmin(z),z);z=gaussian_filter(z,1.);return np.stack([x,y,z+off],-1)
PT=patch()
def inside(x,y):
    v=(y-(WY[0]+WY[1])/2)/((WY[1]-WY[0])/2);x0,x1=wx(y);u=(x-(x0+x1)/2)/((x1-x0)/2);s=rr(np.ones_like(v),np.clip(v,-1,1));return (np.abs(v)<1)&(np.abs(u)<s)
def holed(m):
    v,f=m.vertices,m.faces
    for _ in range(3):
        c=v[f].mean(1);k=(c[:,1]>WY[0]-.02)&(c[:,1]<WY[1]+.02)&(c[:,2]>-.09);v,f=trimesh.remesh.subdivide(v,f,np.flatnonzero(k));m=T_(v,f,process=True);v,f=m.vertices,m.faces
    c=v[f].mean(1);nz=T_(v,f,process=False).face_normals[:,2];k=inside(c[:,0],c[:,1])&(nz>.05);return T_(v,f[~k],process=False)
def rim(P,d0,d1,push=0.):
    e=np.concatenate([P[:,0],P[-1,1:],P[-2::-1,-1],P[0,-2::-1]]);c=e.mean(0);q=[]
    for d in np.linspace(d0,d1,5):
        r=e.copy();r[:,2]-=d;r[:,:2]=c[:2]+(r[:,:2]-c[:2])*(1.012-push*d);q.append(r)
    m=grid(np.array(q));return T_(m.vertices,m.faces,process=False)
def lid(P,th,off=(0,0,0),tilt=0.,s=1.):
    """skin panel with thickness, hinged on its outer (viewer right) edge"""
    top=P.copy();bot=P.copy();bot[...,2]-=.0085;h=np.array([P[-1,:,0].max(),0,np.nanmean(P[-1,:,2])-.002]);R=O.nview(0,0)
    a=np.radians(th);Q=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);b=np.radians(tilt);Q2=np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]]);f=lambda p:((p-h)@Q.T)@Q2.T*s+h+np.array(off)
    e=lambda P:np.concatenate([P[:,0],P[-1,1:],P[-2::-1,-1],P[0,-2::-1]]);w=lambda a,b:grid(np.array([e(f(top)),*[e(f(top*(1-k)+bot*k)) for k in(.3,.301,1)]]))
    ed=grid(np.array([e(f(top*(1-k)+bot*k)) for k in(.0,.28)]));ef=grid(np.array([e(f(top*(1-k)+bot*k)) for k in(.28,1.)]));return grid(f(top)),ed,ef,grid(f(bot))
def shrink(m,d,back=.012):
    v=m.vertices-m.vertex_normals*d;v[:,2]-=back*np.exp(-((v[:,1]+.64)/.13)**4);q=T_(v,m.faces,process=False);return q
def frac(shift=1.):
    """oblique break of both bones; lower part drops back, upper tip points forward"""
    o=[]
    for m,yy,n in((TIB,FY,(.62,.78,.08)),(FIBU,FY+.012,(-.55,.83,0))):
        c=m.vertices[np.abs(m.vertices[:,1]-yy)<.01].mean(0);n=np.array(n)/np.linalg.norm(n);zz=lambda v:None
        sb=T_(*trimesh.remesh.subdivide(m.vertices,m.faces,np.flatnonzero(np.abs(m.triangles_center[:,1]-yy)<.05)),process=True)
        for _ in range(2):sb=T_(*trimesh.remesh.subdivide(sb.vertices,sb.faces,np.flatnonzero(np.abs(sb.triangles_center[:,1]-yy)<.035)),process=True)
        d=(sb.triangles_center-c)@n;t=sb.triangles_center;jag=.0035*np.sign(np.sin(t[:,0]*620+t[:,2]*300))*np.abs(np.sin(t[:,0]*310+1))+.002*np.sin(t[:,2]*900+t[:,0]*200);up=d>jag
        def capd(k,sgn):
            q=T_(sb.vertices,sb.faces[k],process=False);q.remove_unreferenced_vertices();q=T_(q.vertices,q.faces,process=True);e=q.edges_sorted;u,ct=np.unique(e,axis=0,return_counts=True);b=u[ct==1];b=b[np.abs(((q.vertices[b[:,0]]-c)@n))<.03];ce=q.vertices[np.unique(b)].mean(0);V=np.vstack([q.vertices,ce+n*sgn*(-.004)]);i=len(V)-1;cp=T_(V,np.array([[a,b_,i] for a,b_ in b]+[[b_,a,i] for a,b_ in b]),process=False);return q,cp
        U,uc=capd(up,1);L,lc=capd(~up,-1);o+=[U,uc,L,lc]
    return o
FR=frac()
def bend(deg,pv=None,side=1,back=0.,ov=0.,bz=0.):
    """everything below the break swings outward by deg"""
    pv=np.array([.165,FY,-.05]) if pv is None else pv;a=np.radians(deg);R=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]);b=np.radians(bz);R=R@np.array([[1,0,0],[0,np.cos(b),-np.sin(b)],[0,np.sin(b),np.cos(b)]])
    def f(v,hard=None):
        v=np.asarray(v,float);q=(v-pv)@R.T+pv+np.array([0,ov,-back]);w=np.clip((FY+.035-v[:,1])/.07,0,1);w=w*w*(3-2*w) if hard is None else np.full(len(v),float(hard));return v*(1-w[:,None])+q*w[:,None]
    return f

SH=holed(SK0);WI=rim(PT,0,.0026);WF=rim(PT,.0026,.011);WM=rim(PT,.011,.040);SKM=shrink(SK0,.0125,.026)
def cloth(kind,off=.0095,seed=3):
    """torn: whole trouser leg with a ragged hole over the shin ; cut: opened up to the knee"""
    m=T_(SK0.vertices+SK0.vertex_normals*off,SK0.faces,process=True);v=np.array(m.vertices);y=v[:,1];r=np.array([.165,0,-.045]);d=v-r;th=np.arctan2(d[:,0],d[:,2])
    w=(.0032*np.sin(y*120+3*np.sin(th*2))+.0022*np.sin(y*67+th*3+1))*np.clip((-.33-y)/.05,0,1);fl=.10*np.clip((-.60-y)/.16,0,1);v[:,0]+=d[:,0]*fl+w*np.sin(th);v[:,2]+=d[:,2]*fl+w*np.cos(th);m=T_(v,m.faces,process=False)
    f=m.faces;v=m.vertices
    for _ in range(1):v,f=trimesh.remesh.subdivide(v,f)
    c=v[f].mean(1);nz=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])[:,2]>0;x,y=c[:,0],c[:,1]
    rag=lambda q:.012*np.sin(q*9+1)+.008*np.sin(q*23)+.005*np.abs(np.sin(q*41))
    if kind=='torn':
        x0,x1=wx(np.clip(y,WY[0],WY[1]));u=(x-(x0+x1)/2)/((x1-x0)/2);b=(y-.5*(WY[0]+WY[1]))/((WY[1]-WY[0])/2);a=np.arctan2(b,u);k=(y>-.80+.4*rag(x*90))&~((np.hypot(u,b)<1.42+7*rag(a))&(c[:,2]>-.055))
    else:th=np.arctan2(x-.165,c[:,2]+.045);k=y>-.455+rag(th)
    q=T_(v,f[k],process=False);q.remove_unreferenced_vertices();return q
def pad(grow,off,wav=.0012):
    P=patch(50,66,off,grow);n=vn(P*[1,1,0],90,5);P[...,2]+=wav*n+.002*np.sin(P[...,1]*140+P[...,0]*60)*(wav>.0005);return P
def slab(P,th):
    b=P.copy();b[...,2]-=th;e=lambda P:np.concatenate([P[:,0],P[-1,1:],P[-2::-1,-1],P[0,-2::-1]]);return [grid(P),grid(np.array([e(P),e(b)]))]
_ey=np.linspace(-.80,-.34,24);_e=np.array([(lambda v:(v[:,0].min(),v[:,0].max(),v[:,2].min(),v[:,2].max()))(SK0.vertices[np.abs(SK0.vertices[:,1]-y)<.008]) for y in _ey])
def ext_(y):return np.array([np.interp(y,_ey,_e[:,i]) for i in range(4)])
def boards(out=0.):
    """padded box splint: two side walls, each with a pad and a hard outer shell"""
    o=[]
    for s in(-1,1):
        ys=np.linspace(-.90,-.40,30);sm=gaussian_filter(np.array([ext_(max(y,-.80))[0 if s<0 else 1] for y in ys]),5,mode='nearest');z0,z1=-.115,.012
        for a,b,g,nm in((.004,.026,0,'p'),(.026,.031,.004,'h')):
            R=[]
            for y,x in zip(ys,sm):
                xa,xb=x+s*(a+out),x+s*(b+out);n=20;t=np.linspace(0,2*np.pi,n,endpoint=False);sg=lambda q,p:np.sign(q)*np.abs(q)**p;R.append(np.stack([(xa+xb)/2+(xb-xa)/2*sg(np.cos(t),.6)*(1+(.10*np.sin(y*150) if nm=='p' else 0)),np.full(n,y),(z0+z1)/2+((z1-z0)/2+g)*sg(np.sin(t),.45)],1))
            V=np.concatenate(R);F=[]
            for j in range(len(R)-1):
                for i in range(n):p,q=j*n+i,j*n+(i+1)%n;F+=[[p,q,p+n],[q,q+n,p+n]]
            for j,sgn in((0,1),(len(R)-1,-1)):
                V=np.vstack([V,R[j].mean(0)]);c=len(V)-1;F+=[[j*n+i,c,j*n+(i+1)%n] for i in range(n)]
            m=T_(V,np.array(F),process=False);m.fix_normals();o.append((nm,m))
    return o
def straps(k=1.):
    """three straps close from the outer side ; k = how far across"""
    o=[]
    for y0 in(-.435,-.775,-.845 if 0 else -.51):
        ys=np.linspace(y0-.013,y0+.013,5);R=[]
        for y in ys:
            a,b,z0,z1=ext_(max(y,-.80));a-=.034;b+=.034;u=np.linspace(0,1,40);x=b+(a-b)*u;zz=zf(np.clip(x,a+.040,b-.040),np.full(40,y));zz=np.where(np.isnan(zz),z1-.03,zz)+.007;edge=np.clip(np.minimum(x-a,b-x)/.022,0,1);z=zz*edge+(.018)*(1-edge)+.0;z=np.maximum(gaussian_filter(z,2),zz-.001);n=max(2,int(40*k));R.append(np.stack([x,np.full(40,y),z],1)[:n])
        o.append(grid(np.array(R)))
    return o
low=lambda m:cut(m,(0,-.762,0),(0,1,0))
def scene(broken=0,bendd=0.,back=0.,ov=0.,window=1,lidp=None,trous=None,gauze=0,film=0,splint=None,strap=0.,tipz=0.,nick=0,soak=0,bx=0.,**cam):
    L=[];f=bend(bendd,back=back,ov=ov);F=lambda m,k=None:T_(f(m.vertices,k),m.faces,process=False)
    A=lambda m,p,s,k=None,n='x':L.append((n,F(m,k),p,s))
    A(SH if window else SK0,SKN,'skin',n='skin')
    if window:
        A(WI,SKN,'skin');A(WF,FAT,'wet');A(WM,MUS,'tube');A(SKM,MUS,'tube',n='mus')
        if not broken:A(low(TIB),BON,'bone',n='tib');A(low(FIBU),BON,'bone')
        else:
            U,uc,Lo,lc,FU,fuc,FL,flc=FR;kn=np.array([.15,-.43,-.03]);a=np.radians(tipz);Rx=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);kn=np.array([.15,-.545,-.02])
            def up(m):
                v=np.asarray(m.vertices);q=(v-kn)@Rx.T+kn+[bx,0,0];w=np.clip((-.515-v[:,1])/.06,0,1)[:,None];return T_(v*(1-w)+q*w,m.faces,process=False)
            for m,p,s in((U,BON,'bone'),(uc,MAR,'wet')):L.append(('up',up(m),p,s))
            Lo,FL=low(Lo),low(FL);A(Lo,BON,'bone',1,'lo');A(lc,MAR,'wet',1);A(FU,BON,'bone',0);A(FL,BON,'bone',1)
    if lidp is not None:
        for m,p,s in zip(lid(PT,**lidp),(SKN,SKN,FAT,FAT),('skin','skin','wet','wet')):L.append(('lid',m,p,s))
    if trous:A(CL[trous],CLO,'bone',n='cloth')
    if gauze:
        for m in slab(pad(1.12,.010),.010):A(m,GAU,'smooth',n='gauze')
    if film:A(grid(pad(1.32,.0125,.0004)),BLU,'x',n='film')
    if splint is not None:
        for n,m in boards(splint):A(m,BLU if n=='p' else BLK,'smooth',n='bp' if n=='p' else 'bh')
        if strap>0:
            for m in straps(strap):A(m,GAU,'smooth',n='strap')
    for i,(n,m,p,s) in enumerate(L):O._C[f'z{i}']=[(n,m)]
    kk=dict(w=300,h=520,ext=.68,cen=(.165,-.63,-.03),yaw=0,pitch=8,aon=16,aol=.05);kk.update(cam);d=sprite([(f'z{i}','.',p,s) for i,(n,m,p,s) in enumerate(L)],**kk);d['nm']=np.array(d['names']+['bg'])[d['pid']];return d
CL={k:cloth(k) for k in('torn','cut')}
