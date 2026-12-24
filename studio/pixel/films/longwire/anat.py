"""real meshes: arch of the aorta, windpipe, voice box, food pipe; the left wire as a 3d tube with a length coordinate"""
import sys;sys.path[:0]=['/home/claude/px/vid/longwire','/home/claude/px/vid/battery']
import bake_body as BB
from rend import *
import organ as O
from scipy.interpolate import CubicSpline
OUT='/home/claude/px/vid/longwire/a/';TT='/home/claude/px/vid/longwire/t/'
G,cat,sweep=BB.G,BB.cat,BB.sweep
def spl(P):
    P=np.array(P,float);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];return CubicSpline(s/s[-1],P),s[-1]
# the road: brain stem, neck (behind and outside the carotid), over the arch, under it from front to back, up the groove
ROAD=[(.010,.790,.002),(.024,.775,.004),(.033,.750,.006),(.036,.715,.010),(.037,.680,.012),(.034,.640,.013),(.029,.605,.014),(.027,.580,.015),(.0275,.562,.012),(.0262,.548,.007),
 (.0215,.5405,.001),(.0145,.5400,-.004),(.0080,.5445,-.0098),(.0068,.553,-.0128),(.0088,.564,-.0100),(.0103,.580,-.003),(.0110,.600,.0035),(.0120,.620,.012),(.0132,.637,.0205),(.0128,.648,.0270)]
RS,RL=spl(ROAD)
TRUNK,_=spl([(.0262,.548,.007),(.0275,.530,-.002),(.026,.510,-.016),(.020,.490,-.022),(.012,.465,-.020),(.010,.435,-.012)])
EP=np.array([(-.003,.700,.016),(-.002,.675,.013),(-.001,.655,.010),(.0025,.61,-.009),(.004,.572,-.023),(.001,.54,-.030),(-.002,.50,-.026),(.002,.455,-.016),(.012,.415,.004)]);ES,_=spl(EP)
uy=lambda y:np.linspace(0,1,600)[np.argmin(np.abs(ES(np.linspace(0,1,600))[:,1]-y))]
ESO=sweep(ES,lambda u:(.0082,.0070),120,28)
AOR=G('bv.glb','ascending_aorta|aortic_arch|descending_aorta|left_subclavian_artery|left_common_carotid|brachiocephalic_artery')
TRC=G('hra/trachea.glb','VH_M_trachea$|carina');TRR=G('hra/trachea.glb','cartilage');BRO=G('hra/bronchus.glb','main_bronchus$');BRR=G('hra/bronchus.glb','cartilage');LAR=G('hra/larynx.glb','.')
PL=dict(aor=hx('2c0410 560818 861224 b62432 d8443e ee6c54 fa9a78 ffc8a4 ffe8d0'),trc=hx('10243a 1c3e58 2e5c78 4a8098 70a4b4 9cc6cc c6e2e0 e8f6f0 ffffff'),ring=hx('24465c 3c6a82 5c90a4 86b4be b0d4d6 d6ecea f2fcf8 ffffff'),eso=hx('3a0c20 681c34 963648 bc565c d87c74 eca290 f8c8b0 ffe6d4'),lar=hx('1a3448 2e566c 4a7e92 72a6b2 9ecacc c8e6e2 ecfaf4 ffffff'),
 brain=hx('2c1030 502048 7c3c62 a65e7c c88698 e2aeb4 f4d2d0 ffeee6'),node=hx('1a2410 34481a 587028 82983c acbe5c d0dc8c eef4c4'),tum=hx('2a1418 543034 846058 b09080 d4baa0 eedcc4 fffae8'))
def base(R,c,ext,w,h,extra=(),brain=False,aon=16):
    P=[(cat(AOR),PL['aor'],.4),(cat(TRC+BRO),PL['trc'],.25),(cat(TRR+BRR),PL['ring'],.3),(ESO,PL['eso'],.4),(cat(LAR),PL['lar'],.25)]
    if brain:P.append((cat(BB.load and [m for n,m in O._load('brain') if 'atrium' not in n]),PL['brain'],.2))
    P+=list(extra);d=scene(P,R,c,ext,w,h,aol=.02,aon=aon,edge=.006);d['z']=((d['X']-np.array(c))@R.T)[...,2];d['z'][~d['m']]=-9;return d
def param(S,X):
    """nearest length coordinate for surface points"""
    from scipy.spatial import cKDTree
    u=np.linspace(0,1,4000);return u[cKDTree(S(u)).query(X)[1]]
def wire(S,r,R,c,ext,w,h,L=RL):
    m=sweep(S,(lambda u:(r,r)) if not callable(r) else r,500,14);I,t,N,P=cast(m,R,np.array(c,float),ext,w,h);k=t>=0;X=P@R+np.array(c,float);u=np.full((h,w),-1.);u[k]=param(S,X[k]);ang=np.where(k,N@R@np.array([.6,.0,.8]),0) if 0 else np.where(k,N[...,0]*.7+N[...,1]*.7,0)
    z=np.where(k,P[...,2],-9);return dict(m=k,u=u.astype('f4'),z=z.astype('f4'),N=N.astype('f4'),X=X.astype('f4'))
def proj(R,c,ext,w,h):return lambda q:(lambda z:np.stack([z[...,0]*h/ext+w/2,h/2-z[...,1]*h/ext],-1))((np.atleast_2d(np.asarray(q,float))-np.array(c,float))@R.T)
if __name__=='__main__':
    from scipy.spatial import cKDTree
    a=cat(AOR);k=cKDTree(a.vertices);u=np.linspace(0,1,41);d=k.query(RS(u))[0];ins=a.contains(RS(u)) if 1 else 0;print([(round(x,2),np.round(p,3).tolist(),round(q*1000,1),bool(i)) for x,p,q,i in zip(u,RS(u),d,ins)][14:36]);t_=cat(TRC+BRO);print('trachea',t_.contains(RS(u)).nonzero(),'eso',ESO.contains(RS(u)).nonzero(),'eso in aorta',a.contains(ES(np.linspace(0,1,30))).sum())
    o=[]
    for yaw in(0,-20,-38,-60):
        R=nview(yaw,4);c=(.012,.590,.0);A=dict(w=260,h=520,ext=.20);b=base(R,c,A['ext'],A['w'],A['h'],aon=6);q=b['im'].copy();q[~b['m']]=(60,40,80)
        for S,cc in((RS,(255,220,90)),(TRUNK,(170,140,80))):
            wr=wire(S,.0014,R,c,A['ext'],A['w'],A['h']);v=wr['m']&(wr['z']>b['z']);q[v]=cc;v=wr['m']&~v;q[v]=(q[v]*.6+np.array(cc)*.25).astype(np.uint8)
        o.append(q)
    cv2.imwrite(TT+'an.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
