"""her left hand from the back, resting on a teal drape; a plaster cast from below the knuckles down the forearm"""
from handrig import *
import cv2
SKO=hx('2c100e 4c2218 70382a 94543e b47456 cc9070 e0ac8a eec8a6 f8e0c4 fff2e2');PL=hx('3a4058 5c6680 8490a8 a8b4c6 c6d0dc dee6ec f0f4f6 fcfdfd ffffff')
from scipy.ndimage import distance_transform_edt
R=Rv(u,-n);c=wr+u*.10+lat*.05;o=shot(R,c,2.6,300,520,aon=18,curl={2:(8,14,9),3:(10,16,9),4:(12,18,10),5:(15,18,10),1:(4,8,10)})
h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];r=np.random.default_rng(3);f=lambda a,b:(lambda q:q/q.std())(gaussian_filter(r.standard_normal((h,w)),(a,b)))
v=np.clip(o['v'],0,1);v=v-.05*np.clip(f(1.2,.8)-.6,0,2)*.6;im=SKO[np.clip(np.floor(np.clip(v,0,.999)*10+bb*.62),0,9).astype(int)]
sp=(f(1.5,1.5)>2.35)&(o['part']==0)&o['m'];im[sp]=im[sp]*np.array([.80,.72,.70]);k=o['nail']>0;im[k]=np.clip(im[k]*.8+np.array([255,226,214])*.22,0,255);im[o['ne']]=im[o['ne']]*.72;im[o['e']]=(34,10,16);skin=np.dstack([im.clip(0,255),255*o['m']]).astype(np.uint8)
a,b=o['a'],o['b'];Y,X=np.mgrid[0:h,0:w].astype(float)
# cast: hand/forearm outline grown by 5 px, between a=-1.4 and just below the knuckles, thumb free
arm=o['m']&(o['a']<.74)&(o['part']!=1)&(o['a']>-1.55);arm=cv2.morphologyEx(arm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9)));n_,lb=cv2.connectedComponents(arm);arm=lb==np.argmax(np.bincount(lb[lb>0]))
g=cv2.dilate(arm.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))>0
g=gaussian_filter(g.astype(float),2.2)>.5;d=distance_transform_edt(g);z=np.sqrt(np.clip(1-(1-np.clip(d/34,0,1))**2,0,1))*22;t=(Y+X*.42)/21;band=t-np.floor(t);z=z+1.1*band+.35*f(.8,2.4);gy,gx=np.gradient(gaussian_filter(z,.6));N=np.stack([-gx,-gy,np.ones_like(z)],-1);N/=np.linalg.norm(N,axis=-1,keepdims=True);L=np.array([-.5,-.6,.62]);vv=.16+.72*np.clip(N@L,0,1)-.10*(band<.07);ci=PL[np.clip(np.floor(np.clip(vv,0,.999)*9+bb*.75),0,8).astype(int)];e=g&(d<=1.2);ci[e]=(30,34,52);cast=np.dstack([ci,255*g]).astype(np.uint8)
pickle.dump(dict(skin=skin,cast=cast,wr=o['wr'],phase=t.astype(np.float32)),open(OUT+'a/cast.pkl','wb'))
def comp(q):
    B=np.full((h,w,3),(20,70,80),np.uint8)
    for s in q:k=s[...,3]>0;B[k]=s[k][:,:3]
    return B
cv2.imwrite(OUT+'t/cast.png',np.concatenate([comp([skin]),comp([skin,cast])],1)[...,::-1])
