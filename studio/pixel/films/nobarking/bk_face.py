"""faces close: her (rose scarf, navy pyjamas); the ward nurse on the phone (navy scarf, mint scrubs)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/nobarking')
import geope
from geope import *
from facepe import paint
import time,pickle,trimesh;t0=time.time();HERE='/home/claude/px/vid/nobarking/';A_=HERE+'a/'
SK=hx('34150f 5a2a1e 7e402c a25c40 be7a54 d6966c e8b086 f4c8a2 fcdebe fff0dc ffffff');SKA=hx('240e0a 42201a 603426 804c36 9e664a ba8262 d09c7a e2b696 f2d0b6 fce8d6 ffffff')
ROS=hx('30081c 50122c 74203e 983454 b84e6a d06c80 e28c98 f0aeb2 f8cecc fee8e2 ffffff');NAV=hx('080c24 101838 1a2650 26386c 364c88 4a64a2 6480b8 86a0cc aec2e0 d4e0f0 f6faff');MNT=hx('16343a 20484c 2e6062 40797a 569290 70aaa4 8cc0b6 aad4c8 c8e6da e4f4ea f8fdf8')
def shp(v,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.05*w)-.006
    return v
def _tun():
    m=[x for _,x in load(D+'tunic.glb')][0];m=trimesh.Trimesh(drape(np.asarray(m.vertices,float)),m.faces,process=True);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=24);v=m.vertices.copy()
    v[:,2]+=.0032*np.sin(v[:,0]*85+2.2*np.sin(v[:,1]*13))*np.clip((.60-v[:,1])*5,0,1)*(v[:,2]>-.02);return trimesh.Trimesh(v,m.faces,process=False)
O._C['tun']=[('tunic',_tun())]
def bust(sk,hj,dr,un,aon=14,**k):
    geope.TUc=un;d=fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),('tun','.',dr,'cloth')],300,520,aon=aon,deform=lambda v,n:shp(hijab(v,n),n),**k));P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.95-.006;return dict(im=d['im'],m=d['m'],face=d['face'],P=P)
def looks(b,L):return [paint(b['im'],b['P'],b['face'],**kw) for kw in L]
n=5 if 'q' in sys.argv else 16;o={}
b=bust(SK,ROS,NAV,ROS,n,yaw=12,pitch=2,ext=.43,cen=(-.004,.714,0))
o['her']=dict(L=looks(b,[dict(o=.95,worry=.9,flush=.4),dict(o=.05,worry=.9,flush=.4),dict(o=.9,worry=.9,flush=.4,gaze=(-.16,-.04)),dict(o=.8,worry=.3,smile=.35,flush=.25),dict(o=.8,worry=.7,flush=.7,gaze=(0,-.12)),dict(o=.05,worry=.3,smile=.35,flush=.25)]),m=b['m'])
a=bust(SKA,NAV,MNT,NAV,n,yaw=-20,pitch=2,ext=.56,cen=(.0,.665,0));o['nur']=dict(L=looks(a,[dict(o=.85),dict(o=.05),dict(o=.8,gaze=(.12,-.06),smile=.1)]),m=a['m'])
if n>5:pickle.dump(o,open(A_+'face.pkl','wb'))
R=[]
for k in o:
    for i in o[k]['L'][:4]:q=i.copy();q[~o[k]['m']]=(250,220,150);R.append(q)
cv2.imwrite(HERE+'t/face.png',np.concatenate(R,1)[...,::-1]);print(time.time()-t0)
