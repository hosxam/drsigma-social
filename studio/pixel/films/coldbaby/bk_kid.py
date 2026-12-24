"""older child, feverish and shouting (orange shirt)"""
import sys;sys.path.insert(0,'/home/claude/px/vid/silentshield')
import os,pickle,numpy as np,cv2;import kidm as K
hx=K.hx;K.SUITS['boy']=hx('0a1a4a 142e78 2048a8 3468d0 5a90ec 90b8f8 c4dcfe f0f8ff');K.TRIMS['boy']=hx('5a4a30 907c50 c4b078 e8d8a4 faf0cc ffffff')
o=[]
for j,cry,lid in((.0,.35,.55),(.10,.7,.6),(.22,1.0,.62),(.30,1.0,.66),(.36,1.05,.66)):
    K.JAW=j;K.SMILE=-.3;d=K.face_('boy',j,cry=cry,lid=lid,nod=-4,scale=100,c=(0,6.75));d=K.mouth(d,j) if j>.05 else d;o.append({k:d[k] for k in d if k in('im','m')});print(j,flush=True)
pickle.dump(o,open('/home/claude/px/vid/coldbaby/a/kid.pkl','wb'));z=[]
for a in o:im=a['im'].astype(np.uint8).copy();im[~a['m']]=(200,120,60);z.append(im)
cv2.imwrite('/home/claude/px/vid/coldbaby/t/kid.png',np.concatenate(z,1)[...,::-1])
