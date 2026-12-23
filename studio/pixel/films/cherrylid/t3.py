import kidm as K;from rend import *
o=[]
for jaw in(.0,.75):
    K.JAW=jaw;K.WHO='girl';V=K.head(.05,-.1,0,-6*jaw if 0 else 0,0);f=K.FB;m=trimesh.Trimesh(V,f,process=False);a=np.full((520,520,3),30,np.uint8)
    seg=trimesh.intersections.mesh_plane(m,[1,0,0],[.004,0,0]);sc=150
    P=lambda q:(int(150+(q[2]-.2)*sc),int(260-(q[1]-6.9)*sc))
    for s in seg:cv2.line(a,P(s[0]),P(s[1]),(255,255,255),1)
    for y in np.arange(5.4,9,.2):cv2.putText(a,'%.1f'%y,(2,P((0,y,0))[1]),0,.35,(255,200,0),1)
    for z in np.arange(-1,2,.5):cv2.putText(a,'%.1f'%z,(P((0,0,z))[0],515),0,.35,(0,200,255),1)
    o.append(a)
cv2.imwrite('ref/s.png',cv2.resize(np.concatenate(o,1),None,fx=1.5,fy=1.5,interpolation=0))
