import sys;sys.path.insert(0,'/home/claude/px/vid/powercut')
from pfet import *
import pickle
o={}
o['womb']=[fetus(k=k,br=b,SC=50,ox=166,oy=252,rz=162,bo=.56) for k,b in((0,0),(.35,.5),(.8,1.),(.35,.5))]
o['big']=fetus(SC=102,ox=150,oy=262,rz=166,bo=.60)
o['grow']=[fetus(SC=58,ox=158,oy=268,rz=164,he=lp(.70,1.,i/9),bo=.56,ln=.92) for i in range(10)]
o['A']=[fetus(k=k,br=b,SC=34,ox=84,oy=238,rz=164,bo=1.) for k,b in((0,0),(.5,1.))]
o['B']=[fetus(k=k,br=b,SC=44,ox=222,oy=232,rz=164,bo=.54,ln=.92) for k,b in((0,0),(.5,1.))]
# tablet
s=S();s.at(rotm(-50,0,0)@rotm(0,0,28));s.ell((0,0,0),(1.25,1.25,.50),1,0);s.ell((0,0,0),(1.32,1.32,.34),1,0,.1);s.box((0,0,.52),(1.4,.05,.13),.02,1,0,.05,1)
r=s.render(200,170,0,0,62,4,.4);im,m=shade(r,{1:(hx('3a3454 5c5474 827a94 a89eb0 c8bec8 dcd4d8 ece6e6 f6f2ee fcfaf6 ffffff'),.25,1.)},ol=(20,12,30));o['tab']=dict(im=im,m=m)
pickle.dump(o,open(AD+'fet.pkl','wb'))
L=[(o['womb'][0],0),(o['womb'][2],1),(o['big'],1),(o['grow'][0],0),(o['grow'][9],0),(o['A'][0],0),(o['B'][0],0)];v=[]
for f,n in L:a=np.zeros((H,W,3),np.uint8)+np.array([20,24,60],np.uint8);a[f['m']]=f[('warm','night')[n]][f['m']];[cv2.circle(a,tuple(int(x) for x in f[q]),2,(0,255,0),-1) for q in('navel','brain','belly','neck','chest','rim')];v.append(a)
t=np.zeros((H,200,3),np.uint8);t[:170][m]=im[m];show(v+[t],D+'t/f.png',1)
