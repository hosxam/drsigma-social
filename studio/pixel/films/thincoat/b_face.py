"""her face from the front, 70, pale aqua scarf"""
import sys;sys.path.insert(0,'/home/claude/px/vid/thincoat')
import geope
from geope import *
_s=open('/home/claude/px/vid/thincoat/face0.py').read()
import math,time;t0=time.time();A_='/home/claude/px/vid/thincoat/a/'
exec(_s[_s.index('def shp('):_s.index('def face(')])
AQ=hx('2c3a44 465864 647884 8298a2 a0b4bc bccdd2 d2dfe2 e4edee f1f6f6 fafcfc ffffff');IND=hx('08082a 101044 1a1a60 26267c 343498 4444b2 585ac8 7072da 8a8ee8 a6acf4 c4ccfc');UN=hx('0a1440 12205c 1e327c 2e489a 4260b4 5c7cc8 7a98d8 9ab4e6 bccff2 dce8fa f6faff');S1=hx('341a14 5a3024 82483a a66650 c28268 d69e82 e6b89c f2d0b8 fae4d2 fff4e8 ffffff')
geope.TUc=UN;g=shp(True)
def face(yaw,pitch=0,ext=.42,cen=(-.004,.672,0)):
    d=fix(sprite([('skinf','.',S1,'skin'),('hijab','.',AQ,'x'),(D+'tunic.glb','.',IND,'skin',drape)],300,520,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=16,deform=lambda v,n:g(hijab(v,n),n)));return dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),view=d['view'])
o=dict(F=face(7,2),T=face(-16,6));pickle.dump(o,open(A_+'face.pkl','wb'));print(time.time()-t0)
from facepe import paint
from face0 import age
I=[]
for q in o.values():a=paint(q['im'],q['P'],q['face'],.8,.3,(0,0),1,0,0);a=age(a,q['P'],q['face']);a[~q['m']]=(200,130,130);I.append(a)
cv2.imwrite('/home/claude/px/vid/thincoat/t/face.png',np.concatenate(I,1)[...,::-1])
