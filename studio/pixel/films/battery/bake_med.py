from bake_body import *
o=[];c=np.array([.004,.556,-.012]);N=16
BR=np.array([[1,0,0],[0,1,0],[0,0,1.]])
bm=trimesh.Trimesh(np.asarray(BM_.vertices)@rx(12).T*RB*.98*np.array([1,-1,-1])+BC,BM_.faces[:,::-1],process=False)
for i in range(N):
    y=198+34*i/(N-1);A=dict(R=nview(y,6),c=c,ext=.145,w=300,h=520,edge=.02,line=(20,3,10))
    d=scene([(cat(TRC),P_['cart'],.25),(cat(AO),P_['artery'],.35),(ESO,P_['gut'],.35)],**A,aol=.02,aon=14);b=scene([(bm,STEEL,.4)],**A,aol=.02,aon=6)
    q=(BC-c)@A['R'].T;o.append(dict(im=d['im'],pid=d['pid'],b=b['im'],bm=b['m'],bc=(q[0]*520/.145+150,260-q[1]*520/.145)))
pickle.dump(o,open(D+'med.pkl','wb'));q=[]
for d in(o[0],o[8],o[15]):
    a=d['im'].copy();a[d['pid']<0]=(24,26,44);k=d['bm']&(d['pid']==2);a[k]=(a[k]*.35+d['b'][k]*.65).astype(np.uint8);q.append(a)
cv2.imwrite('/tmp/bt/med2.png',cv2.resize(np.concatenate(q,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0));print(o[8]['bc'])
