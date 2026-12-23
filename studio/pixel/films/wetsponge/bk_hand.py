"""gloved hand, seen from the thumb side, closing on the tube clamp"""
from dhands import *
import time;t0=time.time();LAT,U_,NN=lat,u,n
GLV=hx('0c1040 1a2468 2c3c92 4258b8 5e78d4 7e98e6 a2b8f2 c6d6fa e4ecfe ffffff')
def pal(o):
    h,w=o['m'].shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=GLV[np.clip(np.floor(np.clip(o['v']*.86,0,.999)*10+b*.62),0,9).astype(int)];im[o['e']]=(10,12,44);return im.astype(np.uint8)
OPN=dict(curl={2:(30,30,14),3:(34,32,16),4:(40,36,20),5:(46,38,22),1:(-10,0,0)},spr={2:3,3:0,4:-2,5:-4,1:22},op=(34,-14),flex=-6)
CLS=dict(curl={2:(52,48,26),3:(56,50,28),4:(62,52,30),5:(68,54,30),1:(8,14,12)},spr={2:3,3:0,4:-2,5:-4,1:6},op=(38,-4),flex=-6)
mixd=lambda a,b,k:dict(curl={f:tuple(x*(1-k)+y*k for x,y in zip(a['curl'][f],b['curl'][f])) for f in a['curl']},spr={f:a['spr'][f]*(1-k)+b['spr'][f]*k for f in a['spr']},op=tuple(x*(1-k)+y*k for x,y in zip(a['op'],b['op'])),flex=a['flex'])
def go(k,z=None,up=None,aon=10,W=340,H=340,ext=3.0,c=None):
    z=LAT*.8-U_*.4 if z is None else z;up=U_-NN*.3 if up is None else up;R=Rv(up,z);o=shotd(None,R,wr+U_*.35+NN*.10 if c is None else c,ext,W,H,aon,sub=2 if aon>6 else 1,**mixd(OPN,CLS,k));return dict(im=pal(o),m=o['m'],idx=[float(x) for x in o['jp'][2][3]],th=[float(x) for x in o['jp'][1][3]],wr=[float(x) for x in o['wr']])
if __name__=='__main__':
    if 'test' in sys.argv:
        I=[go(k,z,up,4) for k,z,up in((0,None,None),(1,None,None),(1,LAT*.8+D_*.4,None),(1,LAT*.7+NN*.7,NN*.4+U_),(1,LAT*.8-U_*.4,U_-NN*.3))]
    else:I=[go(k) for k in(0,.33,.66,1.)];pickle.dump(I,open(OUT+'a/hand.pkl','wb'))
    o=[]
    for d in I:a=d['im'].copy();a[~d['m']]=(200,170,120);cv2.circle(a,tuple(map(int,d['idx'])),3,(255,0,0),-1);cv2.circle(a,tuple(map(int,d['th'])),3,(0,160,0),-1);o.append(a);print(d['idx'],d['th'],d['wr'])
    cv2.imwrite(OUT+'t/hand.png',np.concatenate(o,1)[...,::-1]);print(time.time()-t0)
