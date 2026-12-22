"""the real heart, front view, beating; plus where the starved muscle sits, and a close view of its front artery"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
import os;os.chdir('/home/claude/px/mesh')
import hrt,pickle,time
from hrt import *
A_='/home/claude/px/vid/sofastairs/a/';t0=time.time();cap={};c0=hrt.cast
def c_(*a):r=c0(*a);cap['r']=r;cap['R']=a[1];return r
hrt.cast=c_
def one(ph,**k):
    V=hrt.deform(ph);im,m=hrt.paint(V,**k);I,t,N,P=cap['r'];mt=np.where(t>=0,hrt.M0[t],0);X=P@cap['R']+np.array(k['cen']);return im,m,mt.astype(np.int8),X.astype(np.float16)
K=dict(w=270,h=420,ext=.215,cen=(.012,.486,.03),yaw=-14,pitch=4,aon=10)
Z=dict(w=300,h=520,ext=.115,cen=(.034,.474,.05),yaw=-22,pitch=4,aon=12)
if __name__=='__main__':
    o={'beat':[one(i/16,**K) for i in range(16)]};print(time.time()-t0,flush=True);o['zoom']=[one(i/8,**Z) for i in range(8)];pickle.dump(o,open(A_+'heart.pkl','wb'));print(time.time()-t0)
    a=[]
    for d in(o['beat'][0],o['beat'][6]):x=d[0].copy();x[~d[1]]=(13,17,25);a.append(np.pad(x,((0,100),(0,0),(0,0))))
    for d in(o['zoom'][0],o['zoom'][3]):x=d[0].copy();x[~d[1]]=(13,17,25);a.append(x);x=x.copy();x[d[2]==7]=(0,255,0);a.append(x)
    cv2.imwrite('/home/claude/px/vid/sofastairs/tmp/h.png',np.concatenate(a,1)[...,::-1])
