import sys;sys.path.insert(0,'/home/claude/px/vid/sieve')
from w_geo import *
CM=dict(w=300,h=520,ext=.80,cen=(.0,.345,.02),yaw=-6,pitch=3)
o={}
for n,L in dict(body=[('h_skinc','.',P_['skindark'],'skin'),('h_shirt','.',P_l['blu'],'bone'),('h_trou','.',P_l['blu'],'bone')],lung=[('lung','.','lung','lung')],gut=[('colon','.','colon','haustra'),('sbowel','.','gut','tube')],liv=[('liver','.','liver','lobe'),('spleen','.','spleen','lobe')]).items():
    d=sprite(L,**CM);o[n]=(d['im'],d['m']);print(n)
    if n=='body':o['heart']=tuple(float(a) for a in d['pix'](np.array([.008,.49,.03])))
pickle.dump(o,open(HERE+'a/org.pkl','wb'));b=[]
for n in('body','lung','gut','liv'):a=o[n][0].copy();a[~o[n][1]]=30;b.append(a)
cv2.imwrite(HERE+'t/o.png',np.concatenate(b,1)[...,::-1])
