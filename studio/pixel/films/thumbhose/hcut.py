"""heart opened from the front: ray cast that starts at a cutting plane"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px/vid/thumbhose')
from organ import *
import organ,pickle,time
from trimesh.ray.ray_pyembree import RayMeshIntersector
t0=time.time()
BV='/home/claude/px/mesh/bv.glb';H2='/home/claude/px/mesh/h2.glb'
PARTS=[(H2,'left_ventricle|septum','m'),(H2,'right_ventricle','m'),(H2,'cardiac_atrium','a'),(H2,'papill','m'),(H2,'pulmonary_valve|tricuspid|mitral|aortic_valve','v'),(BV,'superior_vena_cava|inferior_vena_cava_a|brachiocephalic_vein','b'),(BV,'pulmonary_trunk|pulmonary_artery','p'),(BV,'ascending_aorta|aortic_arch|descending_aorta_a','r'),(BV,'pulmonary_vein','r')]
PAL=dict(m=hx('1c0408 380810 5a0e18 801822 a02a2c bc443c d26652 e68e74 f4b69c fcdcc8 fff4ea'),a=hx('200610 3c0e1c 5e182a 82283a a23e4a bc5c60 d2807c e6a69c f4c8bc fce4da fff6f0'),v=hx('5a4038 806050 a68470 c6a68e dcc4ac ecdcc8 f6ecdc fcf6ec ffffff ffffff ffffff'),b=hx('0a0c26 141a42 212c64 304488 4662a8 6484c2 88a6d6 aec6e6 d0e0f2 eaf4fb ffffff'),p=hx('160a28 2a1546 402468 5a388a 7650a6 926ebe ae90d2 c8b2e2 dfd0f0 f2eafa ffffff'),r=hx('24060c 460c14 74161c a0242a c43a38 de5a4e ee806c f8a88e fdcbb2 ffe6d6 ffffff'))
CUT=dict(m=((188,64,54),(120,28,34)),a=((206,96,86),(140,44,50)),v=((250,236,214),(180,140,120)),b=((140,176,226),(64,96,160)),p=((190,156,222),(110,80,160)),r=((240,130,110),(160,40,44)))
def cutview(w,h,ext,cen,yaw,pitch,zc,roll=0,tilt=0.,aon=16,tx=0.,RR=None):
    R=nview(yaw,pitch,roll) if RR is None else RR;c=np.array(cen);s=h/ext;X,Y=np.meshgrid((np.arange(w)+.5-w/2)/s,-(np.arange(h)+.5-h/2)/s);Z0=zc+tilt*Y+tx*X
    O=np.stack([X,Y,Z0],-1).reshape(-1,3);best=np.full(w*h,-9.);kind=np.full(w*h,-1);N=np.zeros((w*h,3));cut=np.full(w*h,-1);Vs=[];Fs=[];o=0
    for i,(f,rx,k) in enumerate(PARTS):
        for n,m in organ._load(f):
            if not re.search(rx,n):continue
            V=(np.asarray(m.vertices)-c)@R.T;F=np.asarray(m.faces);mm=trimesh.Trimesh(V,F,process=False);I=RayMeshIntersector(mm)
            D=np.tile([0,0,-1.],(len(O),1));tri=I.intersects_first(O,D);h_=tri>=0;fn=mm.face_normals[tri[h_]];ph=np.flatnonzero(h_);a=V[F[tri[h_]][:,0]];dz=((a-O[h_])*fn).sum(1)/(-fn[:,2]-np.sign(fn[:,2])*1e-9*-1);z=O[h_,2]-dz;b=z>best[ph]
            q=ph[b];best[q]=z[b];kind[q]=i;nn=mm.vertex_normals[F[tri[q]]];n_=nn.mean(1);n_[n_[:,2]<0]*=-1;N[q]=n_/(np.linalg.norm(n_,axis=1,keepdims=True)+1e-9)
            # inside the wall at the plane: odd number of crossings both ways
            if m.is_watertight or k in'mab':
                nx=mm.face_normals[tri[h_]][:,2]>0;cand=ph[~nx]    # leaving the solid first
                up=I.intersects_first(O[cand],np.tile([0,0,1.],(len(cand),1)));ok=up>=0;ok[ok]=mm.face_normals[up[ok]][:,2]>0;cut[cand[ok]]=i
            Vs.append(V);Fs.append(F+o);o+=len(V)
    M=trimesh.Trimesh(np.concatenate(Vs),np.concatenate(Fs),process=False);I=RayMeshIntersector(M);P=O.copy();P[:,2]=best;H=(kind>=0);ac=np.zeros(w*h);r=np.random.default_rng(0);k=np.flatnonzero(H)
    for _ in range(aon):
        d=r.standard_normal((len(k),3));d/=np.linalg.norm(d,axis=1,keepdims=True);d+=N[k];d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9;loc=P[k]+N[k]*.0006;hit=I.intersects_first(loc,d);dd=np.full(len(k),9.);j=hit>=0;aa=M.triangles[hit[j]][:,0];fn=M.face_normals[hit[j]];den=(d[j]*fn).sum(1);dd[j]=((aa-loc[j])*fn).sum(1)/np.where(np.abs(den)<1e-9,1e-9,den);out=(loc[:,2]+d[:,2]*dd>O[k,2]);ac[k]+=(~j)|out|(dd>.035)
    ac=(ac/aon).reshape(h,w);kind=kind.reshape(h,w);cut=cut.reshape(h,w);N=N.reshape(h,w,3);P=P.reshape(h,w,3);best=best.reshape(h,w);H=H.reshape(h,w);Xb=P@R+c
    nz=vn(Xb,300,21);n2=vn(Xb,520,17);st=np.sin((Xb[...,0]*.7+Xb[...,1])*700+vn(Xb,120,4)*4)
    N2=N.copy();ht=.00016*nz+.00010*n2+.00010*st;gy,gx=np.gradient(gaussian_filter(ht,.45));N2[...,0]-=gx*s;N2[...,1]+=gy*s;N2/=np.linalg.norm(N2,axis=-1,keepdims=True)+1e-9
    Lk=np.array([-.48,.60,.64]);Lk/=np.linalg.norm(Lk);Hh=Lk+[0,0,1];Hh/=np.linalg.norm(Hh);df=np.clip(N2@Lk,0,1);sp=np.clip(N2@Hh,0,1);dep=np.clip((Z0-best)/.05,0,1);v=.05+.58*df*(.25+.75*ac)+.12*ac+.30*sp**50-.16*dep;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=np.zeros((h,w,3))
    for i,(f,rx,k) in enumerate(PARTS):
        q=kind==i;p=PAL[k];im[q]=p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bb*.75),0,len(p)-1).astype(int)][q]
    e=np.zeros((h,w),bool)
    for a,b in((0,1),(1,0),(0,-1),(-1,0)):e|=H&(np.roll(best,(a,b),(0,1))-best>.004)&(cut<0)
    im[e]=(18,3,10)
    yy,xx=np.mgrid[0:h,0:w]
    for i,(f,rx,k) in enumerate(PARTS):
        q=cut==i
        if not q.any():continue
        ed=cv2.distanceTransform(q.astype(np.uint8),cv2.DIST_L2,5);a,b=[np.array(z,float) for z in CUT[k]];g=.5+.35*np.sin((xx*.5+yy)*.9+3*vn(np.stack([xx,yy,0*xx],-1)*1.,.05,3))+.4*bb;pal=np.stack([b*.8,b,(a+b)/2,a,np.minimum(255,a*1.2+14)]);im[q]=pal[np.clip((g*.6+.2+.12*(ed<2.2))*5,0,4).astype(int)][q];im[q&(ed<1.5)]=np.minimum(255,a*1.25+30)
        o_=(cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0)&~(cut>=0);im[o_]=(18,3,10)
    return dict(im=np.clip(im,0,255).astype(np.uint8),m=H|(cut>=0),kind=kind,cut=cut,view=dict(R=R,c=c,s=s,w=w,h=h))
if __name__=='__main__':
    PARTS[5]=(BV,'superior_vena_cava|inferior_vena_cava','b');PARTS[7]=(BV,'ascending_aorta|aortic_arch|descending_aorta_a|brachiocephalic_(trunk|artery)|common_carotid|subclavian_artery','r')
    d=cutview(300,520,.262,(.0165,.487,.03),0,0,.017,tilt=-.45,aon=18);pickle.dump(d,open('/home/claude/px/vid/thumbhose/a/cut.pkl','wb'));a=d['im'].copy();a[~d['m']]=(13,17,25)
    K=np.zeros_like(a);C_=hx('ff0000 00ff00 ffff00 ffffff 0000ff ff00ff 00ffff 888888 444444')
    for j in range(len(PARTS)):K[d['kind']==j]=C_[j]//2;K[d['cut']==j]=C_[j]
    cv2.imwrite('/home/claude/px/vid/thumbhose/t/hc.png',cv2.resize(np.concatenate([a,K],1)[...,::-1],None,fx=2,fy=2,interpolation=0));print(time.time()-t0)
