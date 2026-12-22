import sys;sys.path.insert(0,'/home/claude/px/vid/pe')
from geochest import *
import organ,pickle,cv2
D='/home/claude/px/vid/pe/a/';BV='/home/claude/px/mesh/bv.glb';gf=gaussian_filter
P8=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def rp(v,p,d=.8):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+P8(h,w)*d),0,len(p)-1).astype(int)].astype(np.uint8)
# ---- x-ray
o=pickle.load(open(D+'xr.pkl','rb'));V=np.concatenate([np.asarray(m.vertices) for n,m in organ._load('lung') if re.search('(?i)segment',n)]);
L=[(n,m) for n,m in organ._load('lung') if re.search('(?i)segment',n)];mm=trimesh.util.concatenate([m for _,m in L])
def dep(R):I,t,N,P=cast(mm,R,np.array([0,.47,0]),.60,300,520);return np.where(t>=0,P[...,2],np.nan)
zf=dep(np.eye(3));zb=dep(np.diag([-1.,1,-1]))[:,::-1];lu=np.nan_to_num(zf+zb);lu=np.clip(lu,0,.25)
he=np.minimum(o['he'],.09);lu=np.maximum(0,lu-he*1.0)
mu=np.minimum(o['sk'],.24)*1.0-lu*.95-o['tr']*.8+.35*he+o['ao']*.5+1.7*np.minimum(o['rib'],.014)+gf(np.minimum(o['vert'],.03),(1.5,0))*1.0+o['br']*0
tree=pickle.load(open(D+'lungs.pkl','rb'))['tree'] if 0 else 0
r=np.random.default_rng(2);ves=np.zeros((520,300));
s=520/.60;px=lambda q:np.array([150+q[0]*s,260-(q[1]-.47)*s])
for n,m in organ._load('lung'):          # vessel markings follow the real branches
    if re.search('(?i)bronchus|posterior_basal$',n) and not re.search('(?i)cartil|segment|cartilage',n):
        v=np.asarray(m.vertices);x=np.round(150+v[:,0]*s).astype(int);y=np.round(260-(v[:,1]-.47)*s).astype(int);np.add.at(ves,(np.clip(y,0,519),np.clip(x,0,299)),1)
ves=gf(np.minimum(ves,6)/6,1.0);mu+=.030*ves
v=1-np.exp(-6.*np.clip(mu,0,1));b=o['sk']>.02;lo,hi=np.percentile(v[b],[1,99]);v=np.clip((v-lo)/(hi-lo),0,1)*b;v=v**1.45*.93+.05*b
im=rp(v,hx('020408 060d16 0e1a28 182a3c 263e54 385670 50728c 7090a8 92aec0 b6ccd8 d6e4ea f4fafc'),.9);pickle.dump(im,open(D+'xray.pkl','wb'))
# ---- CT
y=.522;S=300/.345;C_=(150,152);H_=300
def sec(f,rx,xor=False,fill=True,n_=None):
    M=np.zeros((H_,H_),np.uint8)
    for n,m in organ._load(f):
        if not re.search(rx,n):continue
        z=m.section([0,1,0],[0,y,0])
        if z is None:continue
        for e in z.discrete:
            q=np.stack([e[:,0]*S+C_[0],-(e[:,2]+.015)*S+C_[1]],1).round().astype(np.int32)
            if fill:cv2.fillPoly(M,[q],1)
            cv2.polylines(M,[q],True,1)
    return M>0
def lungsec():
    M=np.zeros((H_,H_),np.uint8);A=np.zeros_like(M)
    for n,m in L:
        g=trimesh.intersections.mesh_plane(m,[0,1,0],[0,y,0])
        if not len(g):continue
        M[:]=0
        for a,b in g:p=[(int(round(q[0]*S+C_[0])),int(round(-(q[2]+.015)*S+C_[1]))) for q in(a,b)];cv2.line(M,p[0],p[1],1,1)
        M2=cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((3,3)));f=np.zeros((H_+2,H_+2),np.uint8);z=M2.copy();cv2.floodFill(z,f,(0,0),2);A|=(z!=2).astype(np.uint8)
    return cv2.morphologyEx(A,cv2.MORPH_CLOSE,np.ones((5,5)))>0
H2='/home/claude/px/mesh/h2.glb';skin=sec('skinm','.');cl_=lambda M,k:cv2.morphologyEx(M.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((k,k)))>0
lung=None;bone=sec('cage','rib|clav|stern|vert');cart=sec('cage','cartf|disc');pa=sec(BV,'pulmonary_trunk|pulmonary_artery');aor=sec(BV,'aort');svc=sec(BV,'vena_cava');z_=cv2.morphologyEx(pa.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)));ff_=np.zeros((302,302),np.uint8);cv2.floodFill(z_,ff_,(0,0),2);pa=(z_!=2)
def br_(im,p,a,l,w,k):
    q=(p[0]+l*np.cos(a),p[1]+l*np.sin(a));cv2.line(im,tuple(int(round(i)) for i in p),tuple(int(round(i)) for i in q),1,max(1,int(round(w))))
    if k:
        for d in(-.42,.38):br_(im,q,a+d+r.uniform(-.15,.15),l*r.uniform(.66,.86),w*.68,k-1)
bt=np.zeros((300,300),np.uint8)
for p,a,l,w in(((131,149),2.75,17,6),((131,147),3.6,17,5),((132,152),2.0,18,5),((190,152),.35,17,6),((190,148),-.6,17,5),((190,157),1.2,17,5)):br_(bt,p,a,l,w,3)
bt=bt>0;pv=sec(BV,'pulmonary_vein');la=sec(H2,'atrium|ventric');br=sec('bronchus','(?i)main_bronchus$')|sec('lung','(?i)(intermediate|lobar)_bronchus');tree=sec('lung','(?i)(anterior|posterior|superior|apical|lateral|basal|lingul|medial).*bronchus$')
Y,X=np.mgrid[0:H_,0:H_].astype(float);n=noise_=gf(r.standard_normal((H_,H_)),1.2);n/=n.std();n2=gf(r.standard_normal((H_,H_)),5);n2/=n2.std()
ds=cv2.distanceTransform(skin.astype(np.uint8),cv2.DIST_L2,5);v=np.full((H_,H_),.02);v[skin]=.30+.02*n[skin];k=skin&(ds>7);v[k]=(.46+.03*n+.05*(np.sin((X*.5+Y*.9)*.35+n2)>.6))[k];v[skin&(ds<2)]=.52
# chest cavity: inside the ribs
hull=cv2.convexHull(np.argwhere(bone)[:,::-1].astype(np.int32));cav=np.zeros((H_,H_),np.uint8);cv2.fillPoly(cav,[hull],1);cav=cv2.erode(cav,np.ones((9,9)))>0
core=aor|svc|la|pv|cl_(br,5)
pm=pa.copy();pm[:,:128]=0;pm[:,182:]=0;core|=pm
md=cv2.dilate(cl_(core,33).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0
sp=cv2.dilate(bone.astype(np.uint8),np.ones((7,7)))>0;yy=int(np.argwhere(bone&(np.abs(X-150)<6))[:,0].min());st=np.abs(X-150)<9+4*np.sin(Y/9);st&=(Y>yy)&(Y<215);md|=st|(sp)|((np.hypot((X-150)/24,(Y-205)/20)<1))
rim=gf(cav.astype(float),3)>.5;lung=rim&~(gf(md.astype(float),2)>.5);med=rim&~lung;v[med]=(.37+.03*n)[med];v[lung&cav|lung]=(.10+.025*n+.02*n2)[lung]
dots=np.zeros((H_,H_));P=np.argwhere(cv2.erode(lung.astype(np.uint8),np.ones((5,5)))>0)
for i in range(260):
    q=P[r.integers(len(P))];c=np.hypot(q[1]-150,q[0]-150);cv2.circle(dots,(int(q[1]),int(q[0])),0 if c>70 or i%3 else 1,float(r.uniform(.3,.55)),-1)
v=np.maximum(v,dots*lung);t=cv2.dilate(tree.astype(np.uint8),np.ones((2,2)))>0;v[t&lung]=.72
v[bt]=.88;v[la]=(.60+.02*n)[la];v[pv]=.62;v[svc]=.80;v[aor]=.70;v[br]=.03;e=(cv2.dilate(br.astype(np.uint8),np.ones((3,3)))>0)&~br;v[e]=.45
v[cart]=.55;v[bone]=(.86+.05*n)[bone];be=cv2.distanceTransform(bone.astype(np.uint8),cv2.DIST_L2,3);v[bone&(be<2)]=.97;v[bone&(be>5)]=(.74+.05*n)[bone&(be>5)]
v[pa]=.96;pick=np.argwhere(pa);xr=pick[:,1].min();cv2.imwrite('/tmp/pe/pa.png',pa.astype(np.uint8)*255)
PLN=[(164,104),(166,114),(160,127),(148,134),(134,137),(124,143)];lum=np.zeros((300,300),np.uint8);cv2.polylines(lum,[np.array(PLN,np.int32)],False,1,12);v[lum>0]=.97;cv2.circle(lum,(126,122),7,2,-1);v[lum==2]=.78;v[aor]=.70
pl=np.zeros((300,300),np.uint8);cv2.polylines(pl,[np.array([(151,132),(144,135),(134,137),(127,141),(121,146)],np.int32)],False,1,6);pl=pl>0;v[pl]=(.36+.05*n)[pl]
im0=rp(v,hx('020306 0a0e14 151b24 222a36 323c4a 465262 5e6c7c 7a8898 98a6b4 b6c2cc d4dce2 f4f8fa'),.7)
pickle.dump(dict(im=im0,v=v,pa=pa,lung=lung,bt=bt,plug=pl),open(D+'ctim.pkl','wb'));print(xr,pick.min(0),pick.max(0))
G=np.zeros((520,602,3),np.uint8);G[:,:300]=im;G[100:400,302:602]=im0;cv2.imwrite('/tmp/pe/x.png',cv2.resize(G[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
