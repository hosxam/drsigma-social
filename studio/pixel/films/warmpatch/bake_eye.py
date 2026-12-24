"""real eye mesh turning from the front to the side: clear dome, thin lens on it, small white spot"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O
A='/home/claude/px/vid/warmpatch/a/'
IRB=hx('100804 241208 40220c 5e3412 7c4a1c 9c642a b8803c d09c56 e6bc7c f6dcac ffffff');BLK=hx('020204 030306 040408 05050a 06060c 08080e 0a0a12 0c0c16 10101c 1a1a28 5a6a8a')
SR=hx('3a1c34 6a3448 94505e b87478 d49a98 e8beb8 f4d8d0 fbece6 fff8f4 ffffff ffffff')
co=[m for n,m in O._load('eye') if re.search('VH_M_cornea_L$',n)][0];V=np.asarray(co.vertices);AQ=np.c_[2*V,np.ones(len(V))];q=np.linalg.lstsq(AQ,(V**2).sum(1),rcond=None)[0];cc=q[:3];R=np.sqrt(q[3]+(cc**2).sum());ax=V.mean(0)-cc;ax/=np.linalg.norm(ax);print('sphere',cc,R,ax,V.min(0),V.max(0))
apex=V[np.argmax(V@ax)];rad=np.linalg.norm((V-apex)-np.outer((V-apex)@ax,ax),axis=1).max();print('apex',apex,'limbus r',rad)
u=np.cross(ax,[0,1,0]);u/=np.linalg.norm(u);w=np.cross(u,ax)
def cap(off,r1,n=40,k=96):
    P=[];F=[]
    for i in range(n+1):
        r=r1*i/n
        for j in range(k):
            a=2*np.pi*j/k;zz=np.sqrt(max(R*R-r*r,0))-R if r<R*.98 else -R;P.append(apex+ax*(zz*.92+off)+u*r*np.cos(a)+w*r*np.sin(a))
    for i in range(n):
        for j in range(k):a,b=i*k+j,i*k+(j+1)%k;F+=[(a,a+k,b),(b,a+k,b+k)]
    m=trimesh.Trimesh(np.array(P),np.array(F),process=False)
    if m.face_normals.mean(0)@ax<0:m.invert()
    return m
O._C['cl']=[('cl',cap(.0009,rad*1.06))]
sp=apex+u*.0016+w*.0012-ax*.0002
P=[('eye','VH_M_iris_L$',IRB,'smooth'),('eye','VH_M_pupil_L$',BLK,'x')];fr=[]
C=apex-ax*.0045
for i in range(13):
    y=-12-74*i/12;kw=dict(cen=tuple(C),ext=.0265,yaw=y,pitch=7,w=300,h=300,aol=.004)
    a=sprite([('eye','VH_M_sclera_L$',SR,'smooth')]+P,**kw);b=sprite([('eye','VH_M_cornea_L$','cart','cartilage')],**kw);c=sprite([('cl','.','cart','cartilage')],**kw)
    d=np.linalg.norm(b['P']-sp,axis=-1);X=a['P'];n=vn(X,900,3);n2=vn(X,560,8);dl=np.linalg.norm((X-apex)-((X-apex)@ax)[...,None]*ax,axis=-1);sc=a['pid']==0;v=sc&((np.abs(n2)<.026*np.clip(1.7-(dl-rad)/.006,0,1.7))&(vn(X,260,5)>-.05));im=a['im'];im[v]=(im[v]*np.array([.96,.62,.62])).astype(np.uint8);t_=sc&(np.tile(B8+.5,(38,38))[:300,:300]<np.clip(.75-(dl-rad)/.004,0,.6));im[t_]=(im[t_]*np.array([1.,.74,.74])).astype(np.uint8)
    fr.append(dict(e=(im,a['m']),c=(b['im'],b['m']),l=(c['im'],c['m']),sp=np.where(b['m'],d*1000,99).astype(np.float32),px=[tuple(map(float,b['pix'](p))) for p in(sp,apex)]))
pickle.dump(fr,open(A+'eye.pkl','wb'))
o=[]
for f in(fr[0],fr[5],fr[9],fr[12]):
    q=np.zeros((300,300,3),np.uint8)+np.array([60,40,80],np.uint8);q[f['e'][1]]=f['e'][0][f['e'][1]];k=f['c'][1];q[k]=(q[k]*.72+f['c'][0][k]*.28).astype(np.uint8);k=f['sp']<1.2;q[k]=(240,236,220);l=f['l'][1];q[l]=(q[l]*.8+f['l'][0][l]*.2).astype(np.uint8);e=l&~cv2.erode(l.astype(np.uint8),np.ones((3,3))).astype(bool);q[e]=(120,240,255);o.append(q)
cv2.imwrite('/home/claude/px/vid/warmpatch/t/e.png',cv2.resize(np.concatenate(o,1)[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
