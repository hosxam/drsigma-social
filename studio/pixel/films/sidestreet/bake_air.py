import sys;sys.path.insert(0,'/home/claude/px/vid/battery')
from bake_body import *
import pickle
W_,H_=420,860;ext=.80;c=np.array([0,.545,.0]);R=nview(-80,2);px=lambda q:(lambda z:np.stack([z[...,0]*H_/ext+W_/2,H_/2-z[...,1]*H_/ext],-1))((np.atleast_2d(q)-c)@R.T)
v=np.concatenate([np.asarray(m.vertices) for m in G('hra/trachea.glb')]);print(v.min(0),v.max(0));ys=np.linspace(v[:,1].max()-.01,v[:,1].min()+.02,8);T=np.array([np.median(v[np.abs(v[:,1]-y)<.006],0) for y in ys]);T[:,1]=ys
P=np.r_[[(0,.731,.150),(0,.735,.118),(0,.737,.085),(0,.733,.055),(0,.715,.034),(0,.695,.0275)],T];_l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];S_=CubicSpline(_l/_l[-1],P)
u=np.linspace(0,1,300);p=px(S_(u));e=px(ES(np.linspace(0,1,200)));pickle.dump(dict(tube=p,eso=e),open('/home/claude/px/vid/sidestreet/a/air.pkl','wb'));print(p[::40])
o=pickle.load(open('/home/claude/px/vid/sidestreet/a/side.pkl','rb'));a=np.zeros((H_,W_,3),np.uint8)+20
for k in('skin','eso','air'):a[o[k]['m']]=o[k]['im'][o[k]['m']]
for q in p[::3]:cv2.circle(a,(int(q[0]),int(q[1])),1,(0,255,0),-1)
cv2.imwrite('/home/claude/px/vid/sidestreet/t/air.png',a[60:560,:,::-1])
