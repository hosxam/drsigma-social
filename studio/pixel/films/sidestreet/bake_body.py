"""glass man, front: gut veins -> portal vein -> liver ; the detour to the lowest part of the food pipe. all organs are the real meshes in one frame"""
import sys;sys.path[:0]=['/home/claude/px/vid/battery']
from bake_body import *
import pickle,time
D_='/home/claude/px/vid/sidestreet/';W_,H_=360,640;ext=.66;c=np.array([.0,.335,0.]);A=dict(R=nview(0,3),c=c,ext=ext,w=W_,h=H_)
ext=.56;c=np.array([.004,.315,0.]);A=dict(R=nview(0,3),c=c,ext=ext,w=W_,h=H_);T0=time.time()
px=lambda q:(lambda z:np.stack([z[...,0]*H_/ext+W_/2,H_/2-z[...,1]*H_/ext],-1))((np.atleast_2d(q)-c)@A['R'].T)
VN=hx('0a0a30 14184e 202a74 2e409c 4060c4 5c84e2 80a8f4 a8c8fc d2e6ff ffffff');BV='/home/claude/px/mesh/bv.glb'
v=np.asarray(SK.vertices);f=np.asarray(SK.faces)
from skin import vn
r=np.random.default_rng(3)
o={}
o['skin']=scene([(SK,hx('060b1c 0a1430 0f2048 163064 204684 3064a8 4c8ccc 80b8ea'),.0)],**A,aol=.06,aon=8)
LIVM=[m for n,m in load('hra/liver.glb') if 'ligament' not in n]
SC=hx('4a3a3c 6c5a5a 8c7a76 aa9a92 c6b8ac ddd2c4 f0e8da fcf8ee ffffff')
g=r.uniform([-.14,.27,-.1],[.07,.46,.12],(900,3));from scipy.spatial import cKDTree;KT=cKDTree(g);ton=r.uniform(-.07,.07,900)
def lt(a):
    def tex(i,X,N,v):
        v=v*.72
        if a==0:return v,O.P_['liver']
        d,ii=KT.query(X.reshape(-1,3),k=2);w=(d[:,1]-d[:,0]).reshape(H_,W_);n=vn(X,60.,4);gy,gx=np.gradient(gaussian_filter(np.clip(w,0,.012)*80,.7));v=v+a*(ton[ii[:,0]].reshape(H_,W_)-.28*(gx*.9+gy*1.2));p=O.P_['liver'][np.clip(np.floor(np.clip(v,0,.999)*11+bb(H_,W_)*.75),0,10).astype(int)];s=(w<.0042*a*(1+.6*n))|(n>1.35-.35*a);q=SC[np.clip(np.floor(np.clip(v*.95+.30,0,.999)*9+bb(H_,W_)*.75),0,8).astype(int)]
        return v,np.where(s[...,None],q,p).astype(np.uint8)
    return tex
o['liv']=[scene([(cat(LIVM),P_['liver'],.10)],**A,aol=.03,aon=16,tex=lt(a)) for a in(0,.5,1.)]
o['gut']=scene([(cat(G('hra/colon.glb')),P_['colon'],.05),(cat(G('hra/sbowel.glb')),P_['gut'],.08),(STO,P_['inflamed'],.05),(cat(G('hra/spleen.glb')),P_['spleen'],.08)],**A,aol=.03,aon=16)
o['eso']=scene([(ESO0,P_['gut'],.08)],**A,aol=.02,aon=12)
o['pv']=scene([(cat(G(BV,'VH_M_(hepatic_portal_vein|portal_vein|right_branch_of_portal|left_branch_of_portal|splenic_vein|superior_mesenteric_vein|inferior_mesenteric_vein)')),VN,.13)],**A,aol=.015,aon=14)
o['hv']=scene([(cat(G(BV,'(middle|left|right)_hepatic_vein|inferior_vena_cava')),VN,.10)],**A,aol=.015,aon=10)
DT=CubicSpline(np.linspace(0,1,7),[(.000,.343,.030),(.012,.350,.050),(.026,.366,.056),(.030,.386,.050),(.020,.404,.034),(.010,.424,.014),(.004,.442,.004)])
def eso_v(ph,k,am):
    u=np.linspace(.90,.55,60);return CubicSpline(np.linspace(0,1,60),np.array([ES(x)+np.array([am*math.sin(ph+17*(x-.5)*k),0,.0085]) for x in u]))
EV=[eso_v(0,2.6,.0065),eso_v(2.2,2.2,.0070),eso_v(4.2,3.0,.0060)]
o['det']=[scene([(cat([sweep(DT,lambda u:(q,q))]+[sweep(e,lambda u:(q*(1.0-.75*u)*(1+.35*math.sin(u*31+j)),)*2) for j,e in enumerate(EV)]),VN,.13)],**A,aol=.01,aon=12) for q in(.0016,.0030,.0046)]
o={k:([{a:d[a] for a in('im','m')} for d in q] if isinstance(q,list) else {a:q[a] for a in('im','m')}) for k,q in o.items()}
cl_=lambda f:np.array([[*m.vertices.mean(0)] for m in f])
SM=np.array([(.014,.140,.05),(.012,.18,.055),(.008,.22,.058),(.0,.26,.05),(-.004,.30,.04),(-.002,.335,.03)])
m=G(BV,'superior_mesenteric_vein')[0].vertices;SM=np.array([m[np.abs(m[:,1]-y)<.006].mean(0) for y in np.linspace(.142,.333,14)])
m=G(BV,'inferior_mesenteric_vein')[0].vertices;IM=np.array([m[np.abs(m[:,1]-y)<.006].mean(0) for y in np.linspace(.167,.334,12)])
m=G(BV,'splenic_vein')[0].vertices;SV=np.array([m[np.abs(m[:,0]-x)<.004].mean(0) for x in np.linspace(.118,.004,14)])
m=G(BV,'^VH_M_portal_vein')[0].vertices;PV=np.array([m[np.abs(m[:,0]-x)<.004].mean(0) for x in np.linspace(.002,-.042,9)])
o['path']=dict(sm=px(np.r_[SM,PV]),im=px(np.r_[IM,PV]),sv=px(np.r_[SV,PV]),det=px(np.r_[DT(np.linspace(0,1,40)),EV[0](np.linspace(.12,1,40))]),det2=px(np.r_[DT(np.linspace(0,1,40)),EV[1](np.linspace(.12,1,40))]),eso=px(ES(np.linspace(0,1,60))))
pickle.dump(o,open(D_+'a/body.pkl','wb'),4);print(time.time()-T0)
z=np.zeros((H_,W_,3),np.uint8)+14;q=[]
def pt(a,d,k=1.):a[d['m']]=(d['im'][d['m']]*k).astype(np.uint8)
for j in(0,1,2):
    a=z.copy();pt(a,o['skin'],.6);pt(a,o['gut'],.6);pt(a,o['eso']);pt(a,o['liv'][j]);pt(a,o['pv']);pt(a,o['det'][j])
    if j==1:
        for p in o['path'].values():
            for b in p[::2]:cv2.circle(a,(int(b[0]),int(b[1])),1,(0,255,0),-1)
    q.append(a)
cv2.imwrite(D_+'t/body.png',cv2.resize(np.concatenate(q,1)[...,::-1],None,fx=2,fy=2,interpolation=0))
