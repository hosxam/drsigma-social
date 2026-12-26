"""faces close: her (violet scarf, pale blue gown): tense, breathing out, smile, pale and sick. the anaesthetist (petrol scrubs and scarf), the obstetrician (white coat, plum scarf)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/luckyslice')
import geope
from geope import *
from facepe import paint
import time,pickle,trimesh;t0=time.time();HERE='/home/claude/px/vid/luckyslice/';A_=HERE+'a/'
SK=hx('34150f 5a2a1e 7e402c a25c40 be7a54 d6966c e8b086 f4c8a2 fcdebe fff0dc ffffff');SKA=hx('240e0a 42201a 603426 804c36 9e664a ba8262 d09c7a e2b696 f2d0b6 fce8d6 ffffff')
VIO=hx('12062a 200c40 32165c 46247a 5c3698 744eb2 8e6cc8 aa8eda c6b2e8 e0d4f4 f8f2ff');GOWN=hx('2a3c5a 44597a 627a9c 8299b8 a2b6ce bccde0 d2dfec e4ecf4 f2f6fa ffffff ffffff')
PET=hx('04161c 08262e 0c3a44 12525c 1c6c74 2e888c 4ca4a2 74c0b8 a2d8cc d0ece2 f4fcf8');PLM=hx('1c0616 340e28 4e1a3c 6a2a52 863e68 a2587e ba7696 d098b0 e2bccc f0dce6 fffaff');COAT=hx('38405a 565e7a 767e98 949cb2 b0b6c8 c8cedA dce0e8 ecEEf2 f8f8fa ffffff ffffff'.lower())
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
def looks(b,L):return [paint(b['im'],b['P'],b['face'],**kw) for kw in L]
if __name__=='__main__':
    n=5 if 'q' in sys.argv else 16;o={}
    b=bust(SK,VIO,GOWN,VIO,n,yaw=-10,pitch=2,ext=.44,cen=(-.004,.712,0))
    L=[dict(o=.05,worry=1.,smile=0.),dict(o=.05,worry=.2,smile=.4),dict(o=.55,worry=0,smile=.9,flush=.25),dict(o=.85,worry=0,smile=1.,flush=.3),dict(o=.06,worry=0,smile=1.,flush=.3)]
    b2=bust(SK,VIO,GOWN,VIO,n,yaw=14,pitch=-3,ext=.42,cen=(-.004,.716,0));S=[dict(o=.9,worry=1.,pale=.2,gaze=(-.1,0)),dict(o=.82,worry=1.,pale=.9,gaze=(-.1,-.05)),dict(o=.5,worry=1.,pale=1.,gaze=(-.1,-.1)),dict(o=.05,worry=1.,pale=1.)]
    o['her']=dict(L=looks(b,L),m=b['m']);o['sick']=dict(L=looks(b2,S),m=b2['m'])
    a=bust(SKA,PET,PET,PET[1:],n,yaw=22,pitch=2,ext=.56,cen=(.0,.655,0));o['ana']=dict(L=looks(a,[dict(o=.72,gaze=(.10,-.06),smile=.35),dict(o=.05,smile=.35),dict(o=.9,gaze=(.10,-.10),smile=.3)]),m=a['m'])
    a=bust(SKW:=SK,PLM,COAT,PLM,n,yaw=-16,pitch=2,ext=.56,cen=(.0,.655,0));o['obs']=dict(L=looks(a,[dict(o=.78,smile=.2),dict(o=.05,smile=.2)]),m=a['m'])
    if n>5:pickle.dump(o,open(A_+'face.pkl','wb'))
    R=[]
    for k in o:
        for i in o[k]['L'][:3 if k=='her' else 2]:q=i.copy();q[~o[k]['m']]=(250,220,150);R.append(q)
    cv2.imwrite(HERE+'t/face.png',np.concatenate(R,1)[...,::-1]);print(time.time()-t0)
