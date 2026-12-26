"""our fisherman: sixties, white knitted cap, short grey beard, sea-green shirt. mouth really opens, jaw drops"""
import sys;sys.path[:0]=['/home/claude/px/vid/datestone','/home/claude/px']
from kit import *
import facea as FA
FA.LA='/home/claude/px/vid/datestone/a/'
FA.PAL['D']=dict(SK=hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc'),LIP=hx('280c14 4e2024 743a38 945450 b07268 ca9282 e2b6a2'),IR=hx('1a0c06 2c180c 442816 603c22 7e5634 9e7650 c09c74'),BR=hx('3a383e 56545c 78767e 9c9aa2 c4c2c8'))
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'D');s.K={};X,Y=s.X,s.Y;b=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];im=s.im;ax=np.abs(X)
        d=np.exp(-(((ax-47)/9.)**2+((Y-752)/17.)**2));k=s.m&(b<d*1.05-.02);im[k]=(im[k]*np.array([.74,.66,.64])).astype(np.uint8)
        n1=noise(s.h,s.w,.6,8);hr=np.sin(X*2.3+np.sign(X)*(Y-748)*.9+n1*.8)
        jaw=s.m&(ax<62)&(Y<742-.12*ax)&(Y>692)&(((X/30)**2+((Y-733)/11)**2)>1);k=jaw&(n1>1.25);im[k]=(im[k]*.66+np.array([150,150,160])*.26).astype(np.uint8)
        top=np.interp(ax,[0,3,10,22,31],[754,757,756,750,741]);low=np.interp(ax,[0,10,22,31],[744.5,744,741,738]);q=np.clip(np.minimum((top-Y)/2.2,(Y-low)/2.2),0,1);bd=s.m&(ax<31)&(q>.05)&(q*1.3+.12*n1>b);v=np.clip(.50+.2*hr+.10*n1-.004*X,0,.99);im[bd]=ramp(v,hx('34323a 56545e 7c7a84 a2a0aa c8c6ce e6e4e8'),.75).astype(np.uint8)[bd]
        # the cap
        edge=841+16*np.clip(1-(ax/84.)**2,0,1);cap=(Y>edge)&((X/88.)**2+((Y-846)/72.)**2<1)&(Y<930);vl=841-7*np.clip(1-(ax/80.)**2,0,1);vis=(ax<82)&(Y>vl)&(Y<edge+3);seam=np.abs(np.abs(X)-34*np.clip(1-(Y-846)/74,0,1)**.6)<.9
        v=np.where(vis,.42-.0022*X+.35*np.exp(-((Y-edge+1)/2.6)**2),.60-.0034*X-.0016*(Y-880)-.25*seam-.35*np.clip(ax/88-.72,0,1)+.03*noise(s.h,s.w,1.,4));cap=cap|vis
        s.m=s.m&~((Y>edge)&~cap&(Y>850));s.cap=cap;im[cap]=ramp(np.clip(v,0,.99),hx('040816 08102a 0e1c40 162a5a 20407a 34609c 5484bc'),.8).astype(np.uint8)[cap];o=(cv2.dilate(cap.astype(np.uint8),np.ones((3,3)))>0)&~cap;im[o]=(20,10,24);s.m=s.m|cap|(o&s.m);sh=s.m&(Y<=vl)&(Y>vl-9)&(ax<76)&~o;im[sh]=(im[sh]*.66).astype(np.uint8)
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
    cv2.imwrite('/home/claude/px/vid/datestone/t/man.png',np.concatenate(o,1)[...,::-1])
