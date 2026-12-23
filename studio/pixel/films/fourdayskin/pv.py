import pickle,sys,numpy as np,cv2,os
o=[]
def col(d,n,dep=0):
    if isinstance(d,dict) and 'im' in d and 'm' in d:
        a=np.array(d['im'])[...,:3].copy();a[~np.array(d['m']).astype(bool)]=(60,90,110);o.append((n,a));return
    if dep>2:return
    it=d.items() if isinstance(d,dict) else enumerate(d) if isinstance(d,(list,tuple)) else []
    for i,(k,v) in enumerate(it):
        if i<3:col(v,n+':'+str(k),dep+1)
for f in sys.argv[2:]:
    try:col(pickle.load(open(f,'rb')),f.split('/')[0]+'/'+os.path.basename(f)[:-4])
    except Exception as e:print(f,e)
T=[]
for n,a in o:
    s=260/max(a.shape[:2]);a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);b=np.zeros((280,240,3),np.uint8);h,w=min(260,a.shape[0]),min(240,a.shape[1]);b[18:18+h,:w]=a[:h,:w];cv2.putText(b,n[-34:],(2,12),0,.36,(255,255,255));T.append(b)
while len(T)%7:T.append(T[0]*0)
cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(T[i:i+7],1) for i in range(0,len(T),7)],0)[...,::-1])
