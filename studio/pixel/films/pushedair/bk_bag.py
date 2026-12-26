import sys;sys.path.insert(0,'/home/claude/px/vid/pushedair')
from bay import *
o=[]
for q in(0,.35,.7,1.):
    L,c,ax=bagm(q,(1,0,0));f=render(L[1:],camera(0,12,620,c+np.array([-.02,0,0])),w=220,h=140,aon=12,aol=.2,edge=.012);o.append(dict(im=f['im'],m=f['m']))
save('bag',o);cv2.imwrite(TT_+'bag.png',np.concatenate([np.where(d['m'][...,None],d['im'],90).astype(np.uint8) for d in o],1)[...,::-1])
