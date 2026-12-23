"""upright chest film from the real meshes (path lengths), diaphragm domes redrawn convex upwards; one with free air under the right dome, one without"""
import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
from geochest import *
import organ,pickle,cv2
D='/home/claude/px/vid/pe/a/';AA='/home/claude/px/vid/woodenbelly/a/';gf=gaussian_filter
P8=np.tile(B8,(66,38))[:520,:300]
rp=lambda v,p:p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+P8*.9),0,len(p)-1).astype(int)].astype(np.uint8)
o=pickle.load(open(D+'xr.pkl','rb'));mm=trimesh.util.concatenate([m for n,m in organ._load('lung') if re.search('(?i)segment',n)])
def dep(R):I,t,N,P=cast(mm,R,np.array([0,.47,0]),.60,300,520);return np.where(t>=0,P[...,2],np.nan)
lu=np.clip(np.nan_to_num(dep(np.eye(3))+dep(np.diag([-1.,1,-1]))[:,::-1]),0,.25);Y,X=np.mgrid[0:520,0:300].astype(float);x=X[0]
R_=np.interp(x,[0,40,46,54,66,80,95,110,124,136,146,300],[330,322,314,302,290,283,280,281,285,290,296,296]);L_=np.interp(x,[0,160,176,190,205,220,236,250,260,266,300],[298,298,296,295,295,297,302,311,321,330,340]);dome=gf(np.where(x<152,R_,L_),2.5);DY=Y-dome[None]
he=np.minimum(o['he'],.09)
# lung fills everything above the domes inside the chest outline
m0=lu>.004;side=np.zeros_like(m0)
lo=[(48,np.nonzero(m0[y,:150])[0]) for y in range(520)]
def edge_x(y,l):
    k=np.nonzero(m0[y,:150] if l else m0[y,150:])[0];return None if len(k)<4 else (k.min() if l else k.max()+150)
el=np.array([edge_x(y,1) if edge_x(y,1) is not None else np.nan for y in range(300)]);er=np.array([edge_x(y,0) if edge_x(y,0) is not None else np.nan for y in range(300)]);el0=np.nanmin(el[200:285]);er0=np.nanmax(er[200:285])
XL=np.interp(Y[:,0],[285,325],[el0,el0+1]);XR=np.interp(Y[:,0],[285,325],[er0,er0+2])
fill=(Y>262)&(DY<0)&(((X>XL[:,None])&(X<138))|((X<XR[:,None])&(X>176)));lu2=np.where(DY<0,lu,0);t=np.clip(-DY/26,0,1)*.13+.03;lu2=np.where(fill,np.maximum(lu2,t),lu2);w=gf(((Y>240)&(Y<330)).astype(float),(8,0));lu2=np.where(DY<0,lu2*(1-w)+gf(lu2,2.)*w,0)
lu2=np.maximum(0,lu2-he)
r=np.random.default_rng(2);ves=np.zeros((520,300));s=520/.60
for n,m in organ._load('lung'):
    if re.search('(?i)bronchus|posterior_basal$',n) and not re.search('(?i)cartil|segment|cartilage',n):
        v=np.asarray(m.vertices);a=np.round(150+v[:,0]*s).astype(int);b=np.round(260-(v[:,1]-.47)*s).astype(int);np.add.at(ves,(np.clip(b,0,519),np.clip(a,0,299)),1)
ves=gf(np.minimum(ves,6)/6,1.)*(DY<0);out={}
tx=np.clip(1-((x-93)/43.)**2,0,1)**.6*8.5;air_=(DY>=1.6)&(DY<1.6+tx[None])&(tx[None]>.8)
for k in('clear','air'):
    mu=np.minimum(o['sk'],.24)-lu2*.95-o['tr']*.8+.35*he*(DY<14)+o['ao']*.5+1.7*np.minimum(o['rib'],.014)+gf(np.minimum(o['vert'],.03),(1.5,0))+.030*ves
    if k=='clear':v0=1-np.exp(-6.*np.clip(mu,0,1));b=o['sk']>.02;l_,h_=np.percentile(v0[b],[1,99])
    v=1-np.exp(-6.*np.clip(mu,0,1));v=np.clip((v-l_)/(h_-l_),0,1)*b;v=v**1.45*.93+.05*b
    ln=np.exp(-(DY/1.3)**2)*(((X>XL[:,None])&(X<140))|((X>188)&(X<XR[:,None])));v=np.maximum(v,ln*(.86 if k=='air' else .80))
    if k=='air':v=np.where(air_,.13+.10*noise_ if 0 else .15+.05*np.clip((DY-1.6)/8,0,1),v);e=(DY>=1.6+tx[None])&(DY<3.4+tx[None])&(tx[None]>.8);v=np.where(e,np.maximum(v,.88),v)
    out[k]=rp(v,hx('020408 07110f 0f1f1c 1a302b 28463e 3b6055 547c6f 73998a 95b5a6 b8d0c3 d8e7dd f6fcf6'))
out.update(air=out['air'],mask=air_,dome=dome,tx=tx);pickle.dump(out,open(AA+'xray.pkl','wb'));cv2.imwrite('/home/claude/px/vid/woodenbelly/t/x.png',cv2.resize(np.concatenate([out['air'],out['clear']],1)[150:420,:,::-1],None,fx=2,fy=2,interpolation=0))
