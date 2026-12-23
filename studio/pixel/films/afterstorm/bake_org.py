"""one map of her: aorta, both kidneys, liver, brain, all from the atlas in one body frame, on one tall sheet; plus close kidney, liver, brain"""
import sys;sys.path.insert(0,'/home/claude/px/mesh');sys.path.insert(0,'/home/claude/px')
from organ import *
import time;D='/home/claude/px/vid/afterstorm/';M='/home/claude/px/mesh/';t0=time.time()
KID=hx('1e0810 40101c 641c28 8a2c34 ae4240 c85c50 dc7c68 eca088 f8c4aa ffe4d0 ffffff')
AR='descending_aorta|ascending_aorta|aortic_arch|renal_artery|carotid|celiac|hepatic_artery|brachioceph.*artery|subclavian_artery|common_iliac_artery|external_iliac_artery|internal_iliac_artery'
VE='inferior_vena|superior_vena|renal_vein|hepatic_vein|jugular'
names_=[n for n,_ in __import__('organ')._load(M+'bv.glb')];print([n for n in names_ if 'iliac' in n or 'carot' in n or 'jugul' in n or 'cereb' in n or 'vertebral' in n])
cut=lambda d:{k:v for k,v in d.items() if k in('im','m','view','pid','names')}
o={}
S=dict(w=300,h=1090,ext=1090/1050.,cen=(-.004,.445,0),yaw=0,pitch=0,aon=18)
K=[(M+'k1.glb','capsule|outer_cortex|hilum',KID,'wet'),(M+'kr.glb','capsule|outer_cortex|hilum',KID,'wet')]
o['ves']=cut(sprite([(M+'bv.glb',VE,'vein','tube'),(M+'bv.glb',AR,'artery','tube')],**S))
o['kid']=cut(sprite(K,**S));o['liv']=cut(sprite([('liver','.','liver','wet')],**S));o['brn']=cut(sprite([('brain','.','brain','brain')],**dict(S,yaw=0)));print(time.time()-t0,flush=True)
o['bfront']=cut(sprite([('brain','.','brain','brain')],w=300,h=330,ext=.205,cen=(-.004,.818,0),yaw=-28,pitch=8,aon=20))
o['bside']=cut(sprite([('brain','.','brain','brain')],w=300,h=300,ext=.186,cen=(-.004,.815,-.005),yaw=62,pitch=6,aon=20))
pickle.dump(o,open(D+'a/org.pkl','wb'));print(time.time()-t0)
a=np.zeros((1090,300,3),np.uint8)+np.array([24,30,60],np.uint8)
for k in('ves','kid','liv','brn'):a[o[k]['m']]=o[k]['im'][o[k]['m']]
b=np.zeros((1090,600,3),np.uint8);b[:330,:300]=o['bfront']['im'];b[340:640,:300]=o['bside']['im'];b[:,300:]=a
cv2.imwrite(D+'t/org.png',b[...,::-1])
