"""knee from the side (real mesh), sitting, then stretching out; clothed leg as a ghost"""
import time;t0=time.time()
from geo import *
import pickle
O._C['h_trou']=[('h_trou',trousers(-.80,.012))]
J0=np.array([.146,-.418,-.012]);fr=[];q=sys.argv[1:]==['q']
for a in((78,) if q else (78,70,60,48,36,26)):
    R=rot(a,0,0);Rp=rot(a*.62,0,0)
    def df(v,n):
        if re.search('tibia|fibula|menisc',n):return (v-J0)@R.T+J0
        if 'patella_L' in n:return (v+np.array([0,0,-.029])-J0)@Rp.T+J0
        return v
    c=dict(cen=(.146,-.435,-.045),ext=.40,w=300,h=520,yaw=90,pitch=0,roll=82,aol=.03,aon=16)
    d=sprite([('knee','menisc|articular','cart','cartilage'),('knee','^(?!.*(menisc|articular)).*$','bone','bone')],deform=df,**c);print(d['names'])
    f=poser(dict(knL=(a,0,0)));s=sprite([('h_trou','.','skin','bone')],deform=lambda q,n:np.where((q[:,0]>0.012)[:,None],f(q,'h_trou'),np.array([.1,9.,0.])),**dict(c,aon=4))
    pc=np.concatenate([df(np.asarray(m.vertices,float),n) for n,m in O._load('knee') if 'patella' in n and 'L' in n.split('patella')[1]]).mean(0)
    pt=lambda p:tuple(float(x) for x in np.stack(d['pix'](np.array([p])),1)[0]);fr.append(dict(b=dict(im=d['im'],m=d['m']),s=dict(im=s['im'],m=s['m']),j=pt(J0),p=pt(pc),pid=d['pid']));print(a,fr[-1]['j'],fr[-1]['p'],time.time()-t0,flush=True)
pickle.dump(fr,open(A_+'knee.pkl','wb'));I=[]
for f in fr[::5]:
    a=np.full((520,300,3),(70,30,60),np.uint8);a[f['s']['m']]=f['s']['im'][f['s']['m']]//2;a[f['b']['m']]=f['b']['im'][f['b']['m']]
    for k,c_ in(('j',(255,255,0)),('p',(0,255,255))):cv2.circle(a,tuple(int(x) for x in f[k]),3,c_,-1)
    I.append(a)
cv2.imwrite(HERE+'t/knee.png',np.concatenate(I,1)[...,::-1])
