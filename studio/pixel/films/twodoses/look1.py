import pickle,numpy as np,cv2
A='/home/claude/px/vid/twodoses/a/';l=lambda n,d=A:pickle.load(open(d+n+'.pkl','rb'))
def on(im,m,bg=(90,110,140)):a=im.copy();a[~m]=bg;return a
def fit(a):return np.pad(a,((0,520-a.shape[0]),(0,300-a.shape[1]) if a.shape[1]<300 else (0,0),(0,0)))[:, :300]
w=l('womb');s=l('stand');h=l('hands');p=l('props','/home/claude/px/vid/coveredexit/a/');r=l('room')
q=w['bg'].copy();x,m=w['high']['back'];q[m]=x[m];x,m2=w['FH'][0];q[m2&m]=x[m2&m];x,m=w['high']['front'];q[m]=x[m]
T=[q,on(s[0]['im'],s[0]['m']),r['im'],on(*p['baby'][0]),p['thea'],p['micro']['wall'][0],p['micro']['plc'][0]]
T+=[fit(on(h[k]['im'],h[k]['m'])) for k in('open','soft','bare')]
R=np.concatenate(T[:5],1);R2=np.concatenate(T[5:],1);cv2.imwrite(A+'../t/l1.png',np.concatenate([R,R2])[...,::-1])
print(w['navH'],w['high'].keys())
