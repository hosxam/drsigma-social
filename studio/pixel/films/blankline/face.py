"""his face from the front: sixty, grey moustache, patient gown"""
import sys;sys.path[:0]=['/home/claude/px/vid/blankline','/home/claude/px']
from kit import *
import facea as FA
FA.LA='/home/claude/px/vid/blankline/a/'
FA.PAL['E']=dict(SK=hx('3a1612 5a2620 80402e a2583e be7452 d49070 e6ae8c f2c8a6 fadcc0 feeedc'),LIP=hx('3a1218 6a2c2c 924844 b06258 c87e70 dea08e f0c4b2'),IR=hx('101c1e 20383c 36585c 52787a 74989a 9cbab8 cadcd8'),BR=hx('54545e 787882 9c9ca6 c0c0c8 e4e4ea'))
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'E');X,Y=s.X,s.Y;b=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];ax=np.abs(X);hr=np.sin(X*1.7+np.sign(X)*(745-Y)*.5+1.2*np.sin(Y*.5));n_=noise(s.h,s.w,1.,8)
        up=747.5-.0065*ax**2+1.2*n_;lo=732.5-.012*ax**2-.6*hr+np.where(ax<4,1.5,0);q=np.clip(np.minimum(up-Y,Y-lo)/2.2,0,1)*np.clip((33-ax)/5,0,1);s.beard=s.m&(q>.05)&(q*1.3+.1*hr>b);v=np.clip(.46+.20*hr+.09*n_-.10*(ax/33)+.012*(Y-738),0,.99);s.bc=ramp(v,hx('54545f 7a7a86 9e9eaa bebec8 dadae0 f0f0f4 ffffff'),.75).astype(np.uint8);s.K={}
    def draw(s,**k):
        key=tuple(sorted((a,str(np.round(b,2))) for a,b in k.items()))
        if key in s.K:return s.K[key]
        im=super().face(**k).copy();im[s.beard]=s.bc[s.beard]
        if len(s.K)>40:s.K.clear()
        s.K[key]=im;return im
if __name__=='__main__':
    o=[]
    for n in('bust','head'):
        for kw in(dict(gaze=(0,-2),worry=.8,open=(1.05,1.05),mouth=.25),dict(smile=1,mouth=.6,open=(.75,.75))):
            m=Man(n);a=m.draw(**kw).copy();a[~m.m]=(20,60,50);a=a[:520];c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    cv2.imwrite('/home/claude/px/vid/blankline/t/face.png',np.concatenate(o,1)[...,::-1])
