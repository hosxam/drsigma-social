"""from the front, at true scale: two real kidneys, their tubes, the bladder filling below"""
from an import *
from scipy.interpolate import CubicSpline
def spl(p,n=60):p=np.array(p,float);u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];return CubicSpline(u,p)(np.linspace(0,u[-1],n))
KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff')
UL=spl([(.060,.302,-.018),(.047,.288,-.010),(.043,.25,-.006),(.038,.20,.002),(.040,.12,-.012),(.044,.05,-.030),(.018,.030,-.016)]);UR_=spl([(-.052,.290,.002),(-.044,.276,.004),(-.040,.24,.004),(-.036,.20,.006),(-.040,.12,-.010),(-.044,.05,-.030),(-.018,.030,-.016)])
CF=dict(cen=(.004,.12,0),ext=.62,w=300,h=520,yaw=0,pitch=0,aol=.03,aon=16)
O._C['ur']=[('ur',trimesh.util.concatenate([loft(UL,.0034),loft(UR_,.0034)]))];g=gland(1.);O._C['pro']=[('pro',g)];O._C['pp']=[('pp',loft(curve([(0,-.02,-.004),(0,-.046,-.002)]),.0052))]
AMB=hx('3a1408 6a2c0c 984a14 c26c22 e09038 f2b45a fcd288 ffe8b4 fff6dc ffffff ffffff')
t=time.time();fr=[]
base=sprite([('k1.glb','capsule',KID,'lobe'),('kr.glb','capsule',KID,'lobe'),('ur','.',hx('4a1a1c 743434 a05448 c4785c dc9a78 ecba98 f6d4b8 fce8d4 fff6ec ffffff ffffff'),'tube')],**CF)
for i in range(16):
    s=.35+.65*i/15;m=trimesh.Trimesh(morph(s),RAWB.faces,process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=4,volume_constraint=False);m.vertices=m.vertices*np.array([1,1,1]);v=m.vertices;n=m.vertex_normals;sg=((v-v.mean(0))*n).sum(1)
    c=m.triangles_center;fn=m.face_normals;f=m.faces.copy();k=((c-v.mean(0))*fn).sum(1)<0;f[k]=f[k][:,::-1];m=trimesh.Trimesh(v,f);O._C['bf']=[('bf',m)]
    d=sprite([('bf','.',BLP,'lobe'),('pro','.',PR,'lobe'),('pp','.',BLP,'tube')],**CF);fr.append(dict(im=d['im'],m=d['m']))
pt=lambda P:np.stack(base['pix'](P),1)
pickle.dump(dict(base=dict(im=base['im'],m=base['m']),fr=fr,ul=pt(UL),ur=pt(UR_)),open(HERE+'a/kid.pkl','wb'));L=[]
for i in(0,8,15):
    a=np.zeros((520,300,3),np.uint8)+25;a[base['m']]=base['im'][base['m']];a[fr[i]['m']]=fr[i]['im'][fr[i]['m']];L.append(a)
cv2.imwrite(HERE+'w/kid.png',np.concatenate(L,1)[...,::-1]);print(time.time()-t)
