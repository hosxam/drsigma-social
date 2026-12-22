import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
o=[]
K=dict(cen=(-.075,.055,.05),ext=.19*520/300)
RD=hx('2c0410 5c0a1c 921a28 c43434 e45a48 f6866a ffb498 ffdcc8 fff4ea ffffff ffffff')
for y in(-25,):
    d=sprite([('sbowel','(?i)terminal','belly' if 0 else P_[list(P_)[0]],'wet'),('colon','(?i)caecum|ascending|ileocec',None or P_['colon'] if 'colon' in P_ else P_[list(P_)[0]],'wet')],300,520,aon=16,yaw=y,pitch=0,**K);o.append(d)
print(list(P_),names('colon')[:30],d['names'])
pickle.dump([dict(im=d['im'],m=d['m'],pid=d['pid'],names=d['names']) for d in o],open('/home/claude/px/vid/lampcord/a/app.pkl','wb'));show(o,'/home/claude/px/vid/lampcord/t/v.png',k=1.2)
