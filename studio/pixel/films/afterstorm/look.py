import pickle,sys,numpy as np,cv2
def walk(o,p,out,d=0):
    if isinstance(o,np.ndarray):
        if o.ndim==3 and o.shape[2] in(3,4) and o.dtype==np.uint8:out.append((p,o,None))
        return
    if isinstance(o,(tuple,list)) and len(o)>=2 and isinstance(o[0],np.ndarray) and o[0].ndim==3 and isinstance(o[1],np.ndarray) and o[1].ndim==2:out.append((p,o[0],o[1]));return
    if isinstance(o,dict):
        if 'im' in o and 'm' in o and isinstance(o['im'],np.ndarray):out.append((p,o['im'],o['m']));return
        for k,v in o.items():walk(v,p+'/'+str(k),out,d+1)
    elif isinstance(o,(tuple,list)):
        for i,v in enumerate(o[:200]):walk(v,p+'/'+str(i),out,d+1)
T=[]
for f in sys.argv[2:]:
    out=[];walk(pickle.load(open(f,'rb')),'/'.join(f.split('/')[-3:]),out)
    seen={}
    for p,a,m in out:
        k=''.join(c for c in p if not c.isdigit());seen[k]=seen.get(k,0)+1
        if seen[k]>2:continue
        b=a[...,:3].astype(np.uint8).copy()
        if a.shape[2]==4:b[a[...,3]==0]=(60,70,90)
        if m is not None and m.shape==b.shape[:2]:b[m==0]=(60,70,90)
        s=min(200/b.shape[1],300/b.shape[0]);b=cv2.resize(b,None,fx=s,fy=s,interpolation=3);c=np.zeros((324,204,3),np.uint8);c[:b.shape[0],:b.shape[1]]=b;cv2.putText(c,p[-34:],(0,312),0,.32,(255,255,255),1);cv2.putText(c,str(a.shape),(0,322),0,.3,(255,255,0),1);T.append(c)
n=9;T+=[T[0]*0]*(-len(T)%n);cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(T[i:i+n],1) for i in range(0,len(T),n)],0)[...,::-1])
