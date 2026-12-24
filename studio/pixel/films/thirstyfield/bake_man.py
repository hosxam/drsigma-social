import os;os.chdir("/home/claude/px")
import sys;sys.path[:0]=['/home/claude/px/vid/movedstart','/home/claude/px/mesh','/home/claude/px'];import art
import bake2 as B,bake as BB,pickle,cv2,numpy as np,inspect
from organ import hx
A='/home/claude/px/vid/thirstyfield/a/'
SHT=hx('0c1030 161e4c 22306e 304690 4260b0 5a7cca 7a9ade 9ebaec c4d8f6 e4eefc ffffff')
SKN=hx('2a100c 48201a 6a3626 8a4c32 a86440 c07e52 d69a6a e6b486 f2ceA6 fae4c8 ffffff')
HR=hx('08080c 100f16 191722 24212e 322e3c 443f4e 5c5666 7a7484 9a96a4 bab8c2 d8d8e0');B.GREY=HR
B.layers=lambda k:[('h_skinc','.',SKN,'skin'),('h_hair','.',HR,'skin'),('h_trou','.',BB.NAVY,'bone'),('h_shirt','.',SHT,'bone')]
q=inspect.getsource(B.bust);q=q.replace("[.757,.757,.763,.788,.814])-y)/.007","[.7575,.7575,.760,.781,.806])-y)/.016").replace("((ax/.030)**2+((y-.729)/.0125)**2)<1","((ax/.027)**2+((y-.7285)/.0088)**2)<1").replace("hn*.24+.42","hn*.27+.40");assert '(0,.665,0.)' in q;q=q.replace('(0,.665,0.)','(0,.687,0.)');exec(q,B.__dict__)
os.chdir('/home/claude/px/mesh')
d=B.bust(2);pickle.dump(d,open(A+'man.pkl','wb'));i=d['im'].copy();i[~d['m']]=20;cv2.imwrite(A+'man.png',cv2.resize(i[...,::-1],None,fx=2,fy=2,interpolation=0))
