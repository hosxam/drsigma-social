import pickle,sys,numpy as np,cv2
def walk(o,p=''):
    if isinstance(o,dict):
        if 'im' in o and hasattr(o['im'],'shape'):yield p,o
        else:
            for k,v in o.items():yield from walk(v,p+'/'+str(k))
    elif isinstance(o,(list,tuple)):
        if len(o)==2 and hasattr(o[0],'shape') and getattr(o[0],'ndim',0)==3:yield p,dict(im=o[0],m=o[1]);return
        for i,v in enumerate(o[:40]):yield from walk(v,p+'/'+str(i))
T=[]
out=sys.argv[1];mx=int(sys.argv[2])
for f in sys.argv[3:]:
    L=list(walk(pickle.load(open(f,'rb'))));s=max(1,len(L)//mx)
    for p,d in L[::s][:mx]:
        a=d['im'].copy();a[~(d['m']>0)]=(90,120,130);h=300;a=cv2.resize(a,(int(a.shape[1]*h/a.shape[0]),h),interpolation=0);a=a[:,:300];c=np.zeros((h,300,3),np.uint8);c[:,:a.shape[1]]=a;cv2.putText(c,f.split('/')[0][:9]+' '+f.split('/')[-1][:-4]+p[:20],(2,12),0,.38,(255,255,0),1);T.append(c)
while len(T)%7:T.append(T[0]*0)
cv2.imwrite(out,np.concatenate([np.concatenate(T[i:i+7],1) for i in range(0,len(T),7)],0)[...,::-1]);print(len(T))
