"""the four rooms as separate smooth bodies (left, right, third, pipe, fourth). Each swells on its own; the fourth never changes. After tubebug/b_vent.py"""
import sys,re,pickle,time;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
import organ as O,trimesh
from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G
from skimage.measure import marching_cubes
ME='/home/claude/px/vid/fourrooms/';A=ME+'a/'
B=[(n,m) for n,m in O._load('brain') if re.search('ventric|aqueduct',n) and 'atrium' not in n]
D_={n:np.asarray(m.vertices) for n,m in B}
h=.0006;lo=np.array([-.062,.752,-.080]);hi=np.array([.062,.880,.062]);n=((hi-lo)/h).astype(int)
gx=[(lo[i]+np.arange(n[i])*h).astype(np.float32) for i in range(3)];GX,GY,GZ=np.meshgrid(*gx,indexing='ij')
def fillv(ms):
    vol=np.zeros(n,bool)
    for m in ms:
        q=m.copy();q.vertices=(q.vertices-lo)/h
        for z in range(int(q.bounds[0][2]),int(q.bounds[1][2])+2):
            seg=trimesh.intersections.mesh_plane(q,[0,0,1],[0,0,z+.01])
            if len(seg)==0:continue
            im=np.zeros((n[1],n[0]),np.uint8);im2=np.zeros_like(im)
            for s in np.round(seg[:,:,:2]*16).astype(np.int32):cv2.line(im,tuple(int(a) for a in s[0]),tuple(int(a) for a in s[1]),1,1,shift=4)
            c,_=cv2.findContours(im,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(im2,c,-1,1,-1);vol[:,:,z]|=im2.T>0
    return ((E(~vol)-E(vol))*h).astype(np.float32)
def cone(a,b,r1,r2):
    ab=b-a;t=np.clip(((GX-a[0])*ab[0]+(GY-a[1])*ab[1]+(GZ-a[2])*ab[2])/(ab@ab),0,1);return np.sqrt((GX-a[0]-t*ab[0])**2+(GY-a[1]-t*ab[1])**2+(GZ-a[2]-t*ab[2])**2)-(r1+(r2-r1)*t)
def smin(p,q,k):hh=np.clip(.5+.5*(q-p)/k,0,1);return q*(1-hh)+p*hh-k*hh*(1-hh)
SD={}
for s in 'RL':
    sd=fillv([m for n_,m in B if 'lateral' in n_ and n_.endswith('_'+s)])
    b=D_[f'Allen_body_of_lateral_ventricle_{s}'];b=b[b[:,2]<b[:,2].min()+.004].mean(0);p=D_[f'Allen_posterior_horn_of_lateral_ventricle_{s}'];p=p[p[:,2]>p[:,2].max()-.004].mean(0);i=D_[f'Allen_inferior_horn_of_lateral_ventricle_{s}'];i=i[i[:,2]<i[:,2].min()+.004].mean(0);c=(b+p+i)/3+np.array([0,.001,-.003])
    for a in((b,c,.005,.0065),(c,p,.006,.0035),(c,i,.006,.004)):sd=smin(sd,cone(*a),.004)
    SD[s]=G(sd,1.5)
SD['3']=G(fillv([m for n_,m in B if 'third' in n_]),1.1);SD['4']=G(smin(fillv([m for n_,m in B if 'fourth' in n_]),cone(np.array([-.0008,.784,-.0165]),np.array([-.0015,.766,-.0110]),.0024,.0016),.003),1.3)
aq=np.concatenate([D_[f'Allen_cerebral_aqueduct_{s}'] for s in 'LR']);ys=np.linspace(aq[:,1].min()+.001,aq[:,1].max()-.001,9);AQ=np.array([aq[np.abs(aq[:,1]-y)<.0016].mean(0) for y in ys]);AQ[:,0]=-.0005
print('aq',AQ.round(4).tolist())
top=AQ[-1]+np.array([0,.003,.004]);bot=AQ[0]+np.array([0,-.005,-.002]);AQ=np.vstack([bot,AQ,top])
def pipe(pinch,wide=0.):
    o=None
    for j in range(len(AQ)-1):
        f=lambda q:.0013+wide*.0012*(q>.55);a,b=j/(len(AQ)-1),(j+1)/(len(AQ)-1);q=cone(AQ[j],AQ[j+1],f(a),f(b));o=q if o is None else np.minimum(o,q)
    if pinch>0:o=o+pinch*.0020*np.exp(-((GY-(AQ[5,1]))/.0017)**2)
    return o
def mesh(f):
    v,F,_,_=marching_cubes(f,0.,step_size=2);m=trimesh.Trimesh(v*h+lo,F[:,::-1],process=False);trimesh.smoothing.filter_laplacian(m,lamb=.5,iterations=2);return np.asarray(m.vertices,np.float32),np.asarray(m.faces,np.int32)
# steps: 0 normal, 1 pinched, 2-5 the third swells, 6-12 the two big ones follow
ST=[(0,0,0),(1,0,0)]+[(1,k,0) for k in(.3,.6,.85,1.)]+[(1,1.,k) for k in(.14,.28,.43,.57,.72,.86,1.)]
if __name__=='__main__':
    o=[];r4=mesh(SD['4'])
    for pi,k3,kl in ST:
        q={'4':r4,'p':mesh(pipe(pi,k3))}
        mid=np.abs(GX+.0005)
        w3=.0004+.0052*k3;f3=G(SD['3'],.1+1.6*k3)-w3*np.clip((GY-.812)/.006,0,1);q['3']=mesh(f3)
        for s in 'RL':
            f=G(SD[s],.1+2.8*kl)-(.0010+.0088*kl*np.maximum(.22+.78*np.clip((GY-.824)/.012,0,1),.62*np.clip((-.024-GZ)/.010,0,1)));wall=(.0008-(GX+.0005))*(1 if s=='L' else -1)*0;side=(GX+.0005)*(1 if s=='R' else -1)
            q[s]=mesh(np.maximum(np.maximum(f,.0011-side),.0012-f3))          # a thin wall stays between left and right
        o.append(q);print(pi,k3,kl,{a:np.ptp(b[0],0).round(3).tolist() for a,b in q.items()},flush=True)
    pickle.dump((o,AQ,ST),open(A+'vent.pkl','wb'))
