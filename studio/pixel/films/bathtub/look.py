import pickle,sys,numpy as np,cv2
def walk(o,p=''):
    if isinstance(o,dict):
        if 'im' in o and 'm' in o: yield p,o['im'],o['m'];return
        for k,v in o.items(): yield from walk(v,p+'/'+str(k))
    elif isinstance(o,(list,tuple)):
        if len(o)==2 and all(isinstance(a,np.ndarray) for a in o) and o[0].ndim==3: yield p,o[0],o[1];return
        for i,v in enumerate(o[:40]): yield from walk(v,p+'/'+str(i))
T=[]
for f in sys.argv[2:]:
    try:o=pickle.load(open(f,'rb'))
    except Exception as e:print(f,e);continue
    L=list(walk(o))
    print(f,len(L),[(a,b.shape) for a,b,c in L][:12]);
    for p,a,m in L[::max(1,len(L)//6)][:7]:
        x=a[...,:3].copy();x[~(m>0)]=(90,120,130);s=300/x.shape[0];x=cv2.resize(x,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)[:, :420]
        x=np.ascontiguousarray(x);cv2.putText(x,f.split('/')[-3 if '/a/' in f else -2][:12]+p,(3,12),0,.35,(255,255,0),1);T.append(x)
R=[];r=[];w=0
for x in T:
    if w+x.shape[1]>1700:R.append(np.concatenate(r,1));r=[];w=0
    r.append(x);w+=x.shape[1]
R.append(np.concatenate(r,1));W=max(a.shape[1] for a in R)
cv2.imwrite(sys.argv[1],np.concatenate([np.pad(a,((0,0),(0,W-a.shape[1]),(0,0))) for a in R])[...,::-1])
