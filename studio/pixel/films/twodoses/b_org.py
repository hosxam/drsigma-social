"""real meshes: lungs (stiff / ready), smooth young brain with its fluid spaces and the two patches beside them"""
import sys,re,pickle,time;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ;_load=organ._load
import trimesh
from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G
from skimage.measure import marching_cubes
ME='/home/claude/px/vid/twodoses/';t0=time.time();O={}
P_['stiff']=hx('120a1e 241632 3a2648 543a60 704e74 8c6686 a88296 c2a0ac dac0c4 eee0de ffffff');P_['ripe']=hx('300a18 5a1a2c 8a3040 b44c54 d46e6a ea9084 f8b4a0 ffd2bc ffe8d6 fff6ea ffffff')
LG=lambda p:[('lung','.',p,'lung'),('trachea','.','cart','cartilage'),('bronchus','.','cart','cartilage')]
v=np.concatenate([np.asarray(m.vertices) for f in('lung','trachea') for n,m in _load(f)]);lo,hi=v.min(0),v.max(0);cc=(lo+hi)/2;print('lungs',lo,hi)
for k,p in(('stiff','stiff'),('ripe','ripe')):
    d=sprite(LG(p),300,420,ext=(hi-lo)[1]*1.36,cen=cc,yaw=-6,pitch=3,aon=20);O['l_'+k]=(d['im'],d['m'])
    d=sprite(LG(p),130,150,ext=(hi-lo)[1]*1.15,cen=cc,yaw=-62,pitch=0,roll=180,aon=16);O['ls_'+k]=(d['im'],d['m'])
print(time.time()-t0,flush=True)
B=_load('brain')
rx='gyr|lobul|cuneus|pole|cort|hemisphere|verm|opercul|planum|pons|medulla|peduncle'
def vox(ms,lo,hi,h):
    n=((hi-lo)/h).astype(int);vol=np.zeros(n,bool)
    for m in ms:
        q=trimesh.Trimesh((np.asarray(m.vertices)-lo)/h,m.faces,process=False)
        for z in range(max(0,int(q.bounds[0][2])),min(n[2]-1,int(q.bounds[1][2])+1)):
            seg=trimesh.intersections.mesh_plane(q,[0,0,1],[0,0,z+.01])
            if len(seg)==0:continue
            im=np.zeros((n[1],n[0]),np.uint8);im2=np.zeros_like(im);p=np.round(seg[:,:,:2]*16).astype(np.int32)
            for s in p:cv2.line(im,tuple(int(a) for a in s[0]),tuple(int(a) for a in s[1]),1,1,shift=4)
            c,_=cv2.findContours(im,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(im2,c,-1,1,-1);vol[:,:,z]|=im2.T>0
    return vol
gy=[m for n,m in B if re.search(rx,n.lower()) and not re.search('ventric|aqueduct',n)]
a=np.concatenate([np.asarray(m.vertices) for m in gy]);lo,hi=a.min(0)-.012,a.max(0)+.012;h=.0016;print('brain',lo,hi)
vol=vox(gy,lo,hi,h);sd=G((E(~vol)-E(vol))*h,1.75);v_,F,_,_=marching_cubes(sd,.0004,step_size=1);BR=trimesh.Trimesh(v_*h+lo,F[:,::-1],process=False);print('young brain',len(F),time.time()-t0,flush=True)
VN=[(n,m) for n,m in B if re.search('ventric|aqueduct',n) and 'atrium' not in n];print([n for n,_ in VN])
D_={n:np.asarray(m.vertices) for n,m in VN};BRG=[];PT=[]
for s in 'RL':
    b0=D_[f'Allen_body_of_lateral_ventricle_{s}'];b=b0[b0[:,2]<b0[:,2].min()+.004].mean(0);p=D_[f'Allen_posterior_horn_of_lateral_ventricle_{s}'];p=p[p[:,2]>p[:,2].max()-.004].mean(0);i=D_[f'Allen_inferior_horn_of_lateral_ventricle_{s}'];i=i[i[:,2]<i[:,2].min()+.004].mean(0);c=(b+p+i)/3+np.array([0,.001,-.003]);BRG+=[(b,c,.0050,.0065),(c,p,.0060,.0035),(c,i,.0060,.0040)]
    f=b0[b0[:,2]>b0[:,2].max()-.010];sx=np.sign(f[:,0].mean());PT.append(f.mean(0)+np.array([sx*.007,-.004,0]));print(s,'patch',PT[-1])
h2=.0008;lo2=np.array([-.062,.748,-.090]);hi2=np.array([.062,.885,.085]);vol=vox([m for _,m in VN],lo2,hi2,h2);sd=(E(~vol)-E(vol))*h2;n=vol.shape
GX,GY,GZ=np.meshgrid(*[lo2[i]+np.arange(n[i])*h2 for i in range(3)],indexing='ij')
for a_,b,r1,r2 in BRG:
    ab=b-a_;t_=np.clip(((GX-a_[0])*ab[0]+(GY-a_[1])*ab[1]+(GZ-a_[2])*ab[2])/(ab@ab),0,1);q=np.sqrt((GX-a_[0]-t_*ab[0])**2+(GY-a_[1]-t_*ab[1])**2+(GZ-a_[2]-t_*ab[2])**2)-(r1+(r2-r1)*t_);k=.004;hh=np.clip(.5+.5*(q-sd)/k,0,1);sd=q*(1-hh)+sd*hh-k*hh*(1-hh)
v_,F,_,_=marching_cubes(G(sd,1.3),.0010,step_size=1);VT=trimesh.Trimesh(v_*h2+lo2,F[:,::-1],process=False);print('vent',len(F),time.time()-t0,flush=True)
def pat(s):
    o=[]
    for c in PT:
        q=trimesh.creation.icosphere(subdivisions=3);w=np.asarray(q.vertices);w=w*(1+.10*np.sin(w[:,:1]*9+w[:,1:2]*7)*np.cos(w[:,2:]*8));o.append(trimesh.Trimesh(w*np.array([.0055,.0050,.0125])*s+c,q.faces,process=False))
    return trimesh.util.concatenate(o)
pickle.dump(dict(BR=BR,VT=VT,PA=pat(1.),PT=PT),open(ME+'a/bm.pkl','wb'))
import organ
organ._C['yb']=[('b',BR)];organ._C['vt']=[('v',VT)];organ._C['pa']=[('p',pat(1.4))]
P_['young']=hx('1c0a2a 341444 52265c 763c74 9c5688 bc7298 d692a8 e8b4ba f4d2ce fdeae2 ffffff');P_['csf']=hx('02203e 054070 0a68a4 1492cc 2cb8e6 5cd6f4 94ecfc c4f8ff ecffff ffffff ffffff');P_['patch']=hx('3a0414 6a0a24 a01638 d02c4c f05068 ff7c80 ffa89c ffd0bc fff0dc ffffff')
cen=(BR.bounds[0]+BR.bounds[1])/2;ex=(BR.bounds[1]-BR.bounds[0])[1]
R=[]
for i in range(9):
    yaw=-52+i*5.5;kw=dict(w=300,h=300,ext=ex*1.32,cen=cen,yaw=yaw,pitch=10,aon=12);b=sprite([('yb','.','young','brain')],**kw);vv=sprite([('vt','.','csf','wet'),('pa','.','patch','wet')],**kw);pp=sprite([('pa','.','patch','wet')],**kw);p=vv['pix'](np.array(PT));R.append(dict(b=(b['im'],b['m']),v=(vv['im'],vv['m'],vv['pid']),q=(pp['im'],pp['m']),p=np.stack(p,-1)));print(i,time.time()-t0,flush=True)
O['br']=R;d=sprite([('yb','.','young','brain')],200,170,ext=ex*1.15,cen=cen,yaw=-90,pitch=0,roll=180,aon=12);O['bs']=(d['im'],d['m'])
pickle.dump(O,open(ME+'a/org.pkl','wb'))
A=[dict(im=O[k][0],m=O[k][1]) for k in('l_stiff','l_ripe','ls_stiff','bs')]+[dict(im=R[j][k][0],m=R[j][k][1]) for j in(0,8) for k in 'bv'];show(A[:4],ME+'t/o1.png',k=1);show(A[4:],ME+'t/o2.png',k=1.3)
