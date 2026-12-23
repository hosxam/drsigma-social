"""the fluid chambers as one smooth body, in 11 steps of swelling; from the atlas meshes"""
from who import *
from scipy.ndimage import distance_transform_edt as E,gaussian_filter as G
from skimage.measure import marching_cubes
V=[m for n,m in load('hra/brain.glb') if re.search('ventric|aqueduct',n) and 'atrium' not in n]
# the atlas file has the atrium piece lying in the frontal lobe; bridge body, back horn and temporal horn where the atrium belongs
D_={n:np.asarray(m.vertices) for n,m in load('hra/brain.glb') if 'lateral_ventricle' in n}
BRG=[]
for s in 'RL':
    b=D_[f'Allen_body_of_lateral_ventricle_{s}'];b=b[b[:,2]<b[:,2].min()+.004].mean(0);p=D_[f'Allen_posterior_horn_of_lateral_ventricle_{s}'];p=p[p[:,2]>p[:,2].max()-.004].mean(0);i=D_[f'Allen_inferior_horn_of_lateral_ventricle_{s}'];i=i[i[:,2]<i[:,2].min()+.004].mean(0);c=(b+p+i)/3+np.array([0,.001,-.003]);print(s,b.round(3),p.round(3),i.round(3));BRG+=[(b,c,.0050,.0065),(c,p,.0060,.0035),(c,i,.0060,.0040)]
h=.0006;lo=np.array([-.062,.748,-.090]);hi=np.array([.062,.885,.085]);n=((hi-lo)/h).astype(int);vol=np.zeros(n,bool)
for m in V:
    q=m.copy();q.vertices=(q.vertices-lo)/h
    for z in range(int(q.bounds[0][2]),int(q.bounds[1][2])+2):        # slice by slice fill
        seg=trimesh.intersections.mesh_plane(q,[0,0,1],[0,0,z+.01])
        if len(seg)==0:continue
        im=np.zeros((n[1],n[0]),np.uint8);im2=np.zeros_like(im);
        p=np.round(seg[:,:,:2]*16).astype(np.int32)
        for s in p:cv2.line(im,tuple(int(a) for a in s[0]),tuple(int(a) for a in s[1]),1,1,shift=4)
        c,_=cv2.findContours(im,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);cv2.drawContours(im2,c,-1,1,-1);vol[:,:,z]|=im2.T>0
sd=(E(~vol)-E(vol))*h
gx=[lo[i]+np.arange(n[i])*h for i in range(3)];GX,GY,GZ=np.meshgrid(*gx,indexing='ij')
for a,b,r1,r2 in BRG:
    ab=b-a;t_=np.clip(((GX-a[0])*ab[0]+(GY-a[1])*ab[1]+(GZ-a[2])*ab[2])/(ab@ab),0,1);q=np.sqrt((GX-a[0]-t_*ab[0])**2+(GY-a[1]-t_*ab[1])**2+(GZ-a[2]-t_*ab[2])**2)-(r1+(r2-r1)*t_);k=.004;hh=np.clip(.5+.5*(q-sd)/k,0,1);sd=q*(1-hh)+sd*hh-k*hh*(1-hh)
sd=G(sd,1.6);Y=(lo[1]+np.arange(n[1])*h)[None,:,None];X=np.abs(lo[0]+np.arange(n[0])*h)[:,None,None];Z=(lo[2]+np.arange(n[2])*h)[None,None,:]
w=np.clip((Y-.812)/.018,0,1)*(1-.45*(X<.004));o=[]          # side and third chambers swell, the lower ones hardly
for k in np.linspace(0,1,11):
    f=G(sd,.1+2.6*k)-(.0012+k*(.0125*w+.0008));v,F,_,_=marching_cubes(f,0.,step_size=2);m=trimesh.Trimesh(v*h+lo,F[:,::-1],process=False)
    p=max(m.split(only_watertight=False),key=lambda a:len(a.faces)) if 0 else m;trimesh.smoothing.filter_laplacian(p,lamb=.5,iterations=3);o.append((np.asarray(p.vertices,np.float32),np.asarray(p.faces,np.int32)));print(k,len(F),p.bounds.round(3).tolist(),flush=True)
pickle.dump(o,open(ME+'a/vent.pkl','wb'))
