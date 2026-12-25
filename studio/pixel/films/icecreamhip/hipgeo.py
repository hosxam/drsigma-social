"""left hip from the real meshes; ball and neck split at the growth plate; slip k 0..1 moves the NECK (and the thigh bone) up, forward and turned out, ball stays in the socket"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ,trimesh
D_='/home/claude/px/vid/icecreamhip/'
HC=np.array([.0951,.0291,-.0061]);HR=.0255
_f=[m for n,m in organ._load('knee') if n=='VH_M_femur_L'][0]
FEM=trimesh.Trimesh(_f.vertices,_f.faces,process=True);FEM.merge_vertices()
v=np.asarray(FEM.vertices);d=v-HC;q=np.linalg.norm(d,axis=1);k=(q>1.25*HR)&(q<1.75*HR)&(v[:,1]>-.012)&(v[:,0]>HC[0]);NK=(v[k].min(0)+v[k].max(0))/2-HC
AX=-NK/np.linalg.norm(NK)            # from neck to ball
AX=AX*[1,1,1];PC=HC-AX*HR*.42         # growth plate centre
TH=.0032
from trimesh.intersections import slice_faces_plane
def cutm(m,n,o):r=slice_faces_plane(np.asarray(m.vertices,float),np.asarray(m.faces),n,o);return trimesh.Trimesh(r[0],r[1],process=False)
def contour(o,n=72):
    s=FEM.section(plane_normal=AX,plane_origin=o);P=max(s.discrete,key=len)
    a=np.cross(AX,[0,0,1.]);a/=np.linalg.norm(a);b=np.cross(AX,a);c=o;u=(P-c)@a;w=(P-c)@b;th=np.arctan2(w,u);i=np.argsort(th);t=np.linspace(-np.pi,np.pi,n,endpoint=False);r=np.interp(t,th[i],np.hypot(u,w)[i],period=2*np.pi);r=gaussian_filter(r,1.2,mode='wrap');return a,b,t,r
_a,_b2,_t,_r=contour(PC)
def ring(off,scale=1.):return PC+AX*off+scale*_r[:,None]*(np.cos(_t)[:,None]*_a+np.sin(_t)[:,None]*_b2)
UP=np.array([0,1.,0]);UP=UP-AX*(UP@AX);UP/=np.linalg.norm(UP);FW=np.array([0,0,1.]);FW=FW-AX*(FW@AX);FW-=UP*(FW@UP);FW/=np.linalg.norm(FW)
def slip(v,k,up=.0165,fw=.0115,turn=12):
    a=np.radians(turn*k);R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]);return (np.asarray(v)-PC)@R.T+PC+UP*up*k+FW*fw*k
def fan(r,c):n=len(r);V=np.r_[r,[c]];return trimesh.Trimesh(V,[[i,(i+1)%n,n] for i in range(n)],process=False)
def bulk(rings):
    n=len(rings[0]);V=np.concatenate(rings);F=[]
    for j in range(len(rings)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    return trimesh.Trimesh(V,np.array(F),process=False)
BALL=cutm(FEM,AX,PC+AX*TH/2);THIGH=cutm(FEM,-AX,PC-AX*TH/2)
def parts(k,crack=1.):
    top=ring(TH/2,1.015);bot=slip(ring(-TH/2,1.015),k);mid=[top*(1-j)+bot*j for j in(0,.25,.5,.75,1.)]
    j=[0,.25,.5,.75,1.];mid=[m+(m-m.mean(0))*.035*np.sin(np.pi*x) for m,x in zip(mid,j)]
    plate=trimesh.util.concatenate([bulk(mid),fan(top,PC+AX*TH/2),fan(bot,slip(PC[None]-AX*TH/2,k)[0])])
    th=trimesh.Trimesh(slip(THIGH.vertices,k),THIGH.faces,process=False);capn=fan(slip(ring(-TH/2-.0002,.985),k),slip(PC[None]-AX*(TH/2+.0002),k)[0])
    return dict(ball=BALL,plate=plate,thigh=trimesh.util.concatenate([th,capn]),capb=fan(ring(TH/2+.0002,.985),PC+AX*(TH/2+.0002)))
from trimesh.ray.ray_pyembree import RayMeshIntersector
_I=RayMeshIntersector(FEM)
def onsurf(p,lift):
    """push points onto the bone surface, away from the neck line"""
    p=np.asarray(p,float);c=HC-AX*np.clip((HC-p)@AX,0,.05)[:,None];d=p-c;d/=np.linalg.norm(d,axis=1,keepdims=True);loc,ri,_=_I.intersects_location(c,d,multiple_hits=False);o=p.copy();o[ri]=loc+d[ri]*lift;return o
def tube(P,r,n=8):
    P=np.asarray(P);T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);a=np.cross(T,AX+[.01,.02,.3]);a/=np.linalg.norm(a,axis=1,keepdims=True);b=np.cross(T,a);r=np.broadcast_to(r,(len(P),));t=np.linspace(0,2*np.pi,n,endpoint=False);return bulk([P[i]+r[i]*(np.cos(t)[:,None]*a[i]+np.sin(t)[:,None]*b[i]) for i in range(len(P))])
def vessels(k):
    """small arteries: ring at the base of the neck, branches up the neck into the ball (seen from the front)"""
    a,b=_a,_b2;M_=[]
    rad=lambda th,off:PC+AX*off+(np.cos(th)*UP+np.sin(th)*FW)*.03
    def path(ths,offs,n=46):
        s=np.linspace(0,1,n);th=np.interp(s,np.linspace(0,1,len(ths)),ths);of=np.interp(s,np.linspace(0,1,len(offs)),offs);th=gaussian_filter(th,2,mode='nearest');P=np.stack([rad(x,y) for x,y in zip(th,of)]);P=onsurf(P,.0011);P=np.stack([gaussian_filter(P[:,i],1.6,mode='nearest') for i in range(3)],1);w=ss_((P-PC)@AX,-.010,.006)[:,None];q_=slip(P,k)*(1-w)+P*w;return q_+np.array([-.2,0,1.])*(.007*k*np.exp(-(((P-PC)@AX-.0005)/.006)**2))[:,None]
    for ths,offs,r in(((.45,.50,.42,.55),(-.0265,-.012,0,.012),.00125),((1.05,1.0,1.12,1.02),(-.0265,-.012,0,.013),.00140),((1.62,1.70,1.58,1.66),(-.0265,-.012,0,.011),.00125),((2.2,2.1,2.25),(-.0265,-.010,.006),.00105),((1.05,.86,.78),(-.004,.004,.012),.0008),((1.62,1.42,1.36),(-.006,.003,.010),.0008)):
        P=path(ths,offs);M_.append(tube(P,np.linspace(r*1.15,r*.65,len(P))))
    P=path(np.linspace(-.35,3.0,8),np.full(8,-.0265),80);M_.append(tube(P,.0017));return trimesh.util.concatenate(M_)
ss_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((np.asarray(x)-a)/(b-a),0,1))
PLATE=hx('06343c 0c5460 167a86 2aa0a8 50c4c4 86e0da b8f2ea dcfcf6 f4fffc ffffff ffffff');SPG=hx('2a0a10 4a141a 6e2224 943a34 b45a48 cc7e62 dfa484 eec6a8 f8e2cc fff4e6 ffffff')
ART=hx('3a0408 640a10 921418 c02224 e03c34 f4604a fc8a6c ffb498 ffdac8 fff0e8 ffffff')
CAM=dict(ext=.185,cen=(.112,.012,0),yaw=-20,pitch=-3)
def shot(k,ves=True,w=300,h=520,aon=18,only=None,pel=True,**cam):
    p=parts(k);C=organ._C
    for n in('ball','plate','thigh','capb'):C['z_'+n]=[('z_'+n,p[n])]
    L=[('z_ball','.',P_['bone'],'bone'),('z_plate','.',PLATE,'cartilage'),('z_thigh','.',P_['bone'],'bone'),('z_capb','.',SPG,'bone')]
    if ves:C['z_ves']=[('z_ves',vessels(k))];L.append(('z_ves','.',ART,'wet'))
    if pel:L+=[('pelvis','compact_bone_L|pubis_compact_bone_R|ischium_compact_bone_R|sacrum|coccyx',P_['bone'],'bone')]
    if only:L=[l for l in L if l[0] in only]
    return sprite(L,w,h,aon=aon,edge=.0026,**dict(CAM,**cam))
if __name__=='__main__':
    print('axis',AX,'plate r',_r.min(),_r.max())
    show([shot(k,aon=6) for k in(0,.4,1.)],D_+'t/hip1.png',k=1.6)
