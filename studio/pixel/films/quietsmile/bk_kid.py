import sys;sys.path.insert(0,'/home/claude/px/vid/silentshield')
import os,pickle,numpy as np,cv2;import kidm as K
hx=K.hx;K.SUITS['boy']=hx('06201c 0e3c32 18604c 288a68 48b088 7cd0aa b4e8cc e6faee');K.TRIMS['boy']=hx('5a4a30 907c50 c4b078 e8d8a4 faf0cc ffffff')
o=[]
print(K.HAIRS['boy'][:2])
for sm,j,cry,lid,nod in((1.,.22,0,0,0),(.5,.0,0,0,0),(0,0,0,.15,4),(-.5,.0,.12,.38,9),(-.6,.05,.22,.5,12),(-.6,.05,.22,1.,12)):
    K.SMILE=sm;d=K.face_('boy',j,cry=cry,lid=lid,nod=nod,scale=104,c=(0,6.7));K.SMILE=sm
    if j>.1:d=K.mouth(d,j)
    o.append({k:d[k] for k in d if k in('im','m','blk')});print(sm,flush=True)
pickle.dump(o,open('/home/claude/px/vid/quietsmile/a/kid.pkl','wb'));z=[]
for a in o:
    im=a['im'].astype(np.uint8).copy()
    if 'm' in a:im[~a['m']]=(200,170,90)
    z.append(im)
cv2.imwrite('/home/claude/px/vid/quietsmile/t/kid.png',np.concatenate(z,1)[...,::-1])
