from hands import *
import hands as HD,time
from body import TAN
t0=time.time();LAT,U_,NN=lat,u,n
YNG=hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc')
HV=dict(curl={2:(30,38,22),3:(38,42,24),4:(44,46,26),5:(50,46,26),1:(-6,10,14)},spr={2:4,3:0,4:-3,5:-6,1:16},op=(4,-4),flex=-10)
PR=dict(curl={2:(32,42,24),3:(40,46,26),4:(46,50,28),5:(52,50,28),1:(-10,-4,-14)},spr={2:4,3:0,4:-3,5:-6,1:36},op=(-6,-4),flex=-4)
mixd=lambda a,b,k:dict(curl={f:tuple(x*(1-k)+y*k for x,y in zip(a['curl'][f],b['curl'][f])) for f in a['curl']},spr={f:a['spr'][f]*(1-k)+b['spr'][f]*k for f in a['spr']},op=tuple(x*(1-k)+y*k for x,y in zip(a['op'],b['op'])),flex=a['flex']*(1-k)+b['flex']*k)
def go(pal,k,W=330,H=330,ext=4.3,ang=40,aon=10):
    HD.P_OA=np.array(pal,float)[:10];up=-U_*np.cos(np.radians(ang))+LAT*np.sin(np.radians(ang));R=Rv(up,D_+LAT*.45-U_*.1);o=shotd(None,R,wr-U_*.10,ext,W,H,aon,sub=2 if aon>6 else 1,lx=-1,**mixd(HV,PR,k));q=paint(o,'oa');tip=o['jp'][1][3];return dict(im=np.ascontiguousarray(q[:,::-1]),m=np.ascontiguousarray(o['m'][:,::-1]),tip=(W-1-float(tip[0]),float(tip[1])))
if __name__=='__main__':
    if 'test' in sys.argv:
        I=[go(TAN,k,ang=a,aon=5) for k,a in((0,48),(1,48),(1,70),(1,25))]
    else:
        I=[go(TAN,k) for k in(0,.33,.66,1.)];J=[go(YNG,k) for k in(0,.33,.66,1.)];pickle.dump(dict(A=I,B=J),open(OUT+'a/hand.pkl','wb'))
    o=[]
    for d in I:a=d['im'].copy();a[~d['m']]=(60,80,96);cv2.circle(a,tuple(int(z) for z in d['tip']),3,(255,0,0),-1);o.append(a)
    cv2.imwrite(OUT+'t/t2.png',np.concatenate(o,1)[...,::-1]);print(time.time()-t0)
