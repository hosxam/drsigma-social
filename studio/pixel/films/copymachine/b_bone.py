"""real column + real kidneys inside him from behind; lumbar column cut open from the front (coronal)"""
from man import *
import cv2
os.chdir('/home/claude/px');sys.path.insert(0,'/home/claude/px')
import film3 as F3
from art import noise
os.chdir('/home/claude/px/mesh')
FO=.925
def ghostb():
    sys.path.append('/home/claude/px/vid/squeezedcord');import importlib;c3=importlib.import_module('col3')
    P_b=dict(root=(0,FO,0),rroot=(0,180,0),shL=(2,0,-9),shR=(2,0,9),elL=(-10,0,0),elR=(-10,0,0));cam=camera(0,3,310,(0,FO+.34,0));R=rot(0,180,0)
    tr=lambda m:trimesh.Trimesh(np.asarray(m.vertices)@R.T+np.array([0,FO,0]),m.faces,process=False)
    d=render(man_(P_b),cam,aon=10,aol=.3,edge=.03)
    BN=P_['bonec'];pv=cat(*[m for n,m in load('hra/pelvis.glb') if re.search('compact|sacrum|coccyx',n)])
    b=render([(tr(pv),None,BN,'x','pel'),(tr(O._C['c_v'][0][1]),None,BN,'x','ver'),(tr(O._C['c_d'][0][1]),None,P_['disk'],'x','dsc'),(tr(O._C['c_r'][0][1]),None,BN,'x','rib')],cam,aon=14,aol=.05,edge=.006)
    KID=hx('2a0810 541218 7c2024 a23232 c04a42 d86a56 e88c70 f4b094 fbd2ba ffece0 ffffff');kk=[m for f in('k1.glb','kr.glb') for n,m in load(f) if 'capsule' in n];ar=[m for n,m in load('bv.glb') if re.search('renal_artery|descending_aorta',n)];ve=[m for n,m in load('bv.glb') if re.search('renal_vein|inferior_vena',n)]
    k=render([(tr(cat(*kk)),None,KID,'gloss','kid'),(tr(cat(*ar)),None,P_['artery'],'gloss','art'),(tr(cat(*ve)),None,P_['vein'],'gloss','vei')],cam,aon=14,aol=.05,edge=.006)
    q=lambda x:proj(cam,np.asarray(x,float)@R.T+np.array([0,FO,0]))[:,:2]
    kc=np.array([np.asarray(m.vertices).mean(0) for m in kk]);vv=np.asarray(O._C['c_v'][0][1].vertices);nv=len(vv)//17;vc=np.array([vv[i*nv:(i+1)*nv].mean(0) for i in range(17)])
    o=dict(man=dict(im=d['im'],m=d['m'],v=d['v']),bone=dict(im=b['im'],m=b['m']),kid=dict(im=k['im'],m=k['m'],k=pick(k,'kid')),kc=q(kc),vc=q(vc));save('ghost',o)
    a=np.zeros((520,300,3),np.uint8)+20;a[d['m']]=(d['im'][d['m']]*.4).astype(np.uint8);a[b['m']]=b['im'][b['m']];e=a.copy();e[k['m']]=k['im'][k['m']];shw('ghost.png',d['im'],a,e);print(o['kc'],o['vc'][:4])
# ------------------------------------------------ coronal cut
P_['bonec']=hx('2a2226 4a3e40 6c5e58 90806e b0a086 cabc9c ded2b4 ece4cc f8f4e4 ffffff ffffff')
MR=hx('24040c 43081a 681222 8c1e2c ac3034 c64a42 dc6c58 f09a7c');TB_=hx('5a3a28 8a6642 b48e60 d6b684 eed6a8 fbeccc fffaf0')
PIT=.0372
def cut(ppm,nv,cy,seed=3):
    h,w=520,300;H_=pickle.load(open('/home/claude/px/vid/squeezedcord/a/vert.pkl','rb'));_v=np.asarray(H_.vertices);_f=np.asarray(H_.faces);VM=np.concatenate([_v,_v*[-1,1,1]]);FM=np.concatenate([_f,_f[:,::-1]+len(_v)]);z0=.001
    VS=[]
    for i in range(-nv,nv+1):r=trimesh.intersections.slice_faces_plane(VM+[0,i*PIT,0],FM,np.array([0,0,-1.]),np.array([0,0,z0]));VS.append(trimesh.Trimesh(r[0],r[1],process=False))
    O._C['z_v']=[('z_v',trimesh.util.concatenate(VS))];d=sprite([('z_v','.','bonec','bone')],w,h,ext=h/ppm,cen=(0,cy,0),yaw=0,pitch=0,aon=22,aol=.012,edge=.0016)
    X=(np.arange(w)+.5-w/2)/ppm;Y=cy-(np.arange(h)+.5-h/2)/ppm;X,Y=np.meshgrid(X,Y);i=np.round(Y/PIT);y=Y-i*PIT
    Hh=.0137;Bx=.0245;k=1-.10*np.clip(1-(y/Hh)**2,0,1);r=np.abs(X)/(Bx*k);dep=np.minimum((1-r)*.0174,Hh-.0011*np.clip(1-r*r,0,1)-np.abs(y));body=dep>0
    mus=ramp_(.34+.10*np.sin((np.abs(X)*1.0-Y*.18)*2600+2.5*noise(h,w,14,7))+.07*noise(h,w,2,5)-.10*noise(h,w,40,2),hx('14040e 28081a 420e24 5e182e 7c2638 9a3a46 b65858'));im=mus.copy()
    s=np.roll(np.roll(d['m'],7,0),5,1);im[s]*=.5;im[d['m']]=d['im'][d['m']]
    # discs
    dk=(PIT/2-np.abs(y));e=np.abs(np.abs(y)-PIT/2);disc=(~body)&(r<1.02+.03*np.cos(e*300))&(np.abs(y)>Hh-.002);u=np.abs(X)/Bx;v=np.where(u<.62,.70+.05*noise(h,w,3,4)-.10*(u/.62)**2,.45+.16*np.sin(u*78+e*500))-.25*np.clip(1-(np.abs(y)-Hh+.0012)/.0016,0,1)+.05
    dv=ramp_(v,hx('0c2c30 144448 225e62 387c7e 56999a 7cb6b4 a4d0cc cae6e2 e8f6f4'));im[disc]=dv[disc];im[disc&(np.abs(r-1.02)<.012)]=(10,20,24)
    # honeycomb : upright struts, thin rungs
    rng=np.random.default_rng(seed);cs=.0023;gx,gy=np.meshgrid(np.arange(-15,16),np.arange(int((Y.min())/cs)-3,int(Y.max()/cs)+4));P0=np.stack([(gx+.5*(gy%2)+rng.uniform(-.30,.30,gx.shape))*cs,(gy*1.12+rng.uniform(-.30,.30,gx.shape))*cs],-1).reshape(-1,2)
    from scipy.spatial import cKDTree
    D,_=cKDTree(P0*[1.12,1.]).query(np.stack([X*1.12,Y],-1).reshape(-1,2),k=2);g=((D[:,1]-D[:,0])).reshape(h,w)+.00012*noise(h,w,2,4)
    th=.00062;mk=ramp_(.50+.10*noise(h,w,1.4,9)-.10*np.clip(1-(g-th)/.0006,0,1)+.05*noise(h,w,14,8),MR);n=rng.random((h,w));fat=noise(h,w,2.0*ppm/3300,12)>1.55;mk[fat]=(244,196,132)
    tb=ramp_(.60-.34*g/th+.10*noise(h,w,1.3,7)+.10,TB_);st=g<th;mk[st]=tb[st];mk[(g>=th)&(g<th+.00026)]*=.5
    cor=dep<.0011;cv=ramp_(.86-.25*np.clip(dep/.0011,0,1)+.05*noise(h,w,1,3),TB_);mk[cor]=cv[cor];im[body]=mk[body];ed=body&(dep<1.2/ppm);im[ed]=(44,20,20)
    return dict(im=np.clip(im,0,255).astype(np.uint8),body=body,dep=(dep*ppm).astype(np.float32),st=st&body,idx=i.astype(np.int8),bone=d['m'])
def ramp_(v,p):return F3.ramp(np.clip(v,0,.99),p,.85).astype(float)
if __name__=='__main__':
    if 'cut' in sys.argv or len(sys.argv)==1:
        a=cut(2500,3,0.);b=cut(4900,1,.0);save('cut',dict(col=a,one=b));shw('cut.png',a['im'],b['im'])
    if 'ghost' in sys.argv or len(sys.argv)==1:ghostb()
