import pickle,sys,numpy as np,cv2
R=[]
for a in sys.argv[2:]:
    k,*i=a.split(':');d=pickle.load(open(f'/home/claude/px/vid/heatstroke/a_{k}.pkl','rb'))
    for j in (map(int,i[0].split(',')) if i else range(len(d))):x=d[j]['im'].copy();x[~d[j]['m']]=(40,50,66);R.append(x)
h=max(x.shape[0] for x in R);cv2.imwrite(sys.argv[1],np.concatenate([np.pad(x,((0,h-x.shape[0]),(0,3),(0,0))) for x in R],1)[...,::-1])
