"""her face close: saffron scarf, jade gown"""
import sys;sys.path.insert(0,'/home/claude/px/vid/loosetile')
import geope
from geope import *
from facepe import paint
import time,pickle,trimesh;t0=time.time();HERE='/home/claude/px/vid/loosetile/';A_=HERE+'a/'
SK=hx('34150f 5a2a1e 7e402c a25c40 be7a54 d6966c e8b086 f4c8a2 fcdebe fff0dc ffffff')
SAF=hx('3c1c04 643206 8c4c0a b46a10 d48a1c eaa834 f6c254 fcd880 feeab0 fff6da ffffff');JADE=hx('0c2e2a 16463e 226054 327c6c 4a9886 68b2a0 8ecab8 b2ded0 d2eee4 ecfaf6 ffffff')
def shp(v,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.05*w)-.006
    return v
def _tun():
    m=[x for _,x in load(D+'tunic.glb')][0];m=trimesh.Trimesh(drape(np.asarray(m.vertices,float)),m.faces,process=True);k=np.abs(m.vertices[:,0])<.30;trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=24);v=m.vertices.copy()
    v[:,2]+=.0032*np.sin(v[:,0]*85+2.2*np.sin(v[:,1]*13))*np.clip((.60-v[:,1])*5,0,1)*(v[:,2]>-.02);return trimesh.Trimesh(v,m.faces,process=False)
O._C['tun']=[('tunic',_tun())]
def bust(sk,hj,dr,un,aon=14,**k):
    geope.TUc=un;d=fix(sprite([('skinf','.',sk,'skin'),('hijab','.',hj,'x'),('tun','.',dr,'cloth')],300,520,aon=aon,deform=lambda v,n:shp(hijab(v,n),n),**k));P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.95-.006;return dict(im=d['im'],m=d['m'],face=d['face'],P=P)
if __name__=='__main__':
    n=5 if 'q' in sys.argv else 16
    b=bust(SK,SAF,JADE,SAF,n,yaw=16,pitch=3,ext=.42,cen=(-.004,.716,0))
    L=[dict(o=.95,worry=1.,pale=.15),dict(o=.95,worry=1.,pale=.55,gaze=(-.12,-.05)),dict(o=.07,worry=1.,pale=.55),dict(o=.45,worry=1.,pale=.6,gaze=(-.1,-.1)),dict(o=.06,worry=1.,pale=.2)]
    o=dict(L=[paint(b['im'],b['P'],b['face'],**kw) for kw in L],m=b['m']);pickle.dump(o,open(A_+'face.pkl','wb'));R=[]
    for i in o['L']:q=i.copy();q[~o['m']]=(60,70,150);R.append(q)
    cv2.imwrite(HERE+'t/face.png',np.concatenate(R,1)[...,::-1]);print(time.time()-t0)
