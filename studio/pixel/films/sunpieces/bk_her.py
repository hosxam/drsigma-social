"""her: cobalt scarf, white tunic. top-down on the towel, portrait, glass body with organs"""
import geope
from geope import *
from facepe import paint
import time;t0=time.time();A_='/home/claude/px/vid/sunpieces/a/'
CB=hx('060a2a 0c1650 162678 20389c 2e50be 4a70d6 7094e6 9cb8f2 c8d8fa ecf2fe ffffff')
WT_=hx('2c2a48 4c4a70 74729a 9c9cbe bcbedA d6daea e8ecf4 f4f6fa fcfdfe ffffff ffffff')
S2=hx('2a1210 4e221a 763828 9c5638 bc7450 d49270 e6b08e f2caac fae0c8 fff0e2 ffffff')
geope.TUc=hx('0a1030 14204c 20306a 304688 4460a4 6280bc 88a2d2 b0c4e4 d2def0 ecf2fa ffffff')
def shp(v,n):
    v=np.array(v,float)
    if n!='tunic':y=v[:,1];w=np.clip((y-.60)/.05,0,1);v[:,0]=(v[:,0]+.006)*(1-.045*w)-.006
    return v
def her(ext,cen,yaw=0,pitch=0,w=300,h=520,aon=16):
    d=fix(sprite([('skinf','.',S2,'skin'),('hijab','.',CB,'x'),(D+'tunic.glb','.',WT_,'skin',drape)],w,h,ext=ext,cen=cen,yaw=yaw,pitch=pitch,aon=aon,deform=lambda v,n:shp(hijab(v,n),n)))
    P=d['P'].astype(float).copy();P[...,0]=(P[...,0]+.006)/.955-.006
    return dict(im=d['im'],m=d['m'],face=d['face'],P=P.astype(np.float32),view=d['view'])
if __name__=='__main__':
    o=dict(top=her(.64,(-.004,.60,0)),near=her(.42,(-.004,.672,0)),big=her(.235,(-.004,.735,0)),turn=her(.42,(-.004,.672,0),-12,1));print(time.time()-t0)
    pickle.dump(o,open(A_+'face.pkl','wb'));I=[]
    for k,q in o.items():
        a=paint(q['im'],q['P'],q['face'],.0 if k=='top' else .95,.0 if k=='top' else .4,(0,0),1,0,.1);a[~q['m']]=(220,190,130);I+=[a]
    cv2.imwrite('/home/claude/px/vid/sunpieces/t/face.png',np.concatenate(I,1)[...,::-1])
