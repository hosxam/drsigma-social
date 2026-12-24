import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/tabletfortwo']
import scen as Z,cv2,numpy as np
print({k:(type(v),getattr(v,'keys',lambda:0)()) for k,v in dict(KIT=Z.KIT,BAB=Z.BAB,CLN=Z.CLN,TOP=Z.TOP,TAB=Z.TAB,SD=Z.SD,PP=Z.PP).items()})
ims=[Z.KIT['her'][0],Z.BAB['im'][0],Z.CLN['im'][0],Z.TOP['im'],Z.face('A',1.),Z.face('B',1.)]
ims=[i[:520,:300,:3] for i in ims];cv2.imwrite('/home/claude/px/vid/emptysignal/t/l0.png',cv2.resize(np.concatenate(ims,1)[...,::-1],None,fx=1.1,fy=1.1,interpolation=0))
