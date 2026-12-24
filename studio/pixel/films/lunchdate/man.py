"""our man: mid forties, neat black beard with a little grey at the chin, royal blue shirt"""
import sys;sys.path[:0]=['/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import facea as FA
FA.LA='/home/claude/px/vid/lunchdate/a/'
FA.PAL['L']=dict(SK=(np.array(hx('3a1214 5e2220 86392c aa553c c87350 de9068 eeac82 f8c69e fddcbc ffeeda'),float)*.72+hx('1c0c0a 341a14 4e2a1e 6a3e2a 865438 a06c48 b8845c cc9e76 deb894 eed2b4')*.28).astype(np.uint8),LIP=hx('341014 64282a 8c4440 aa5e54 c47a6c dc9a88 efbeac'),IR=hx('1a0c06 341c0e 543018 744626 946236 b48450 d4b07c'),BR=hx('0a080c 141116 211d23 35313a 545058'))
_bb=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'L');s.K={};X,Y=s.X,s.Y;b=_bb(s.h,s.w);im=s.im;ax=np.abs(X)
        hr=np.sin(X*1.9+np.sign(X)*(745-Y)*.35+1.3*np.sin(Y*.55+X*.12));n=noise(s.h,s.w,1.1,8);top=np.interp(ax,[0,12,24,30,40,50,60,68,76],[748,746.5,741,734,737,745,757,772,790]);low=688+20*np.clip(ax/60,0,1.4)**2.6
        mo=(ax/27.)**2+((Y-729)/8.5)**2<1;q=np.clip(np.minimum((top-Y)/5.,(Y-low)/3.),0,1);s.beard=s.m&~mo&(q>.04)&(q*1.25+.16*n+.12*hr>b);v=np.clip(.44+.17*hr+.09*n+.10*(Y-705)/40-.0045*np.maximum(0,ax-30)+.10*np.clip(1-X/40,0,1)*.6,0,.99);s.bc=np.where(((X/19.)**2+((Y-700)/15.)**2+.45*hr-.25*n<.62)[...,None],ramp(v,hx('3a383e 5a585e 807e86 a6a4ac c8c6ce'),.75),ramp(v,hx('08070a 121014 1e1b20 2c282e 3e3a42 565058'),.75)).astype(np.uint8)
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
    o=[]
    for n in('bust','head'):
        for kw in({},dict(chew=1.,side=1.,gaze=(0,-2)),dict(chew=.3,side=-1.,worry=.7,brow=(.2,.2))):
            m=Man(n);a=m.draw(**kw).copy();a[~m.m]=(20,60,70);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    cv2.imwrite('/home/claude/px/vid/lunchdate/t/m.png',np.concatenate(o,1)[...,::-1])
