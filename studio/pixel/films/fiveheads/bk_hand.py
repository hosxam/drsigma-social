"""back of her hand from above, sleeve on the forearm; k = how hard it was hit"""
import sys;sys.path.insert(0,'/home/claude/px/vid/fiveheads')
from dhands import *
import time;t0=time.time();HE='/home/claude/px/vid/fiveheads/'
SKB_=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2 ffffff')
def pt(o):
    h,w=o['m'].shape;bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];im=SKB_[np.clip(np.floor(np.clip(o['v'],0,.999)*11+bb*.7),0,10).astype(int)].astype(float);k=o['nail']>0;im[k]=np.clip(im[k]*.72+np.array([255,214,204])*.28,0,255);im[o['ne']]*=.72;im[o['e']]=(30,10,18);return np.clip(im,0,255).astype(np.uint8)
def go(w,h,ext,aon):
    R=Rv(u*.90-lat*.42,D_+lat*.20-u*.10);o=[]
    for k in(0,.5,1.):
        p=pose(.80+.05*k,'oa');p=dict(p);p['curl']=dict(p['curl']);d=shotd(None,R,wr+u*.52+lat*.0,ext,w,h,aon,**p);im=pt(d);c=(FJ[3][0]*.55+wr*.45+D_*.1);q=np.asarray(d['jp'][3][0])*.52+np.asarray(d['wr'])*.48;o.append(dict(im=im,m=d['m'],c=(float(q[0]),float(q[1])),wr=tuple(map(float,d['wr'])),a=d['a'],kn=tuple(map(float,d['jp'][3][0]))));print(k,o[-1]['c'],o[-1]['wr'],time.time()-t0,flush=True)
    return o
if __name__=='__main__':
    if 't' in sys.argv:o=go(150,260,2.0,5)
    else:o=go(300,520,2.15,16);pickle.dump(o,open(HE+'a/hand.pkl','wb'))
    I=[]
    for q in o:a=q['im'].copy();a[~q['m']]=(60,120,120);cv2.circle(a,tuple(int(z) for z in q['c']),3,(255,0,0),1);cv2.circle(a,tuple(int(z) for z in q['wr']),3,(0,0,255),1);I.append(a)
    cv2.imwrite(HE+'t/hand.png',np.concatenate(I,1)[...,::-1])
