import sys;sys.path.insert(0,'/home/claude/px/vid/stone')
from bakeit import *
F=np.array([[.165,.36,-.02]]);c=np.array(CK['cen']);R=nview(CK['yaw'],CK['pitch']);s=520/CK['ext']
for j in range(2):
    d=pickle.load(open(HERE+f'a/roll{j}.pkl','rb'))
    for i,P in enumerate(seq(LOOP,np.arange(NF)/NF)[j*13:j*13+13]):
        q=((place(P)[0](F,'h_skinc'))-c)@R.T;d[i]['fl']=[float(q[0,0]*s+150),float(260-q[0,1]*s)]
    pickle.dump(d,open(HERE+f'a/roll{j}.pkl','wb'))
