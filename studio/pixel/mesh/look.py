from rt import *
import sys,os
if os.path.getsize('bv.glb')>5e5:
    L=load('bv.glb');print(len(L))
    for n,m in L:
        b=m.bounds
        if b[1][1]>.40 and b[0][1]<.56 and abs(b.mean(0)[0])<.12 and (b[1]-b[0]).max()<.35:print(n,len(m.faces),np.round(b.ravel(),3))
# makehuman hand
V=[];F=[];g=''
for l in open('mh.obj'):
    if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
    elif l[:2]=='g ':g=l.split()[1]
    elif l[:2]=='f ' and g=='body':
        q=[int(x.split('/')[0])-1 for x in l.split()[1:]];F+=[[q[0],q[1],q[2]]]+([[q[0],q[2],q[3]]] if len(q)==4 else [])
V=np.array(V);F=np.array(F);print(V[np.unique(F)].min(0),V[np.unique(F)].max(0));k=V[:,0]>4.2;m=trimesh.Trimesh(V,F[k[F].all(1)],process=True);print(m.bounds,len(m.faces));m.export('hand.ply')
o=[];c=m.bounds.mean(0)
for R in(np.eye(3),[[1,0,0],[0,0,-1],[0,1,0]],[[1,0,0],[0,0,1],[0,-1,0]]):
    I,t,N,p=cast(m,np.array(R,float),c,7,560,420);v=N@np.array([-.5,.6,.62]);o.append(np.where(t>=0,np.clip(v*.5+.5,0,1)*(.4+.6*ao(I,t,N,p,3,10)),0))
cv2.imwrite('p.png',(np.concatenate(o,1)*255).astype(np.uint8))
