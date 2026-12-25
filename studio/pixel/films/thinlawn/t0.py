import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
CU=np.array([-.0125,.036,-.056]);_a=np.radians(-58)
def up(v):
    v=np.asarray(v)-CU;y,z=v[:,1]*np.cos(_a)-v[:,2]*np.sin(_a),v[:,1]*np.sin(_a)+v[:,2]*np.cos(_a);return np.stack([v[:,0],y,z],1)
I=np.zeros((900,1500,3),np.uint8)
for k,z0 in enumerate((-.004,0,.004)):
    for i,(n,m) in enumerate(load('hra/uterus.glb')):
        v=up(m.vertices);q=trimesh.Trimesh(v,m.faces,process=False);s=trimesh.intersections.mesh_plane(q,[0,0,1],[0,0,z0]);c=[(255,80,80),(80,255,80),(80,80,255),(255,255,80),(255,80,255),(80,255,255),(255,160,80),(200,200,200),(160,80,255),(80,160,120)][i]
        if k==1:print(n,len(s),v.min(0).round(3),v.max(0).round(3))
        for a,b in s:cv2.line(I,(int(250+500*k+a[0]*9000),int(450-a[1]*9000)),(int(250+500*k+b[0]*9000),int(450-b[1]*9000)),c,1)
cv2.imwrite('/home/claude/px/vid/thinlawn/t/slice.png',I)
