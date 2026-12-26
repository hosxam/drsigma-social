"""our man: 78, white beard, striped blue shirt"""
import sys;sys.path[:0]=['/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import facea as FA
FA.LA='/home/claude/px/vid/thumbhose/a/'
FA.PAL['T']=dict(SK=hx('2e120e 54241a 7e3e2a a45c3e c07a54 d6966e e6b088 f2c8a2 fadcc0 feecd8'),LIP=hx('341014 64282a 8c4440 aa5e54 c47a6c dc9a88 efbeac'),IR=hx('1a0c06 341c0e 543018 744626 946236 b48450 d4b07c'),BR=hx('4a4a56 6e6e7c 9494a2 bcbcc8 e0e0e8'))
_bb=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'T');s.K={};X,Y=s.X,s.Y;b=_bb(s.h,s.w);im=s.im;ax=np.abs(X)
        # thin cheeks
        d=np.exp(-(((ax-47)/9.)**2+((Y-752)/17.)**2));k=s.m&(b<d*.97-.02);im[k]=(im[k]*np.array([.74,.66,.64])).astype(np.uint8);d=np.exp(-(((ax-50)/9.)**2+((Y-779)/5.)**2));k=s.m&(b<d*.62-.02);im[k]=np.minimum(255,im[k].astype(int)+[26,20,14]).astype(np.uint8)
        hr=np.sin(X*1.9+np.sign(X)*(745-Y)*.35+1.3*np.sin(Y*.55+X*.12));n=noise(s.h,s.w,1.1,8);top=np.interp(ax,[0,12,24,30,40,50,60,68,76],[748,746.5,741,734,737,745,757,772,790]);low=688+20*np.clip(ax/60,0,1.4)**2.6
        mo=(ax/27.)**2+((Y-729)/8.5)**2<1;q=np.clip(np.minimum((top-Y)/5.,(Y-low)/3.),0,1);s.beard=s.m&~mo&(q>.04)&(q*1.25+.16*n+.12*hr>b);v=np.clip(.44+.17*hr+.09*n+.10*(Y-705)/40-.0045*np.maximum(0,ax-30)+.10*np.clip(1-X/40,0,1)*.6,0,.99);s.bc=ramp(v,hx('484854 6c6c7a 9090a0 b0b0be ceceda e6e6ee fafafe'),.75).astype(np.uint8)
    def draw(s,chew=0.,side=0.,**k):
        key=(round(chew*6),round(side*3),tuple(sorted((a,str(np.round(b,2))) for a,b in k.items())))
        if key in s.K:return s.K[key]
        im=super().face(**k).copy();im[s.beard]=s.bc[s.beard];e=s.beard&~(cv2.erode(s.beard.astype(np.uint8),np.ones((3,3)))>0);im[e]=(im[e]*.8).astype(np.uint8)
        if chew or side:
            X,Y=s.X,s.Y;w=1/(1+np.exp((Y-724)/2.6))*np.clip((Y-672)/22,0,1)*np.clip(1.25-np.abs(X)/85,0,1);p=s.s/1000;dy=5.5*chew*w*p;ck=np.exp(-(((X-40*np.sign(side or 1))/15)**2+((Y-742)/14)**2));dx=(3.*side*w+3.2*abs(side)*ck*np.sign(side or 1))*p
            q=cv2.remap(im,(s.xx-dx).astype(np.float32),(s.yy-dy).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);q[~s.m]=im[~s.m];im=q
        if len(s.K)>60:s.K.clear()
        s.K[key]=im;return im
if __name__=='__main__':
    m=Man('bust');o=[]
    for kw in({},dict(worry=1.,brow=(.3,.3),gaze=(3,0)),dict(open=(.0,.0))):
        a=m.draw(**kw).copy();a[~m.m]=(20,60,50);o.append(a[:520,40:340])
    cv2.imwrite('/home/claude/px/vid/thumbhose/t/m.png',np.concatenate(o,1)[...,::-1])
