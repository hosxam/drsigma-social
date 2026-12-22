import sys;sys.path.insert(0,'/home/claude/px/vid/floorhole')
from world import *
x0=int(np.clip(NP[0]-205,0,LG['im'].shape[1]-300));y0=int(NP[1]-250);o=[]
for i in range(6):
    im=longw(i*.12,0,0,0,9)[y0:y0+520,x0:x0+300].copy();a=im.astype(float);k=(a[...,1]>a[...,0]*1.18)&(a[...,1]>=a[...,2]*1.02)&(a[...,1]>24);z=a.copy();z[k]=np.stack([a[...,1]*.62,a[...,1]*.74,a[...,1]*1.28],-1)[k];o.append(np.clip(z,0,255).astype(np.uint8)[:,::-1].copy())
nd=ND*[-1,1];pickle.dump(dict(im=o,NP=(299-(NP[0]-x0),NP[1]-y0),ND=tuple(nd),SKD=SKD),open('/home/claude/px/vid/fullbox/a/spine.pkl','wb'));print(o[0].shape,x0,y0,NP,ND,LG['im'].shape)
cv2.imwrite('/home/claude/px/vid/fullbox/t/sp.png',o[0][...,::-1])
