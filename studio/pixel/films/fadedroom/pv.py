import pickle,sys,numpy as np,cv2
def desc(o,d=0,p=''):
    if isinstance(o,dict):
        if 'im' in o and 'm' in o: return print(p,'SPRITE',o['im'].shape,[k for k in o][:12]) or [(p,o)]
        r=[]
        for k,v in list(o.items())[:12]: r+=desc(v,d+1,p+f'.{k}') or []
        return r
    if isinstance(o,(list,tuple)):
        if len(o)>1 and isinstance(o[0],np.ndarray) and o[0].ndim==3: print(p,'TUP',o[0].shape,len(o));return [(p,dict(im=o[0],m=np.asarray(o[1])>0))] if np.asarray(o[1]).ndim==2 else []
        print(p,'list',len(o));return desc(o[0],d+1,p+'[0]') if len(o) else []
    print(p,type(o).__name__,getattr(o,'shape',''));return []
T=[]
for f in sys.argv[2:]:
    print('==',f)
    try:r=desc(pickle.load(open(f,'rb')))
    except Exception as e:print(e);continue
    for p,o in r[:4]:
        a=o['im'].copy();a[~o['m'].astype(bool)]=(50,60,80);h=300;a=cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=0);a=np.ascontiguousarray(a[...,::-1]);cv2.putText(a,f.split('/')[0]+p[-14:],(2,12),0,.38,(255,255,255),1);T.append(a)
rows=[];r=[];w=0
for a in T:
    if w+a.shape[1]>1600:rows.append(r);r=[];w=0
    r.append(a);w+=a.shape[1]
rows.append(r);R=[np.concatenate(r,1) for r in rows];m=max(x.shape[1] for x in R);cv2.imwrite(sys.argv[1],np.concatenate([np.pad(x,((0,0),(0,m-x.shape[1]),(0,0))) for x in R]))
