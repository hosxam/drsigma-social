import pickle,sys,numpy as np,cv2
D='/home/claude/px/vid/plumankle/';R=[]
def w(o):
    if isinstance(o,dict) and 'im' in o:x=o['im'].copy();x[~o['m']]=(40,50,66);R.append(x)
    elif isinstance(o,dict):[w(v) for v in o.values()]
    elif isinstance(o,(list,tuple)):[w(v) for v in o]
for a in sys.argv[2:]:w(pickle.load(open(D+f'a/{a}.pkl','rb')))
n=int(sys.argv[1]);h=max(x.shape[0] for x in R);W=max(x.shape[1] for x in R);R=[np.pad(x,((0,h-x.shape[0]),(0,W-x.shape[1]),(0,0))) for x in R];R+=[R[0]*0]*(-len(R)%n);cv2.imwrite(D+'p.png',np.concatenate([np.concatenate(R[i:i+n],1) for i in range(0,len(R),n)],0)[...,::-1])
