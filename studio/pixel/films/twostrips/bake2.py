import sys;sys.path.insert(0,'/home/claude/px/vid/twostrips');sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,hrt,pickle,time
A_='/home/claude/px/vid/twostrips/a/';G=dict(w=300,h=520,ext=.86,cen=(0,.545,0),yaw=0,pitch=0);t0=time.time()
for f in('brain','cord'):print(f,[(n,np.round(m.bounds,3).tolist()) for n,m in O._load(f)][:14],len(O._load(f)))
o={}
d=sprite([('skinm','.','skin','skin')],aon=1,**G);o['skin']=dict(m=d['m'],z=np.where(d['m'],d['P'][...,2],-9).astype(np.float32),view=d['view'])
for k,L in dict(brain=[('brain','.','brain','brain')],cord=[('cord','.','nerve','smooth')],lung=[('lung','.','lung','lung'),('trachea','.','cart','cartilage')]).items():
    d=sprite(L,aon=12,**G);o[k]=dict(im=d['im'],m=d['m'])
o['heart']=[hrt.paint(hrt.deform(i/8),aon=9,**{**G})[:2] for i in range(8)]
pickle.dump(o,open(A_+'ghost.pkl','wb'));print(time.time()-t0)
a=[]
for k in('brain','cord','lung'):x=o[k]['im'].copy();x[~o[k]['m']]=(13,17,25);a.append(x)
x=o['heart'][0][0].copy();x[~o['heart'][0][1]]=(13,17,25);a.append(x);cv2.imwrite('/tmp/ts/g.png',np.concatenate(a,1)[...,::-1])
