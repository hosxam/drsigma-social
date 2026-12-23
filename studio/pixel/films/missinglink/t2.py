from b_glass import *
C={'femur':0,'articular_cartilage_of_knee':1,'tibia':0,'fibula':0,'meniscus':1,'patella':0}
import trimesh
im=[]
for d in(0,40,70):
    b=bend(d);S=Scene()
    for i,(n,(v,f)) in enumerate(b.items()):S.add(v*[1,-1,1],f,np.zeros((len(v),4)),i)
    for R in(rot(-90,0),rot(90,0),rot(-20,5)):
        q=S.cast(R=R,c=(AXC[0],-AXC[1],AXC[2]),w=240,h=300,aon=6,aol=20,scale=1300);v=light(q['N'],q['ao']);p=np.clip(v,0,1)*255;x=np.stack([p]*3,-1);x[q['part']==1]*=[.5,.9,1];x[q['part']==4]*=[.4,.8,1];x[q['part']==5]*=[1,.8,.5];x[~q['m']]=60;im.append(x)
cv2.imwrite('w/t2.png',np.concatenate([np.concatenate(im[i:i+3],1) for i in(0,3,6)],0)[...,::-1])
for d in(0,55):
    b=bend(d)
    for n,(v,f) in b.items():
        m=trimesh.Trimesh(v,f);print(d,n,m.is_watertight,[ (round(float(x),4)) for x in v.mean(0)])
