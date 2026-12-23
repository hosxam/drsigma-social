import pickle,sys,numpy as np,cv2
def walk(o,p,out):
    if isinstance(o,dict):
        if 'im' in o and 'm' in o and hasattr(o['im'],'shape'): out.append((p,o['im'],o['m']));return
        for k,v in o.items(): walk(v,p+'/'+str(k),out)
    elif isinstance(o,(list,tuple)):
        if len(o)==2 and all(hasattr(x,'shape') for x in o) and o[0].ndim==3 and o[1].ndim==2: out.append((p,o[0],o[1]));return
        for i,v in enumerate(o[:6]): walk(v,p+'/'+str(i),out)
    elif hasattr(o,'ndim') and o.ndim==3 and o.shape[2]==3 and o.dtype==np.uint8: out.append((p,o,None))
T=[]
for f in sys.argv[2:]:
    out=[];
    try: walk(pickle.load(open(f,'rb')),f.replace('/a/','/').replace('.pkl',''),out)
    except Exception as e: print(f,e);continue
    for p,a,m in out[:5]:
        b=np.full_like(a,60)
        if m is None:b=a
        else:
            m=m>0;b[m]=a[m]
        s=min(200/b.shape[1],300/b.shape[0]);b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);c=np.zeros((316,204,3),np.uint8);c[:b.shape[0],:b.shape[1]]=b[:300,:204];cv2.putText(c,p[-34:],(1,311),0,.32,(255,255,255));T.append(c)
n=12
while len(T)%n:T.append(T[0]*0)
cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(T[i:i+n],1) for i in range(0,len(T),n)],0)[...,::-1]);print(len(T))
