"""lungs with artery tree; synthetic chest x-ray (true path length through the meshes); CT slice (true cross-section)"""
import sys,time,pickle;sys.path.insert(0,'/home/claude/px/vid/pe')
from geochest import *
import organ
D='/home/claude/px/vid/pe/a/';t0=time.time();BV='/home/claude/px/mesh/bv.glb'
PUL=hx('160a28 2a1546 402468 5a388a 7650a6 926ebe ae90d2 c8b2e2 dfd0f0 f2eafa ffffff');DEAD=hx('10121a 1c202c 2a3040 3a4254 4e576a 646e80 7e8896 9aa3ae b8c0c8 d6dce0 ffffff')
ART=hx('24060c 4a0c1a 7a1628 a8243a cc3c4a e25e60 f08680 f8aea2 fdd0c4 ffe8e0 ffffff')
c=dict(w=300,h=520,ext=.46,cen=(0,.505,0),yaw=0,pitch=0,aon=10)
def pk(d):return dict(im=d['im'],m=d['m'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float16),view=d['view'])
if 'names' in sys.argv:
    for n,m in organ._load('lung'):
        if 'cartil' not in n:print(n,m.bounds.round(2).tolist())
if 'lungs' in sys.argv:
    o={};LOW='(?i)right.*(lower|basal|superior(?!_lob)|inferior)'
    o['lung']=pk(sprite([('lung','(?i)segment','lung','lung')],**c));o['sick']=pk(sprite([('lung','(?i)segment',hx('12101c 221e2e 363244 4c485c 646074 7e7a8c 9894a4 b0adba c8c6d0 e0dee6 ffffff'),'lung')],**c));print(time.time()-t0,flush=True)
    T='(?i)bronchus|posterior_basal$';NO='(?i)cartil|segment'
    tree=[(n,m) for n,m in organ._load('lung') if re.search(T,n) and not re.search(NO,n)]
    fat=[(n,trimesh.Trimesh(np.asarray(m.vertices)+np.asarray(m.vertex_normals)*.0011,m.faces,process=False)) for n,m in tree];organ._C['tree']=fat
    o['names']=[(n,m.bounds) for n,m in fat]
    o['tree']=pk(sprite([('tree','.',ART,'wet'),(BV,'pulmonary_trunk|pulmonary_artery',ART,'wet')],**c));o['treedead']=pk(sprite([('tree','.',DEAD,'wet'),(BV,'pulmonary_trunk|pulmonary_artery',DEAD,'wet')],**c))
    o['air']=pk(sprite([('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')],**c));a,m,z=heartim(0,0,{k:v for k,v in c.items() if k!='aon'},s=0,pin=0,aon=6);o['heart']=dict(im=a,m=m)
    pickle.dump(o,open(D+'lungs.pkl','wb'));print('lungs',time.time()-t0,flush=True)
    G=[]
    for ks in(('lung','tree'),('sick','treedead')):
        im=np.full((520,300,3),16,np.uint8);[im.__setitem__(o[k]['m'],(o[k]['im'][o[k]['m']]*(.6 if k in('lung','sick') else 1)).astype(np.uint8)) for k in ks];G.append(im)
    cv2.imwrite('/tmp/pe/lu.png',np.concatenate(G,1)[...,::-1])
def rast(m,W_,H_,s,cx,cy,ss_=2):
    """signed path length of a closed mesh along z, per pixel (orthographic)"""
    S=s*ss_;w,h=W_*ss_,H_*ss_;V=np.asarray(m.vertices,float);F=np.asarray(m.faces);x=(V[:,0]-cx)*S+w/2;y=h/2-(V[:,1]-cy)*S;z=V[:,2];T=np.zeros(w*h);X=x[F];Y=y[F];Z=z[F];x0=np.floor(X.min(1)).astype(int);y0=np.floor(Y.min(1)).astype(int);n=np.maximum(np.ceil(X.max(1))-x0,np.ceil(Y.max(1))-y0).astype(int)+1
    d=(X[:,1]-X[:,0])*(Y[:,2]-Y[:,0])-(X[:,2]-X[:,0])*(Y[:,1]-Y[:,0]);good=np.abs(d)>1e-12
    lo=0
    for sz in(2,4,8,16,32,64,128,256,1024):
        k=np.flatnonzero(good&(n<=sz)&(n>lo));lo=sz
        for q in range(0,len(k),max(1,4000000//(sz*sz))):
            i=k[q:q+max(1,4000000//(sz*sz))];gy,gx=np.mgrid[0:sz,0:sz];px=x0[i][:,None]+gx.ravel()[None];py=y0[i][:,None]+gy.ravel()[None];fx,fy=px+.5031,py+.5017;D_=d[i][:,None]
            b=((fx-X[i,0:1])*(Y[i,2:3]-Y[i,0:1])-(X[i,2:3]-X[i,0:1])*(fy-Y[i,0:1]))/D_;c_=((X[i,1:2]-X[i,0:1])*(fy-Y[i,0:1])-(fx-X[i,0:1])*(Y[i,1:2]-Y[i,0:1]))/D_;a=1-b-c_;ins=(a>=0)&(b>=0)&(c_>=0)&(px>=0)&(px<w)&(py>=0)&(py<h);zz=a*Z[i,0:1]+b*Z[i,1:2]+c_*Z[i,2:3];np.add.at(T,(py*w+px)[ins],(-np.sign(D_)*zz)[ins])
    T=np.abs(T.reshape(h,w)) if True else T;return np.minimum(cv2.resize(T,(W_,H_),interpolation=cv2.INTER_AREA),.4)
if 'xray' in sys.argv:
    w,h=300,520;s=520/.60;cy=.47;P=lambda ms,cap=.4:sum(np.minimum(rast(m,w,h,s,0,cy),cap) for m in ms);G=lambda f,rx:[m for n,m in organ._load(f) if re.search(rx,n)]
    sk=P(G('skinm','.'));print('skin',sk.max(),time.time()-t0,flush=True);lu=P(G('lung','(?i)segment'),.2);print('lung',lu.max(),flush=True);rib=P(G('cage','rib|clav|stern'),.03);cart=P(G('cage','vert'),.05);he=P(G('/home/claude/px/mesh/h2.glb','ventric|atrium|septum'),.09);ao_=P(G(BV,'aort|vena_cava|brachioceph|pulmonary'),.03);br=P(G('lung','(?i)bronchus'),.01);tr=P(G('trachea','.'),.03);li=P(G('liver','lobe|seg'),.16);print(time.time()-t0,flush=True)
    pickle.dump(dict(sk=sk,lu=lu,rib=rib,vert=cart,he=he,ao=ao_,br=br,tr=tr,li=li),open(D+'xr.pkl','wb'))
if 'ct' in sys.argv:
    y0=.527;s=300/.40;o=[]
    def sec(f,rx,y=y0):
        M=np.zeros((300,300),np.uint8)
        for n,m in organ._load(f):
            if not re.search(rx,n):continue
            z=m.section([0,1,0],[0,y,0])
            if z is None:continue
            t=np.zeros_like(M)
            for e in z.discrete:cv2.fillPoly(q:=np.zeros_like(M),[np.stack([e[:,0]*s+150,-(e[:,2]+.02)*s+150],1).round().astype(np.int32)],1);t^=q
            M|=t
        return M>0
    for y in(.518,.522,.527,.532):o.append(dict(skin=sec('skinm','.',y),lung=sec('lung','(?i)segment',y),bone=sec('cage','rib|clav|stern|vert',y),cart=sec('cage','cartf|disc',y),art=sec(BV,'pulmonary_trunk|pulmonary_artery',y),aor=sec(BV,'aort',y),svc=sec(BV,'vena_cava',y),pv=sec(BV,'pulmonary_vein',y),la=sec('/home/claude/px/mesh/h2.glb','atrium|ventric',y),br=sec('lung','(?i)bronchus',y)|sec('bronchus','(?i)main_bronchus$',y),tree=sec('lung','(?i)(anterior|posterior|superior|apical|lateral|basal|lingul).*bronchus',y)))
    pickle.dump(o,open(D+'ct.pkl','wb'));R=[]
    for d in o:
        im=np.zeros((300,300,3),np.uint8)
        for k,cc in(('skin',(90,90,90)),('lung',(20,20,20)),('la',(150,120,120)),('cart',(120,120,150)),('bone',(230,230,230)),('art',(160,90,220)),('aor',(255,60,60)),('svc',(60,90,255)),('pv',(255,140,60)),('br',(0,255,255)),('tree',(0,255,0))):im[d[k]]=cc
        R.append(im)
    cv2.imwrite('/tmp/pe/ct.png',np.concatenate(R,1)[...,::-1]);print('ct',time.time()-t0)
