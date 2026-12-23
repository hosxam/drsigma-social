"""portrait of the same man: grey hair, grey moustache, glasses, sage shirt"""
import sys,os
sys.path[:0]=['/home/claude/px/vid/steaksoup','/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import oldman as OM
FA=OM.FA
def shirt(im,src=hx('14060e 260a1a 3e1024 5a1830 78223c 96324a b04c5c c86e76 de9a98 f0c6c0 fff0ea'),dst=hx('0c1c18 163028 22463a 32604e 447a62 5a9478 76ac90 98c4aa bcdac6 dcece0 f4faf4')):
    o=im.copy()
    for a,b in zip(src,dst):k=(np.abs(im.astype(int)-a).max(-1)<=1);o[k]=b
    return o
class Him(OM.Man):
    def __init__(s,n):
        super().__init__(n);X,Y=s.X,s.Y;s.im=shirt(s.im);b=OM._bb(s.h,s.w);ax=np.abs(X);u=ax/29.;hr=np.sin(X*2.3+np.sign(X)*(745-Y)*.5);n_=noise(s.h,s.w,1.1,8)
        top=742.5-1.5*u*u-7*np.clip(u-.55,0,1);low=734.5-4.5*u**1.6;q=np.clip(np.minimum((top-Y)/2.2,(Y-low)/1.8),0,1)*(u<1.08);s.beard=s.m&(q*1.3+.12*n_>b);v=np.clip(.50+.18*hr+.08*n_-.10*X/40,0,.99);s.bc=ramp(v,hx('34323a 504e58 6e6c78 92909c b6b4be d8d6de f0eef2'),.75).astype(np.uint8)
        # stubble shade
        k=s.m&(Y<726)&(Y>690)&(ax<58)&(b<.20*np.clip((726-Y)/10,0,1));s.im[k]=(s.im[k]*.72).astype(np.uint8)
    def draw(s,**k):
        im=super().draw(**k).copy();e=1000/s.s;X,Y=s.X,s.Y
        for sd in(-1,1):
            u=(X-sd*36.5)/23.;w=(Y-806)/17.;r=(np.abs(u)**3.2+np.abs(w)**3.2)**(1/3.2);k=s.m&(np.abs(r-1)<max(.055,.8*e/20));im[k]=(26,20,30);k=s.m&(np.abs(r-1.02)<max(.02,.35*e/20))&(X+(-Y+806)<sd*36.5);im[k]=(120,110,130)
            g=s.m&(r<.93)&(np.abs(X-sd*36.5-(Y-806)*.8+7)<2.2)&(OM._bb(s.h,s.w)<.30);im[g]=np.minimum(255,im[g].astype(int)+60).astype(np.uint8)
            t=s.m&(sd*X>59)&(sd*X<78)&(np.abs(Y-811)<max(1.3,e*.8));im[t]=(26,20,30)
        k=s.m&(np.abs(X)<14)&(np.abs(Y-811+X*X*.02)<max(1.4,e*.8));im[k]=(26,20,30);return im
if __name__=='__main__':
    o=[];m=Him('bust')
    for kw in({},dict(worry=.8,brow=(.3,.3)),dict(worry=1.,gaze=(-3,-3))):
        a=m.draw(**kw);a[~m.m]=(20,60,70);a=np.pad(a[:520],((0,max(0,520-a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    d=pickle.load(open('/home/claude/px/vid/psacalendar/a/desk.pkl','rb'));a=d['bg'].copy();a[d['tray'][1]]=d['tray'][0][d['tray'][1]];cv2.polylines(a,[d['sheet'].round().astype(np.int32)],True,(255,255,0),1);o.append(a)
    q=pickle.load(open('/home/claude/px/vid/psacalendar/a/anat.pkl','rb'))
    for i in(0,8):g=q['grow'][i];z=np.full((520,300,3),30,np.uint8);z[:330][g[1]]=g[0][g[1]];o.append(z)
    cv2.imwrite('/home/claude/px/vid/psacalendar/w/m.png',np.concatenate(o,1)[...,::-1])
