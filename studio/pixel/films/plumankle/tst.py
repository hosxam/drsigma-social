import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/plumankle')
from mic import *
lg=LD('lig');R=[]
for i,te in((0,0),(6,0),(8,.5),(8,1)):
    im=ink();d=lg[i];paste(im,d,0,0);(P,Q),(P2,Q2)=d['pts'];strap(im,P2,Q2,26,34,0,0,i/8,False,11,False);strap(im,P,Q,44,52,te,1.,i/8);R.append(im)
R+=[under(1,2,0),under(2.3,2,.1),under(4,2,.9)]
R+=[room(),pitch(),turf()];c=corridor();R+=[c[:,:300]]
im=np.zeros((H,W,3),np.uint8);drawer(im,1,form(),100);R.append(im);im=room();paste(im,plum(),10,330);R.append(im)
n=7;R+=[R[0]*0]*(-len(R)%n);cv2.imwrite(D_+'p.png',np.concatenate([np.concatenate(R[i:i+n],1) for i in range(0,len(R),n)],0)[...,::-1])
