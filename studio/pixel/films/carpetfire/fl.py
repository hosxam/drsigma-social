import sys;sys.path.insert(0,'/home/claude/px/vid/carpetfire')
import film as F,numpy as np,cv2
R=[]
for i in range(int(F.DUR*30)):
    g=cv2.cvtColor(cv2.resize(F.frame(i/30),(54,96),interpolation=cv2.INTER_AREA),cv2.COLOR_RGB2GRAY)/255.;R.append(np.where(g<=.04045,g/12.92,((g+.055)/1.055)**2.4).ravel())
r=np.array(R,'f4');ext=r[0].copy();dirn=np.zeros(r.shape[1],int);ev=[]
for i in range(1,len(r)):
    v=r[i];up=(v-ext>=.1)&(dirn<=0)&(ext<.8);dn=(ext-v>=.1)&(dirn>=0)&(v<.8)
    for m,s in((up,1),(dn,-1)):
        if m.mean()>=.25:ev.append((round(i/30,2),s,round(float(m.mean()),2)))
    dirn[up]=1;dirn[dn]=-1;ext=np.where(up|dn,v,np.where(dirn>0,np.maximum(ext,v),np.where(dirn<0,np.minimum(ext,v),ext)))
print(ev)
