import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/mesh']
import pickle,cv2,numpy as np
def walk(o,p,out,dep=0):
    if len(out)>400 or dep>4:return
    if isinstance(o,dict):
        if 'im' in o and 'm' in o:out.append((p,o['im'],o['m']));return
        for k,v in list(o.items())[:14]:walk(v,p+'.'+str(k),out,dep+1)
    elif isinstance(o,(list,tuple)):
        if len(o)>=2 and all(isinstance(x,np.ndarray) for x in o[:2]) and o[0].ndim==3 and o[0].dtype==np.uint8 and o[1].ndim==2:out.append((p,o[0],o[1]));return
        for i,v in enumerate(o[:4]):walk(v,p+'.'+str(i),out,dep+1)
S=[]
for f in sys.argv[2:]:
    o=[]
    try:walk(pickle.load(open(f,'rb')),f.replace('vid/','').replace('/a/','/').replace('.pkl',''),o)
    except Exception as e:print(f,e)
    S+=o[:7]
T=[]
for p,i,m in S:
    a=i[...,:3].copy();a[~m.astype(bool)]=(60,50,90);h,w=a.shape[:2];s=min(230/w,260/h);a=cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);c=np.full((280,236,3),20,np.uint8);c[:a.shape[0],:a.shape[1]]=a;cv2.putText(c,p[-34:],(2,275),0,.36,(255,255,255),1);T.append(c)
n=10
while len(T)%n:T.append(T[0]*0)
cv2.imwrite(sys.argv[1],np.concatenate([np.concatenate(T[i:i+n],1) for i in range(0,len(T),n)],0)[...,::-1])
