"""the womb: real mesh from outside, and the same mesh opened from the front (outline and cavity come from slices of the mesh); lining baked at 9 thicknesses"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thinlawn');sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,time
from scipy.ndimage import distance_transform_edt as edt
os.chdir('/home/claude/px');from art import noise;os.chdir('/home/claude/px/mesh')
t0=time.time();OUT='/home/claude/px/vid/thinlawn/a/';TT='/home/claude/px/vid/thinlawn/t/'
CU=np.array([-.0125,.036,-.056]);_a=np.radians(-58)
def up(v):
    v=np.asarray(v,float)-CU;y,z=v[:,1]*np.cos(_a)-v[:,2]*np.sin(_a),v[:,1]*np.sin(_a)+v[:,2]*np.cos(_a);return np.stack([v[:,0],y,z],1)
W_,H_=300,520;PPM=5000.;CX,CY=.0,-.0035
px=lambda x,y:((np.asarray(x)-CX)*PPM+W_/2,H_/2-(np.asarray(y)-CY)*PPM)
UT=hx('26081a 481026 721e36 9c3446 bc4e56 d46e68 e6907e f4b49c fcd4bc ffecdc ffffff')
OV=hx('342420 5e443a 8a6a56 b08e72 ccac8c e0c6a6 f0dcc0 faeeda fffaf0 ffffff ffffff')
LG=hx('30141c 5a2c30 885048 b07860 cc9a7c e2ba9a f2d6ba fceada fffaf2 ffffff ffffff')
MU=hx('3a0a1c 60162a 8a2a3a ac4448 c85e58 de7e6e ee9e88 f8bea4 fedcc4 fff0e2')
LI=hx('5a1038 8c1e50 bc3a68 de6084 f28aa0 fcb0b8 ffd0d0 ffe8e4 fffaf6')
DP=hx('4a0a1e 74142a 9e2636 c04446 da665a ee8c78 fab49c ffd8c4')
CV=hx('14041a 220826 340e34 481640 5e204a 762e54')
def curve(P,n=80,s=2.):
    P=np.asarray(P,float);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];u=np.linspace(0,L[-1],n);return gaussian_filter(np.stack([np.interp(u,L,P[:,i]) for i in range(3)],1),(s,0),mode='nearest')
def tube(P,ra,n=22):
    P=np.asarray(P,float);ra=np.broadcast_to(ra,len(P));T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);V=[];F=[]
    for p,t,r in zip(P,T,ra):
        a=np.cross([0,0,1.],t);a/=np.linalg.norm(a)+1e-9;b=np.cross(t,a)
        for j in range(n):q=2*np.pi*j/n;V.append(p+r*(a*np.cos(q)+b*np.sin(q)))
    for i in range(len(P)-1):
        for j in range(n):a,b=i*n+j,i*n+(j+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    return trimesh.Trimesh(np.array(V),np.array(F),process=False)
def sph(c,r,rot,seed):
    m=trimesh.creation.icosphere(5,1.);v=m.vertices*(1+.05*vn(m.vertices*.05,90,seed)[:,None]);a=np.radians(rot);v=v*r;v=v@np.array([[np.cos(a),np.sin(a),0],[-np.sin(a),np.cos(a),0],[0,0,1]]);return trimesh.Trimesh(v+np.array(c),m.faces,process=False)
END={1:np.array([.0245,.0158,.0035]),-1:np.array([-.0262,.0156,.0035])}
def adn():
    L=[]
    for s in(1,-1):
        c=END[s];P=curve([c+[-.004*s,-.0005,0],c,c+[.006*s,.004,.002],c+[.016*s,.009,.003],c+[.03*s,.010,.004]],70);u=np.linspace(0,1,70);L.append(('tube%d'%s,tube(P,.0030+.0006*np.sin(u*40)*(u>.15)+.0008*u)))
        L.append(('ov%d'%s,sph(c+[.012*s,-.012,-.004],(.0125,.0078,.008),-24*s,4+s)));L.append(('lg%d'%s,tube(curve([c+[-.008*s,-.008,-.002],c+[-.001*s,-.0105,-.003],c+[.004*s,-.0115,-.004]],24,1),.0018,12)))
    return L
def outside(aon=14):
    O._C['kit']=adn();return sprite([('uterus','.',UT,'wet',up),('kit','tube',UT,'wet'),('kit','ov',OV,'lobe'),('kit','lg',LG,'smooth')],W_,H_,ext=H_/PPM,cen=(CX,CY,0),yaw=0,pitch=0,aon=aon,aol=.02)
def sil():
    """filled outline: slices of the real mesh, together"""
    m=np.zeros((H_*4,W_*4),np.uint8)
    for n,q in load('hra/uterus.glb'):
        v=up(q.vertices);x,y=px(v[:,0],v[:,1]);P=np.stack([x,y],1)*4
        for f in np.asarray(q.faces):cv2.fillConvexPoly(m,np.round(P[f]).astype(np.int32),1)
    return m
def cavity():
    """the inner outline where the mesh is hollow, plus the canal down to the outer mouth"""
    S=[]
    for n,q in load('hra/uterus.glb'):
        if not re.search('anterior|body|lower|cervix|internal|fundus',n):continue
        v=up(q.vertices);s=trimesh.intersections.mesh_plane(trimesh.Trimesh(v,q.faces,process=False),[0,0,1],[0,0,.004])
        for a,b in s:S+=[a[:2],b[:2]]
    S=np.array(S);return S

MID=.0014
def cavpoly():
    S=cavity();rows=[]
    for y in np.arange(-.0185,.0160,.0004):
        k=np.abs(S[:,1]-y)<.0005;x=S[k,0];l=x[(x<MID)&(x>-.0085)];r=x[(x>MID)&(x<.0195)]
        if len(l) and len(r):rows.append((y,l.max() if y<.0 else l[l>-.0083].max(),r.min()))
    R=np.array(rows);y=R[:,0];L=gaussian_filter(R[:,1],2.2,mode='nearest');Q=gaussian_filter(R[:,2],2.2,mode='nearest');c=(L+Q)/2;hw=(Q-L)/2*1.16+.0004;L,Q=c-hw,c+hw
    P=[(a,b) for a,b in zip(Q,y)]+[(a,b) for a,b in zip(L[::-1],y[::-1])];return np.array(P)
def cut(q,th=(3.,20.),fib=0.,seed=3):
    """q lining 0 thin .. 1 thick"""
    P=cavpoly();m=np.zeros((H_*4,W_*4),np.uint8);pq=np.round(np.stack(px(P[:,0],P[:,1]),1)*4).astype(np.int32);cv2.fillPoly(m,[pq],1)
    cn=[]                    # canal and the two tube mouths
    for A_,ra in(([(.0020,-.0170),(.0020,-.0240),(.0022,-.0315),(.0026,-.0352)],(.0011,.0016,.0013,.0024)),([(-.0070,.0128),(-.0125,.0142),(-.020,.0152),(-.0275,.0154)],(.0016,.0007,.0006,.0006)),([(.0150,.0138),(.0185,.0146),(.0215,.0152),(.0262,.0158)],(.0014,.0008,.0006,.0006))):
        c=curve([(a,b,0) for a,b in A_],40,1.);r=np.interp(np.linspace(0,1,40),np.linspace(0,1,len(ra)),ra);z=np.zeros_like(m)
        for (a,b,_),t in zip(c,r):x,y=px(a,b);cv2.circle(z,(int(x*4),int(y*4)),int(t*PPM*4),1,-1)
        m|=z;cn.append(c)
    big=cv2.GaussianBlur((m*255).astype(np.uint8),(0,0),5)>127;Sm=sil()>0
    f=lambda a:cv2.resize(a.astype(np.float32),(W_,H_),interpolation=cv2.INTER_AREA)>.5
    cav=f(big);S_=f(Sm);S_=S_&(np.abs(np.arange(W_)-150)<400);yy,xx=np.mgrid[0:H_,0:W_].astype(float);di,ix=edt(cav,return_indices=True);do,ox=edt(~cav,return_indices=True);ds=edt(S_)
    c=max(cv2.findContours(cav.astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=len)[:,0];Ls=np.zeros((H_,W_));Ls[c[:,1],c[:,0]]=np.arange(len(c));n1,n2,n3=noise(H_,W_,1.2,seed),noise(H_,W_,9,5),noise(H_,W_,2.6,7)
    tr=cKDTree(c);s=tr.query(np.stack([xx.ravel(),yy.ravel()],1))[1].reshape(H_,W_).astype(float)
    # full thickness in the body, almost nothing in canal and tube mouths
    yb=px(0,-.0120)[1];xl,_=px(-.0104,0);xr,_=px(.0163,0);w=np.clip((yb-yy)/46+.35,.0,1)*np.clip((xx-xl)/6,0,1)*np.clip((xr-xx)/6,0,1);T=(th[0]+(th[1]-th[0])*q)*w*(1+.10*np.sin(s*.21)+.07*np.sin(s*.083+1)+.06*n3*q)+.6
    b8=np.tile(B8,(H_//8+1,W_//8+1))[:H_,:W_];im=np.zeros((H_,W_,3),np.uint8);R_=lambda v,p,d=.85:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b8*d),0,len(p)-1).astype(int)]
    # muscle: bundles run round the cavity
    a=np.arctan2(yy-190,xx-150);v=.47+.085*np.sin(do*.62+1.9*np.sin(s*.05)+1.2*n2)+.05*np.sin(s*.30+do*.21)+.03*n1;v+=.16*np.clip(1-ds/7,0,1)*((xx-150)*-.6+(yy-260)*-.8<0)*-1+.13*np.clip(1-ds/6,0,1)*(((xx-150)*-.6+(yy-260)*-.8)>0);v-=.10*np.exp(-((do-9)/3.)**2)
    if fib>0:
        for fx_,fy_,r in((90,224,15*fib),(176,120,13*fib)):
            d=np.hypot(xx-fx_,yy-fy_);k=d<r;t=np.arctan2(yy-fy_,xx-fx_);z=.60+.10*np.sin(d*1.05+2.2*np.sin(t*2+d*.10))+.14*((fx_-xx)*.6+(fy_-yy)*.8)/r-.10*(d/r)**4;v=np.where(k,z+.12,v);v=np.where((d>=r)&(d<r+4),v-.17,v)
    im=R_(v,MU);k=(ds<1.6);im[k]=(36,8,24);im[(do<1.1)&~cav]=(84,14,40)
    # deep layer (keeps the roots) then the lining
    dp=np.maximum(2.2,5.*w)*(w>.05);k=cav&(di<=dp);im[k]=R_(.50+.10*np.sin(s*.9)+.05*n1-.03*di,DP)[k]
    gl=np.sin(s*.62+.5*np.sin(di*.35+s*.1));fr=di-dp;k=cav&(fr>0)&(fr<T);u=np.clip(fr/(T+1e-6),0,1);side=((ix[1]-xx)*.5+(ix[0]-yy)*.8)/(di+1e-6);v=.42+.30*u+.17*gl*(.35+.65*u)+.04*n1-.12*side*u;im[k]=R_(v,LI)[k];lin=k.copy()
    hol=cav&~lin&(di>dp);depth=di-dp-T;v=.20+.20*np.clip(depth/26,0,1)+.05*n3+.04*np.sin(yy*.5+3*n2);im[hol]=R_(v,CV)[hol]
    e=hol&(cv2.dilate(lin.astype(np.uint8),np.ones((3,3)))>0);im[e]=(30,4,30)
    hi=lin&(cv2.dilate((~lin).astype(np.uint8),np.ones((3,3)))>0)&(u>.7)&(gl>.1);im[hi]=(255,240,234)
    return dict(im=im,m=S_,cav=cav,hol=hol,lin=lin,deep=cav&(di<=dp),s=s.astype(np.float32),edge=np.stack(np.nonzero(e)[::-1],1))
from scipy.spatial import cKDTree
if __name__=='__main__':
    if 'q' in sys.argv:
        L=[cut(1.),cut(.5),cut(0.),cut(0.,fib=1.)]
        for d in L:d['im'][~d['m']]=(16,26,44)
        cv2.imwrite(TT+'w1.png',cv2.resize(np.concatenate([d['im'][90:440] for d in L],1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
    else:
        o=dict(cut=[cut(k) for k in np.linspace(0,1,9)],fib=[cut(.15,fib=k) for k in(.35,.7,1.)],out=(lambda d:dict(im=d['im'],m=d['m'],pid=d['pid'],names=d['names']))(outside(16)));pickle.dump(o,open(OUT+'womb.pkl','wb'));print('ok',time.time()-t0)
