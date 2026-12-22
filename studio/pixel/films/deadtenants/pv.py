import sys,time,cv2,numpy as np
import film as F
c=F.C;D=F.DUR;E1=F.E1;z=float(sys.argv[1]);n=int(sys.argv[2]);T=[eval(a) for a in sys.argv[3:]];a=time.time();o=[F.frame(x) for x in T];print('ms',int((time.time()-a)/len(T)*1000));o+=[o[0]*0]*(-len(o)%n)
im=np.concatenate([np.concatenate(o[i:i+n],1) for i in range(0,len(o),n)],0);cv2.imwrite('/home/claude/px/vid/deadtenants/t/f.png',cv2.resize(im,None,fx=z,fy=z,interpolation=0)[...,::-1])
