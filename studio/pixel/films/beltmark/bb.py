"""beltmark: shared people, palettes, belt, the emergency bay. everybody clothed, scarf on"""
import sys;sys.path.insert(0,'/home/claude/px/vid/beltmark')
from pset import *
from ward import _c
import ward as WD_
OUTA='/home/claude/px/vid/beltmark/a/';OUTT='/home/claude/px/vid/beltmark/t/'
SKY=hx('1c2a50 2c4270 425e90 5c7cae 7a9ac8 98b4da b4cae8 ceddf2 e4edf9 f5f9fe ffffff')
CORL=hx('3a0a08 62140c 8e2412 b63a1a d85426 f07238 fc9458 ffb684 ffd4b2 ffeadc fff8f2')
COAT=hx('2c3444 465062 626e82 8490a2 a4aebe c0c8d4 d6dce4 e8ecf0 f6f8fa ffffff ffffff')
WINE=hx('1a0410 320a1e 501230 701c42 922a56 b03e6c ca5a84 e07e9e f0a6ba fad0d8 fff0f2')
CHAR=hx('08080e 11121c 1c1e2c 292c3e 383c52 4a5068 606680 7c829a 9ea4b6 c4c8d4 eceef4')
BUTR=hx('4a2c14 6e441e 94602a b67e38 d29c4a e6b860 f2ce7c fae09c feeebe fff7dc ffffff')
SLAT=hx('0a1220 121e32 1c2c46 28405e 365676 486e8e 6088a6 80a4be a6c2d4 cedfe8 f2f8fb')
EMER=hx('04180e 082a18 0e4026 165a36 207648 32925e 4eac78 76c498 a4dabc d0eedc f4fcf6')
WEB=hx('0c0a10 1a161e 2c2630 403844 584e5c 746876 948896 b4a8b4 d2c8d0 ece4ea ffffff')     # webbing
STEE=hx('141a28 222a3c 343e52 4a566c 647086 808c9e 9ea8b6 bac2cc d4dae0 eaeef0 ffffff')
SEAT_=hx('0a0c18 121628 1c223a 28304e 364064 48547a 606c92 7e8aac a4aec8 ced4e2 f4f6fa')
MARK=hx('1a0826 32103e 52205a 743674 965090 b878ac')
WHO['S']=dict(sk=SKB,hj=CORL,dr=SKY,sc=.95,sx=.80)
WHO['D2']=dict(sk=SKA,hj=CHAR,dr=WINE,sc=.98,sx=.82)
def rayz(ms,xy,mode=2,top=5.):
    """front surface z of meshes at (x,y)"""
    m=cat(*ms);I=RayMeshIntersector(m);O_=np.column_stack([xy,np.full(len(xy),top)]);t=I.intersects_first(O_,np.tile([0,0,-1.],(len(O_),1)));z=np.full(len(xy),-9.);k=t>=0;f=m.triangles[t[k]];n=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0]);p=O_[k];z[k]=f[:,0,2]-((p[:,0]-f[:,0,0])*n[:,0]+(p[:,1]-f[:,0,1])*n[:,1])/np.where(np.abs(n[:,2])<1e-9,1e-9,n[:,2]);return z
def hull1(s,z):
    """taut string over a profile"""
    h=[]
    for p in zip(s,z):
        while len(h)>1 and (h[-1][0]-h[-2][0])*(p[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(p[0]-h[-2][0])>=0:h.pop()
        h.append(p)
    h=np.array(h);return np.interp(s,h[:,0],h[:,1])
def ribbon(ms,pts,hw=.026,slack=0.,n=90,th=.004,off=.006,sagd=(0,-1,.35),nm='belt',pal=WEB):
    """seat belt lying on the clothes, seen from +z. pts: control points (x,y). slack lifts it off and lets it hang"""
    pts=np.array(pts,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))];u=np.linspace(0,d[-1],n);C=np.stack([gaussian_filter(np.interp(u,d,pts[:,i]),3,mode='nearest') for i in(0,1)],1);T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N=np.stack([-T[:,1],T[:,0]],1)
    zz=np.stack([rayz(ms,C+N*w) for w in(-hw,-hw*.5,0,hw*.5,hw)],1);zz=np.where(zz<-5,np.nan,zz);z=np.nanmax(zz,1);k=np.isnan(z);z[k]=np.interp(u[k],u[~k],z[~k]) if k.any() else z[k];z=hull1(u,z);z=gaussian_filter(z,1.5,mode='nearest')+off
    s=np.sin(np.pi*u/d[-1])**.8*slack;S=np.outer(s,np.array(sagd));C3=np.column_stack([C,z])+S;N3=np.column_stack([N,0*z]);w=.012*slack*8*np.sin(u*26)[:,None]
    A,B=C3-N3*hw+[0,0,1]*w,C3+N3*hw-[0,0,1]*w;V=np.stack([A,B,B-[0,0,th],A-[0,0,th]],1).reshape(-1,3);F=[]
    for i in range(n-1):
        for a in range(4):b=(a+1)%4;F+=[[4*i+a,4*i+b,4*i+4+a],[4*i+b,4*i+4+b,4*i+4+a]]
    m=flat(trimesh.Trimesh(V,np.array(F),process=False));m.fix_normals()
    st=[]
    for w_ in(-.62,.62):
        a=C3+N3*hw*w_+[0,0,.0012];V2=np.stack([a-N3*.0028,a+N3*.0028],1).reshape(-1,3);F2=[]
        for i in range(n-1):F2+=[[2*i,2*i+1,2*i+2],[2*i+1,2*i+3,2*i+2]]
        st.append(trimesh.Trimesh(V2,np.array(F2),process=False))
    return [(m,None,pal,'x',nm),(cat(*st),None,CORL,'flatc',nm+'s')],C3
def finish(d,amb=(.60,.60,.72),k0=(.62,.56,.40),k1=(.30,.36,.60)):
    """one lit picture from a render with two point lights"""
    e=d['e'];L0=np.minimum(d['PL'][0]*1.4,1.3);L1=np.minimum(d['PL'][1]*1.5,1.3);a=pal_(d,.15+.68*d['v']+.24*np.minimum(L0,1)+.08*L1);a=a*(np.array(amb)+q8(L0)*np.array(k0)+q8(L1)*np.array(k1));ov=d.get('ovm');a[e]=a[e]*.12+np.array([9,6,16]);return np.clip(a,0,255).astype(np.uint8)
def draw(parts,cam,pls,faces=(),aon=10,w=300,h=520,look={}):
    d=render(parts,cam,w=w,h=h,aon=aon,aol=.3,edge=.02,pls=pls);m=c=None
    for who,kw in faces:
        paint(d,**dict(dict(o=1.,mouth=0.,brow=.1,bd=False,gaze=0.,gy=0.),**kw),who=who)
        if m is None:m,c=d['ovm'].copy(),d['ovc'].copy()
        else:k=d['ovm'];m|=k;c[k]=d['ovc'][k]
    if m is not None:d['ovm'],d['ovc']=m,c
    d['out']=finish(d,**look);nm=np.array(d['names']+['']);d['nm']=nm[d['pid']];return d
def save_(n,o):pickle.dump(o,open(OUTA+n+'.pkl','wb'));print(n,round(time.time()-t0,1),flush=True)
def sh(L,f,k=1.4,bg=(60,60,80)):
    o=[]
    for a in L:
        if isinstance(a,dict):b=a['out'].copy();b[~a['m']]=bg;a=b
        o.append(a)
    H_=max(a.shape[0] for a in o);cv2.imwrite(OUTT+f,cv2.resize(np.concatenate([np.pad(a,((0,H_-a.shape[0]),(0,3),(0,0))) for a in o],1)[...,::-1],None,fx=k,fy=k,interpolation=0))
