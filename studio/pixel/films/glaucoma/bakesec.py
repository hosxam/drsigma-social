import sys;sys.path.insert(0,'/home/claude/px/vid/glaucoma')
from sec import *
import pickle,time
from eyef import skin,sclera
OUT='/home/claude/px/vid/glaucoma/';t=time.time();L=lambda a,b,k:a+(b-a)*k
from states import ST
D={}
for n,e in ST.items():
    for v,(s,ox,oy) in dict(c=(92,-175,745),f=(30,52,240)).items():
        if v=='f' and n in('A9','A10','H0','H1','N'):continue
        im,lab=paint(e,s,ox,oy);hole=e.hole>.5;p=e.path(hole=hole);px=np.stack([ox+p[:,0]*s,oy-p[:,1]*s],1);p2=e.path();px2=np.stack([ox+p2[:,0]*s,oy-p2[:,1]*s],1);D[n+v]=dict(im=im,lab=lab.astype(np.uint8),p=px,p2=px2)
print(round(time.time()-t,1))
# pile positions
def pile(lab,ch,r,n,seed,key):
    m=(lab==ch).astype(np.uint8);d=cv2.distanceTransform(m,cv2.DIST_L2,5);ys,xs=np.nonzero(d>r+.5);q=np.random.default_rng(seed).permutation(len(ys));P=[]
    for i in q:
        x,y=xs[i],ys[i]
        if all((x-a)**2+(y-b)**2>(2*r+.6)**2 for a,b in P):P.append((x,y))
        if len(P)>=n:break
    return sorted(P,key=key)
P={}
P['f']=pile(D['A8f']['lab'],3,3.2,230,1,lambda p:-abs(p[1]-240)+p[0]*.0);P['fp']=pile(D['A8f']['lab'],4,2.6,90,2,lambda p:-abs(p[1]-240))
P['c']=pile(D['A8c']['lab'],3,8,60,3,lambda p:(p[0]-140)**2+(p[1]-250)**2);P['cp']=pile(D['A8c']['lab'],4,7,50,4,lambda p:(p[0]-190)**2+(p[1]-260)**2)
print({k:len(v) for k,v in P.items()})
pickle.dump(dict(D=D,P=P,SK=skin(),SC=sclera()),open(OUT+'bk.pkl','wb'));print(round(time.time()-t,1))
