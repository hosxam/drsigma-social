import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
a=HA.copy();a[~HMk]=(40,60,50);L=asset('lungs');b=L['im'].copy();b[~L['m']]=(20,20,30);print(HA.shape,b.shape,L['names'])
R=pickle.load(open('/home/claude/px/vid/rhesus/assets_local/womb.pkl','rb'));w=R['bg'].copy();f=R['f'][0];k=f[...,3]>0;w[k]=f[...,:3][k];w=w[:,::-1]
o=[a,b,w];h=max(x.shape[0] for x in o);o=[np.pad(x,((0,h-x.shape[0]),(0,4),(0,0))) for x in o];cv2.imwrite('/home/claude/px/vid/closingpipe/w/t3.png',cv2.resize(np.concatenate(o,1),None,fx=1.6,fy=1.6,interpolation=0)[...,::-1])
