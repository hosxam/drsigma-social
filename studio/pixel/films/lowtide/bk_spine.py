"""side cut through the real lower spine (front of the body on the left), long picture for the ride down; positions along the canal for the thin tube"""
import sys;sys.path.insert(0,'/home/claude/px/vid/lowtide')
from sp import *
import pickle
HERE='/home/claude/px/vid/lowtide/'
def canline(I,cy,cz,px,w,h):
    C=I['C'];T=np.gradient(C,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);pt=lambda o:np.stack([w/2-((C[:,1]+T[:,0]*o)-cz)/px,h/2-((C[:,0]-T[:,1]*o)-cy)/px],1);return pt
def shot(cy,cz,ext,w,h):
    S=st();y,z,px=grid(cy,cz,ext,w,h);L,v,I=section(S,y,z,px,wide=False);im=paint(L,v,I,S,y,z);m=L!=BG;e=m&(cv2.erode(m.astype(np.uint8),np.ones((3,3)))==0);im[e]=(20,8,24)
    # check the offset sign: posterior must be to the right
    pt=canline(I,cy,cz,px,w,h);V=[(f['c'],f['th'],f['A']) for f in I['V']];q=[(w/2-(c[1]-cz)/px,h/2-(c[0]-cy)/px) for c,_,_ in V];return dict(im=im,m=m,L=L.astype(np.int8),px=px,mid=pt(0.),post=pt(.0098),post2=pt(.0075),V=q,o=I['o'].astype(np.float32))
o=dict(tall=shot(.235,-.045,.30,330,900),near=shot(.232,-.040,.115,330,560));pickle.dump(o,open(HERE+'a/spine.pkl','wb'))
r=[]
for k in('tall','near'):
    a=o[k]['im'].copy();a[~o[k]['m']]=(30,90,110)
    for n,c in(('post',(255,255,255)),('mid',(255,0,0))):cv2.polylines(a,[o[k][n].round().astype(np.int32)],False,c,1)
    for i,(x,y) in enumerate(o[k]['V']):cv2.putText(a,str(i),(int(x),int(y)),0,.6,(0,0,0),2)
    r.append(np.pad(a,((0,900-a.shape[0]),(0,0),(0,0))))
cv2.imwrite(HERE+'t/spine.png',np.concatenate(r,1)[...,::-1])
