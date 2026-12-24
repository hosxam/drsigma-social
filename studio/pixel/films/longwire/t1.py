from anat import *
from trimesh.ray.ray_pyembree import RayMeshIntersector as RI
a=cat(AOR);I=RI(a)
for z in np.arange(-.022,.02,.004):
    r=[]
    for x in np.arange(0,.028,.004):
        O_=np.array([[x,.533,z]]);
        loc,_,_=I.intersects_location(O_,np.array([[0,1.,0]]),multiple_hits=True);r.append(','.join('%d'%(q*1000) for q in sorted(loc[:,1])[:2]) if len(loc) else '-')
    print(round(z,3),r)
