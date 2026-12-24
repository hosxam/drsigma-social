"""outline in the side plane (z,y) -> a rounded solid sheet lying on x0(z,y); outward is -x"""
import numpy as np,cv2,trimesh
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf,map_coordinates
from scipy.interpolate import splprep,splev
def smooth(P,n=240,s=0):
    P=np.array(P+[P[0]],float);t,_=splprep(P.T,s=s,per=True);return np.stack(splev(np.linspace(0,1,n,endpoint=False),t),-1)
def hf(P,x0,th,ed,n=300,bump=None,sm=True):
    Q=smooth(P) if sm else np.array(P,float);lo=Q.min(0)-.002;hi=Q.max(0)+.002;d=max(hi-lo)/n;nz,ny=np.ceil((hi-lo)/d).astype(int)+1;SS=4
    m=np.zeros((ny*SS,nz*SS),np.uint8);cv2.fillPoly(m,[np.round((Q-lo)/d*SS).astype(np.int32)],1);D=edt(m)[::SS,::SS]/SS*d;z=lo[0]+np.arange(nz)*d;y=lo[1]+np.arange(ny)*d;Z,Y=np.meshgrid(z,y);D=gf(D,.7)
    q=np.clip(D/ed,0,1);h=th*np.sqrt(np.clip(1-(1-q)**2,0,1))
    if bump is not None:h=h+bump(Z,Y)*np.clip(D/(ed*.4),0,1)
    X=gf(x0(Z,Y),n*.045,mode='nearest');ok=m[::SS,::SS][:ny,:nz]>0;V=np.concatenate([np.stack([X-h,Y,Z],-1).reshape(-1,3),np.stack([X+h*.4,Y,Z],-1).reshape(-1,3)]);i=np.arange(ny*nz).reshape(ny,nz);k=ok[:-1,:-1]&ok[1:,1:]&ok[1:,:-1]&ok[:-1,1:];c=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1)[k]
    F=np.concatenate([c[:,[0,1,2]],c[:,[0,2,3]]]);t=trimesh.Trimesh(V,F,process=False);N=t.face_normals
    if N[:,0].mean()>0:F=F[:,::-1]
    return trimesh.Trimesh(V,np.concatenate([F,F[:,::-1]+ny*nz]),process=False)
