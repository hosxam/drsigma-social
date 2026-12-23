"""close-ups of her face: front, turned, side (for the ear) ; brain and bladder, lungs with an infected corner"""
import sys;sys.path.insert(0,'/home/claude/px/vid/flickerlamp')
import geope
from geope import *
_s=open('/home/claude/px/vid/flickerlamp/face0.py').read()
import math,time;t0=time.time();A_='/home/claude/px/vid/flickerlamp/a/'
exec(_s[_s.index('def shp('):_s.index('def face(')])
LAV=hx('1c1830 302a4c 48406c 62588c 7e74a8 9a90c0 b4acd2 cac4e0 dedaec f0eef6 ffffff');MO=hx('2c0814 460e1e 62162a 7e2236 9a3444 b44e58 cc7074 e09a96 f2c6be ffece6');UN=hx('140c24 221638 34244e 483466 5e4880 765e98 9078b0 aa96c6 c6b6da e2d8ee f6f2fa');S1=hx('341a14 5a3024 82483a a66650 c28268 d69e82 e6b89c f2d0b8 fae4d2 fff4e8 ffffff')
def face(yaw,pitch=0,ext=.42,cen=(-.004,.672,0)):
    geope.TUc=UN;g=shp(True);d=fix(sprite([('skinf','.',S1,'skin'),('hijab','.',LAV,'x'),(D+'tunic.glb','.',MO,'skin',drape)],300,520,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=16,deform=lambda v,n:g(hijab(v,n),n)))
    return dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),view=d['view'])
if __name__=='__main__':
    o=dict(F=face(-6,2),L=face(24,8),S=face(-52,2));print(time.time()-t0,flush=True)
    b=sprite([('bladder','.',hx('2a0c1c 4c1830 702a46 943f5c b45a74 cc7a8c dd9ca4 ecbdbe f8dcd6 fff2ea'),'wet')],220,220,ext=.13,cen=None or tuple(np.concatenate([np.asarray(m.vertices) for _,m in load('hra/bladder.glb')]).mean(0)),yaw=14,pitch=6,aon=18,aol=.02);o['blad']=dict(im=b['im'],m=b['m']);print(b['names'],b['m'].mean(),flush=True)
    # lungs: her chest, the right lower corner infected (image left)
    l=sprite([('trachea','.','cart','cartilage'),('lung','.','lung','lobe')],300,360,ext=.40,cen=(.005,.50,0),yaw=4,pitch=3,aon=18);P=l['P'].astype(float);nm=np.array(l['names']+['']);p=nm[l['pid']];print(sorted(set(p.ravel()))[:40])
    o['lung']=dict(im=l['im'],m=l['m'],P=P.astype(np.float32),tr=np.char.find(p.astype(str),'rach')>=0)
    pickle.dump(o,open(A_+'face.pkl','wb'));print(time.time()-t0)
    show([dict(im=q['im'],m=q['m']) for q in o.values()],'/home/claude/px/vid/flickerlamp/t/face.png',k=1.2,bg=(70,110,120))
