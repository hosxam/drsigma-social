"""our fisherman: sixties, white knitted cap, short grey beard, sea-green shirt. mouth really opens, jaw drops"""
import sys;sys.path[:0]=['/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import facea as FA
FA.LA='/home/claude/px/vid/longwire/a/'
FA.PAL['E']=dict(SK=hx('200c10 3c1a1a 5c2c26 7c4432 9a5e42 b47a56 ca966e dcb088 eccaa6 f6dfc4'),LIP=hx('280c14 4e2024 743a38 945450 b07268 ca9282 e2b6a2'),IR=hx('1a0c06 2c180c 442816 603c22 7e5634 9e7650 c09c74'),BR=hx('3a383e 56545c 78767e 9c9aa2 c4c2c8'))
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'E');s.K={};X,Y=s.X,s.Y;b=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];im=s.im;ax=np.abs(X)
        d=np.exp(-(((ax-47)/9.)**2+((Y-752)/17.)**2));k=s.m&(b<d*1.05-.02);im[k]=(im[k]*np.array([.74,.66,.64])).astype(np.uint8)
        hr=np.sin(X*2.1+np.sign(X)*(745-Y)*.30+1.3*np.sin(Y*.6+X*.12));n1=noise(s.h,s.w,1.0,8);top=np.interp(ax,[0,12,24,30,40,50,60,68,76],[742,741,736,727,724,731,748,772,796]);low=694+20*np.clip(ax/60,0,1.4)**2.6
        q=np.clip(np.minimum((top-Y)/6.,(Y-low)/3.),0,1);bd=s.m&(q>.04)&(q*1.2+.20*n1+.12*hr>b*1.15);v=np.clip(.52+.17*hr+.10*n1+.10*(Y-705)/40-.0045*np.maximum(0,ax-30),0,.99);im[bd]=ramp(v,hx('34323a 56545e 7c7a84 a2a0aa c8c6ce e6e4e8 fafafc'),.75).astype(np.uint8)[bd]
        # the cap
        edge=842+9*np.clip(1-(ax/80.)**2,0,1)-.0*X;cap=(Y>edge)&(((X)/86.)**2+((Y-846)/74.)**2<1)&(Y<930);rib=np.sin(X*.62+np.sign(X)*(Y-842)*.10);row=np.sin((Y-edge)*.9);v=.66-.0036*X-.0022*(Y-880)+.09*np.where(Y-edge<13,rib,row*np.sin(X*.5+(np.floor((Y-edge)/7)%2)*3))-.22*np.exp(-((Y-edge-13)/1.3)**2)-.35*np.clip(ax/86-.72,0,1)
        s.cap=cap;im[cap]=ramp(np.clip(v,0,.99),hx('3c3a58 64628a 9290b2 bcbcd4 dcdcea f4f2f6 ffffff'),.8).astype(np.uint8)[cap];o=(cv2.dilate(cap.astype(np.uint8),np.ones((3,3)))>0)&~cap;im[o]=(20,10,24);s.m=s.m|cap|(o&s.m);sh=s.m&(Y<=edge)&(Y>edge-7)&(ax<76)&~o;im[sh]=(im[sh]*.66).astype(np.uint8)
        hair=s.m&~cap&(Y>edge-60)&(ax>70)&(Y>820);s.im=im
    def draw(s,mouth=0.,**k):
        key=(round(mouth*8),tuple(sorted((a,str(np.round(b,2))) for a,b in k.items())))
        if key in s.K:return s.K[key]
        im=super().face(mouth=round(mouth*8)/8,**k).copy()
        if mouth>0:
            X,Y=s.X,s.Y;ed=728-11*mouth*.95;w=1/(1+np.exp((Y-ed)/2.2))*np.clip((Y-668)/26,0,1)*np.clip(1.3-np.abs(X)/80,0,1);p=s.s/1000;dy=5.*mouth*w*p;q=cv2.remap(im,s.xx,(s.yy-dy).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);q[~s.m]=im[~s.m];im=q
        im[s.cap]=s.im[s.cap]
        if len(s.K)>40:s.K.clear()
        s.K[key]=im;return im
if __name__=='__main__':
    o=[]
    for n in('bust','head'):
        for kw in({},dict(mouth=1.,brow=(.4,.4)),dict(mouth=.4,worry=.7,brow=(.2,.2),gaze=(0,-2))):
            m=Man(n);a=m.draw(**kw).copy();a[~m.m]=(230,130,100);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    cv2.imwrite('/home/claude/px/vid/longwire/t/man.png',np.concatenate(o,1)[...,::-1])
