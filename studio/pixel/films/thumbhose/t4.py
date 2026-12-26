import pickle,numpy as np,cv2
V='/home/claude/px/vid/'
def grab(o,out,nm,d=0):
    if isinstance(o,dict) and 'im' in o and 'm' in o:out.append((nm,o['im'],o['m']));return
    if isinstance(o,(tuple,list)) and len(o)>=2 and isinstance(o[0],np.ndarray) and isinstance(o[1],np.ndarray) and o[0].ndim==3 and o[1].ndim==2:out.append((nm,o[0],o[1]));return
    if d>2:return
    if isinstance(o,dict):
        for k,v in list(o.items())[:10]:grab(v,out,nm+'.'+str(k),d+1)
    elif isinstance(o,(list,tuple)):
        for i,v in enumerate(o[:1]):grab(v,out,nm+'.'+str(i),d+1)
O=[]
for f in('leaningpipe/a/wife','leaningpipe/a/bustK','leaningpipe/a/headP','leaningpipe/a/hands','leaningpipe/a/prop','sharedexit/a/people','fadedroom/a/people','rvspray/a/torso','sofastairs/a/heart','coveredexit/a/people','silentchest/a/bed'):
    try:o=pickle.load(open(V+f+'.pkl','rb'))
    except Exception as e:print(f,e);continue
    grab(o,O,f.split('/')[0]+':')
T=[]
for n,a,m in O:
    print(n,a.shape);b=np.full(a.shape,60,np.uint8);b[m>0]=a[m>0];s=min(300/a.shape[1],400/a.shape[0]);b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);c=np.zeros((420,300,3),np.uint8);c[:b.shape[0],:b.shape[1]]=b;cv2.putText(c,n[-26:],(2,414),0,.4,(255,255,0),1);T.append(c)
while len(T)%9:T.append(T[0]*0)
cv2.imwrite(V+'thumbhose/tmp/spr.png',np.concatenate([np.concatenate(T[i:i+9],1) for i in range(0,len(T),9)],0)[...,::-1])
