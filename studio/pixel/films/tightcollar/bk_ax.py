from axial import *
import time;t0=time.time();o={}
F=[0,.05,.11,.19,.28,.38,.49,.60,.71,.81,.91,1.];o['fill']=[axial(f,ss(f,.35,1)*1.,0,ss(f,.3,1.),seam=0) for f in F];o['F']=F
o['seam']=axial(.11,0,0,0,seam=1);o['lin']=[axial(1,1,l,1,cong=l) for l in np.linspace(0,1,8)]
o['sk']=[axial(1,1,1,1,os=q) for q in np.linspace(.15,1,6)];o['mu']=[axial(1,1,1,1,os=1,om=q) for q in np.linspace(.15,1,6)]
o['ev']=[axial(1-q*.97,1-ss(q,.1,1),1-.35*q,1-ss(q,.15,1),os=1,om=1) for q in np.linspace(0,1,12)]
Z=dict(cx=146,cy=258,z=2.6);o['z']=[axial(1,1,l,1,cong=l,**Z) for l in np.linspace(0,1,12)]
pickle.dump(o,open('/home/claude/px/vid/tightcollar/a/ax.pkl','wb'));print(time.time()-t0)
cv2.imwrite('/home/claude/px/vid/tightcollar/t/ax.png',np.concatenate([o['fill'][4],o['lin'][7],o['sk'][5],o['mu'][5],o['ev'][5],o['ev'][11],o['z'][11]],1)[...,::-1])
