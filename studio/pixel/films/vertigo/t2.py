import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/vertigo']
from people import *
d=pickle.load(open('/home/claude/px/vid/vertigo/assets_local/bed.pkl','rb'));o=[]
for i,kw in((0,dict()),(3,dict()),(5,{}),(8,dict()),(8,dict(open=(1.25,1.25),brow=.8,mouth=.5)),(8,dict(open=(0.,0.),smile=.3))):
    m=Man(d[i]);a=m.face(**kw).copy();a[~m.m]=(30,34,60);o.append(a)
cv2.imwrite('/tmp/vt_f.png',cv2.resize(np.concatenate([np.concatenate(o[:3],1),np.concatenate(o[3:],1)],0)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
