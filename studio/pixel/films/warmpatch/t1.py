import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/vertigo']
from people import *
o=pickle.load(open('/home/claude/px/vid/warmpatch/a/man.pkl','rb'));R=[]
for k,a in(('front',dict(open=(.45,1.),pain=.7)),('q',dict(open=(1,1))),('bed',dict(open=(0,0))),('prof',dict(open=(1,1)))):
    m=Man(o[k]);i=m.face(**a).copy();i[~m.m]=(40,34,70);R.append(np.pad(i,((0,520-i.shape[0]),(0,4),(0,0))))
cv2.imwrite('/home/claude/px/vid/warmpatch/t/m.png',cv2.resize(np.concatenate(R,1)[...,::-1],None,fx=1.5,fy=1.5,interpolation=0))
