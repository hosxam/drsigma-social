"""small airway seen end on (opens up), and its lining: thick mucus clears, the hairs beat again"""
import sys,pickle,time,numpy as np;t0=time.time();O_='/home/claude/px/vid/repairclock/'
sys.path[:0]=['/home/claude/px/vid/silentchest','/home/claude/px']
import tubes as T,cv2
e=lambda k:k*k*(3-2*k);R=[T.ring(.62*(1-e(i/13)),.62*(1-e(i/13)),.30*(1-e(min(1,i/10)))) for i in range(14)];print('ring',time.time()-t0,flush=True)
sys.path.insert(0,'/home/claude/px/vid/saltykiss')
s=open('/home/claude/px/vid/saltykiss/parts2.py').read().split('# ------------------------------------------------ organs')[0];g={};exec(s,g);g['GTX'][:]=[];g['AS'][:]=[];A=[]
for i in range(54):
    t=i/30;k=min(1,max(0,(t-.15)/1.05));k=k*k*(3-2*k);g['_spg'][0]+=.3+4*k;A.append(g['airway'](t,1-k))
print('air',time.time()-t0,flush=True);pickle.dump(dict(ring=R,line=A),open(O_+'a/air.pkl','wb'));cv2.imwrite(O_+'t/air.png',np.concatenate([R[0],R[6],R[13],A[0],A[18],A[50]],1)[...,::-1])
