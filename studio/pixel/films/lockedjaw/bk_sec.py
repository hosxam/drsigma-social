import sys;sys.path.insert(0,'/home/claude/px/vid/lockedjaw')
from sec import *
P_L=[0,.03,.08,.15,.25,.36,.48,.6,.72,.85,1.]
o={('p',p):paint(p,0)[1] for p in P_L}
for c in(.2,.4,.6,.8,1.):o[('c',c)]=paint(1,c)[1]
for q in(.75,.5,.3,.15,.05,.0):o[('d',q)]=paint(q,q)[1]
for p in(1.,.7,.4,.2,.08):o[('z',p)]=paint(p,p,7.6,21,15)[1]
pickle.dump(o,open(D_+'a/sec.pkl','wb'),4)
