import sys;sys.path.insert(0,'/home/claude/px/vid/glaucoma')
import eyef as EF,pickle;sys.path.pop(0)
from art import *
import cv2
A='/home/claude/px/vid/thirstyfield/a/'
src=open(EF.__file__).read();a=src.index('def skin():');b=src.index('def Image_(im)');s=src[a:b];i=s.index('    # hijab');s=s[:i]+'    return im\n'
s=s.replace("for k in range(4):","for k in range(6):").replace("h-=1.0*np.exp","h-=1.6*np.exp").replace("h-=3.4*np.exp(-(d/7)**2)","h-=4.2*np.exp(-(d/6)**2)")
s=s.replace("SK_,.8)","SKM,.8)");g=dict(vars(EF),SKM=hx('2a100c 48201a 6a3626 8a4c32 a86440 c07e52 d69a6a e6b486 f2cea6 fae4c8 ffffff'));exec(s,g)
S=g['skin']();O=EF.sclera();pickle.dump((S,O[0],O[1]),open(A+'eye.pkl','wb'));im=EF.front(S,[O[0]]*9,20);cv2.imwrite(A+'eye.png',cv2.resize(im[...,::-1],None,fx=2,fy=2,interpolation=0))
