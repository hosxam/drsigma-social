"""our man, late fifties: dark hair going grey, full short beard, pale pyjamas. painted live"""
import sys;sys.path[:0]=['/home/claude/px/vid/toofastdown','/home/claude/px','/home/claude/px/vid/eyebrow']
from kit import *
import facea as FA
AD='/home/claude/px/vid/toofastdown/a/'
FA.LA=AD
FA.PAL['D']=dict(SK=hx('200c08 3a1a12 58301f 784630 966044 b07a5a c89674 dcb294 ecccb4 f8e4d2'),LIP=hx('2c0c10 502022 743834 905048 aa6a5e c48a7a dcaa9a'),IR=hx('140a06 2a1608 44260e 60381a 7e5028 9c6c3c bc9058'),BR=hx('0c0a0c 1a1618 2a2426 403a3c 5c5656'))
BRD=hx('0a080a 151114 221d20 342d30 4a4346 6a6264 928a8a')
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'D');s.K={};X,Y=s.X,s.Y;h,w=s.h,s.w;r=np.random.default_rng(7);aX=np.abs(X);bb=np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
        from scipy.ndimage import gaussian_filter as gf
        fz=gf(r.standard_normal((h,w)),(1.3*s.s/1350,.6));fz/=fz.std()
        yc=np.interp(aX,[0,20,27,38,52,62,70,78],[720,721,742,748,756,768,796,826])+1.3*fz;lo=np.interp(aX,[0,30,58,76],[664,672,692,722])+2*fz
        b=(Y<yc)&(Y>lo)&~((aX>66.5)&(Y>742));ms=(aX<30)&(Y<754.-.004*aX**2+.8*fz)&(Y>742.6-.16*aX);lipz=((X/28.)**2+((Y-729.5)/13.)**2)<1;b=(b&~lipz)|ms;s.m=s.m&~((aX>79)&(Y>778)&(Y<846));s.brd=b&s.m
        fl=np.sin(X*1.7+np.sin(Y*.22)*2.0+Y*.35*np.sign(X))*.45+.42*fz;L=s.im.mean(-1)/235.;gr=np.exp(-((aX-16)/11)**2)*(Y<718)*.30;s.bv=.10+.40*L+.11*fl+gr;s.bi=ramp(np.clip(s.bv,0,.99),BRD,.8);s.ed=s.m&~b&(Y<yc+6)&(Y>yc)&(bb<.4)&~lipz&(Y<800)
    def draw(s,**k):
        key=tuple(sorted((a,str(np.round(b,2))) for a,b in k.items()))
        if key in s.K:return s.K[key]
        im=super().face(**k).copy();im[s.ed]=(im[s.ed]*.62).astype(np.uint8);im[s.brd]=s.bi[s.brd]
        if len(s.K)>60:s.K.clear()
        s.K[key]=im;return im
if __name__=='__main__':
    o=[]
    for n in('bust','head'):
        for kw in({},dict(open=(1.12,1.12),brow=(.7,.7),worry=.9,mouth=.4),dict(open=(1.15,1.15),gaze=(1.5,1.2),brow=(.5,.5),worry=1.)):
            m=Man(n);a=m.draw(**kw).copy();a[~m.m]=(20,24,70);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    cv2.imwrite('/home/claude/px/vid/toofastdown/t/man.png',np.concatenate(o,1)[...,::-1])
