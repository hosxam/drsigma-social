import numpy as np,trimesh
from scipy.ndimage import gaussian_filter
def spl_(P,n=90,s=2.5):
    P=np.array(P,float);u=np.linspace(0,len(P)-1,n);C=np.stack([np.interp(u,range(len(P)),P[:,i]) for i in range(3)],1);return gaussian_filter(C,(n/len(P)/s,0),mode='nearest')
def tube(C,ra,rb,n=8):
    C=np.asarray(C,float);r=np.linspace(ra,rb,len(C));T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;R=np.array([0,0,1.]);V=[]
    for c,t,q in zip(C,T,r):
        u=np.cross(t,R);l=np.linalg.norm(u);u=np.array([1,0,0.]) if l<1e-4 else u/l;w=np.cross(u,t);a=np.linspace(0,2*np.pi,n,endpoint=False);V.append(c+q*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*w))
    V=np.concatenate(V);F=[]
    for j in range(len(C)-1):
        for i in range(n):a,b=j*n+i,j*n+(i+1)%n;F+=[[a,b,a+n],[b,b+n,a+n]]
    m=trimesh.Trimesh(V,np.array(F),process=False);m.fix_normals();return m
