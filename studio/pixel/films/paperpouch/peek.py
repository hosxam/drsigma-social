import pickle,sys,numpy as np,cv2
o=[]
def g(d,p=''):
    if isinstance(d,dict):
        if 'im' in d and 'm' in d and getattr(d['im'],'ndim',0)==3:o.append(d);print(p,d['im'].shape);return
        for k,v in d.items():g(v,p+'/'+str(k))
    elif isinstance(d,(list,tuple)):
        if len(d)>=2 and hasattr(d[0],'shape') and getattr(d[0],'ndim',0)==3 and hasattr(d[1],'shape') and d[1].ndim==2:o.append(dict(im=d[0],m=d[1]>0));print(p,d[0].shape);return
        for i,v in enumerate(d):
            if i in(0,len(d)//2,len(d)-1):g(v,p+'/'+str(i))
    elif hasattr(d,'shape') and d.ndim==3 and d.shape[-1]==3 and d.dtype==np.uint8:o.append(dict(im=d,m=np.ones(d.shape[:2],bool)));print(p,d.shape)
for f in sys.argv[2:]:print(f);g(pickle.load(open(f,'rb')))
R=[];
for d in o:
    a=d['im'].copy();a[~d['m']]=(60,70,90);h=max(520,a.shape[0]);s=min(1,520/a.shape[0]);a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);R.append(np.pad(a,((0,520-a.shape[0]),(0,4),(0,0))))
rows=[];cur=[];w=0
for a in R:
    if w+a.shape[1]>2100:rows.append(cur);cur=[];w=0
    cur.append(a);w+=a.shape[1]
rows.append(cur);W=max(sum(a.shape[1] for a in r) for r in rows)
cv2.imwrite(sys.argv[1],np.concatenate([np.pad(np.concatenate(r,1),((0,0),(0,W-sum(a.shape[1] for a in r)),(0,0))) for r in rows])[...,::-1])
