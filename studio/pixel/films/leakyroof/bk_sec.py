import sys;sys.path.insert(0,'/home/claude/px/vid/leakyroof')
from sect import *
P='/home/claude/px/vid/leakyroof/'
sk=[m for _,m in load('hra/skinm.glb')][0]
o={}
for x in(.001,.004,.008):
    seg=trimesh.intersections.mesh_plane(sk,[1,0,0],[x,0,0]);o[x]=seg[...,[2,1]]
pickle.dump(o,open(P+'a/outline.pkl','wb'))
for n,a in(('o',(1350.,-.115,.930,350,560)),('n',(3000.,.0,.905,420,620))):
    d=build(*a,body=False);pickle.dump(d,open(P+f'a/sec_{n}.pkl','wb'))
    im,f,q=__import__('comp').comp(d,0,0);im=im.copy();im[f]=(60,150,220)
    for x,c in((.001,(255,255,0)),(.008,(0,255,0))):
        for s in o[x]:
            p=np.round(np.stack([(s[:,0]-a[1])*a[0],(a[2]-s[:,1])*a[0]],1)).astype(int);cv2.line(im,tuple(p[0].tolist()),tuple(p[1].tolist()),c,1)
    cv2.imwrite(P+f't/sec_{n}.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
