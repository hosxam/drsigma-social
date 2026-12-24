"""her open palm with one tablet, and the fingers closing over it (seen from above); a reaching hand"""
import sys;sys.path.insert(0,'/home/claude/px/vid/brakefoot')
from hcup import *
import hcup as HC,time
t0=time.time();HC.SLV=hx('04180e 08281a 0e3e28 145838 1e744a 309060 4eac7a 78c69a a6deba d2f0da')
FLAT=dict(curl={2:(12,16,10),3:(12,17,10),4:(14,20,12),5:(18,22,14),1:(4,8,8)},spr={2:6,3:1,4:-4,5:-11,1:2},op=(16,0),flex=-6)
SHUT=dict(curl={2:(62,78,50),3:(64,80,52),4:(66,80,52),5:(68,78,50),1:(14,30,36)},spr={2:1,3:0,4:-1,5:-3,1:0},op=(44,-6),flex=4)
w,h,ppm=330,560,190.
if __name__=='__main__':
    q='q' in sys.argv;z=NN*.95-U_*.25;R=Rv(U_,z);o=[]
    for k in((0,1) if q else (0,.2,.42,.64,.84,1)):
        d=scene(R,wr+U_*.62+LAT*.03,h/ppm,w,h,mixd(FLAT,SHUT,k),cup=False,lx=-1,aon=5 if q else 14);o.append(d);print(k,round(time.time()-t0,1),{f:[tuple(int(x) for x in p) for p in v] for f,v in d['jp'].items()},flush=True)
    if not q:pickle.dump(o,open(OUT+'a/hand.pkl','wb'))
    I=[]
    for d in o:a=d['im'].copy();a[~d['m']]=(60,60,90);I.append(a)
    cv2.imwrite(OUT+'t/hand.png',np.concatenate(I,1)[...,::-1])
