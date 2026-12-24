"""her face from the front"""
import sys;sys.path.insert(0,'/home/claude/px/vid/seenflames')
import geope
from geope import *
from facepe import paint
A_='/home/claude/px/vid/seenflames/a/'
HJ_=hx('3a3a4c 5c5a6c 84808e a8a2aa c8c0c0 e0d8d2 f0e9e0 f9f4ec ffffff ffffff ffffff');DR=hx('22040e 40081a 640e28 8c1636 b02444 cc3c56 e05e70 ee8890 f8b2b2 fdd8d4 fff2ee');UN=HJ_
SKW=P_['skin']
def jaw(v,k,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1+(k-1)*w)-.006
    return v
k=1.0;geope.TUc=UN;o={}
d=fix(sprite([('skinf','.',SKW,'skin'),('hijab','.',HJ_,'x'),(D+'tunic.glb','.',DR,'skin',drape)],300,520,ext=.42,cen=(-.004,.672,0),yaw=-5,pitch=0,aon=16,deform=lambda v,n:jaw(hijab(v,n),k,n)));o=dict(im=d['im'],m=d['m'],face=d['face'],P=d['P'].astype(np.float32),kx=k);pickle.dump(o,open(A_+'face.pkl','wb'))
show([dict(im=paint(o['im'],o['P'],o['face'],a,b,g,1,0,c,0,.12).astype(np.uint8),m=o['m']) for a,b,g,c in((1,.7,(0,0),0),(.9,1.,(0,-1),0),(1.,0,(0,0),.8))],'/home/claude/px/vid/seenflames/t/face.png',k=1.6,bg=(30,40,80))
