import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
D='/home/claude/px/vid/greyhairs/'
s=2200;W_,H_=700,1100;im=np.full((H_,W_,3),20,np.uint8)   # z right->left flipped: anterior left
P=lambda y,z:np.stack([W_/2-(z+.02)*s,H_/2-(y-.22)*s],-1).astype(np.int32)
for f,rx,col in(('pelvis','sacrum|coccyx',(230,220,190)),('cord','.',(240,220,90)),('skinm','.',(230,140,110)),('bladder','.',(200,120,200))):
    for n,m in load(f'hra/{f}.glb'):
        if not re.search(rx,n):continue
        for x0,k in((.004,1.),(.018,.4)):
            sec=trimesh.intersections.mesh_plane(m,[1,0,0],[x0,0,0])
            for a,b in sec:cv2.line(im,tuple(map(int,P(a[1],a[2]))),tuple(map(int,P(b[1],b[2]))),tuple(int(c*k) for c in col),2)
for y in np.arange(0,.45,.05):cv2.putText(im,f'{y:.2f}',(2,int(P(y,0)[1])),0,.5,(255,255,255),1);cv2.line(im,(40,int(P(y,0)[1])),(W_,int(P(y,0)[1])),(60,60,60),1)
for z in np.arange(-.15,.13,.05):cv2.putText(im,f'{z:.2f}',(int(P(0,z)[0]),12),0,.5,(255,255,255),1);cv2.line(im,(int(P(0,z)[0]),0),(int(P(0,z)[0]),H_),(60,60,60),1)
cv2.imwrite(D+'t/p0.png',im[...,::-1])
