"""heart beating between a smoker's lungs, all in body coordinates"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import os;os.chdir('/home/claude/px/mesh')
import hrt
from organ import *
import time;t0=time.time();O_='/home/claude/px/vid/repairclock/a/'
K=dict(w=300,h=520,ext=.40,cen=(.012,.500,.0),yaw=-10,pitch=4)
SM=hx('120b12 251a22 3e2c34 5a434a 765c60 927678 ac908e c4aca6 d8c6be ece0d8 ffffff')
o={}
d=sprite([('lung','(?i)segment',SM,'lung')],aon=20,**K);X=d['P'];im=d['im'];m=d['m']
# soot: carbon settles along the lines between lobules and in blotches
a=np.abs(vn(X,210,5));b=vn(X,95,41);c=vn(X,430,42);tar=m&((a<.10)&(b>-.1)|(c>.95)&(b>.0));bb=np.tile(B8,(65,38))[:520,:300];k=tar&(bb<.28);im[k]=(im[k]*.45+np.array([10,6,12])).astype(np.uint8)
sc=m&(vn(X,60,77)>1.15);o['lung']=dict(im=im,m=m,scar=sc,z=X[...,2].astype(np.float16));print('lung',time.time()-t0,flush=True)
d=sprite([('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')],aon=12,**K);o['air']=dict(im=d['im'],m=d['m'])
o['beat']=[]
for i in range(14):a_,m_=hrt.paint(hrt.deform(i/14),aon=9,**K);o['beat'].append((a_,m_))
print('heart',time.time()-t0,flush=True)
d=sprite([('skinm','.','skin','skin')],aon=2,**dict(K,ext=.95,cen=(0,.55,0),yaw=0));o['skin']=dict(im=d['im'],m=d['m'],z=d['P'][...,2].astype(np.float16))
pickle.dump(o,open(O_+'chest.pkl','wb'))
A=[]
for n in('lung','air'):x=o[n]['im'].copy();x[~o[n]['m']]=(13,17,25);A.append(x)
x=A[0].copy();x[o['air']['m']]=o['air']['im'][o['air']['m']];a_,m_=o['beat'][0];x[m_]=a_[m_];A.append(x);x=x.copy();x[sc]=(0,255,0);A.append(x)
cv2.imwrite('/home/claude/px/vid/repairclock/t/chest.png',np.concatenate(A,1)[...,::-1]);print(time.time()-t0)
