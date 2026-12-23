"""the patient: mustard hijab. front, and turned so the cheek in front of the ear shows; ear map for the see-through"""
import geope
from geope import *
from facepe import paint
import time;t0=time.time();A_='/home/claude/px/vid/curledhand/a/'
MU=hx('2c1406 4c260a 703c0e 965616 b87222 d08e34 e2aa50 f0c474 f8da9c fdecc6 fff8e6');PJ=hx('0c1430 142248 1e3462 2c4a80 3e629c 567eb6 749aca 96b4da b8cee8 dae6f4 f6faff');UN=hx('200c18 3a1628 542238 703048 8c425a a65a6e c07684 d6969c e8b8b8 f4d8d4 fcf0ec')
SK=hx('2e0f12 501e1c 78321f 9c4c38 bc6a4c d48862 e6a87e f2c49c fadcba fff0da ffffff')
def jaw(v,n):
    v=np.array(v,float)
    if n!='tunic':w=np.clip((v[:,1]-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.05*w)-.006
    return v
def face(yaw,wid=1.,pitch=0,ext=.42,cen=(-.004,.672,0)):
    geope.TUc=UN;geope.WID=wid;d=fix(sprite([('skinf','.',SK,'skin'),('hijab','.',MU,'x'),(D+'tunic.glb','.',PJ,'skin',drape)],300,520,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=16,deform=lambda v,n:jaw(hijab(v,n),n)))
    P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.95-.006;return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32),view=d['view'])
if __name__=='__main__':
    o=dict(F=face(-5),L=face(-36,1.24));pickle.dump(o,open(A_+'face.pkl','wb'));print(time.time()-t0);os.chdir('/home/claude/px')
    I=[]
    for q in o.values():
        a=paint(q['im'],q['P'],q['face'],.95,.6,(0,0),1,0,0,0,.1);a[~q['m']]=(150,180,190);I+=[a]
    cv2.imwrite('/home/claude/px/vid/curledhand/t/face.png',np.concatenate(I,1)[...,::-1])
