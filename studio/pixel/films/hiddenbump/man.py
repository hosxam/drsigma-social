"""the man, 59: grey hair, moustache, mustard shirt"""
import sys;sys.path[:0]=['/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import facea as FA
FA.LA='/home/claude/px/vid/hiddenbump/a/'
FA.PAL['H']=dict(SK=hx('2a100c 4a1e16 6e3424 925034 b26c48 cc885e dea47a eec098 f8d8b8 feecd0'),LIP=hx('341014 64282a 8a443e a65c50 c07868 da9888 eebcac'),IR=hx('140a06 2a180c 442814 5e3a1e 7c5230 9c7046 c49c6c'),BR=hx('26242c 3e3c46 5a5862 787680 a09ea8'))
class Man(FA.Man):
    def __init__(s,n):
        super().__init__(n,'H');X,Y=s.X,s.Y;ax=np.abs(X);b=np.tile(B8+.5,(s.h//8+1,s.w//8+1))[:s.h,:s.w];s.K={}
        lo=np.interp(ax,[0,8,20,30,37],[736.5,737,734.5,729,724]);hi=np.interp(ax,[0,3,12,24,33,37],[745,748,748.5,743,735,727]);hr=np.sin(X*2.2+np.sign(X)*(745-Y)*.6);k=s.m&(ax<37)&(Y>lo)&(Y<hi);v=np.clip(.42+.20*hr+.05*(Y-740)+.12*np.clip(-X/40,-1,1)*-1,0,.99);s.mu=k;s.mc=ramp(v,hx('201e26 383640 54525e 74727e 9694a0 bab8c4 dedce6'),.7).astype(np.uint8)
        e=k&~(cv2.erode(k.astype(np.uint8),np.ones((3,3)))>0);s.me=e
    def draw(s,**k):
        key=str(sorted((a,str(np.round(b,1))) for a,b in k.items()))
        if key not in s.K:
            if len(s.K)>50:s.K.clear()
            im=super().face(**k).copy();im[s.mu]=s.mc[s.mu];im[s.me]=(im[s.me]*.55).astype(np.uint8);s.K[key]=im
        return s.K[key]
if __name__=='__main__':
    o=[]
    for n in('bust','head'):
        for kw in({},dict(gaze=(-3,2),brow=(.3,.8),smile=.3),dict(worry=.9,brow=(.3,.3),gaze=(2,-3),open=(.8,.8))):
            m=Man(n);a=m.draw(**kw).copy();a[~m.m]=(20,60,70);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    for n,k in(('gl','stop'),('hand0',None),('gl','up')):
        d=pickle.load(open(f'/home/claude/px/vid/hiddenbump/a/{n}.pkl','rb'));d=d[k] if k else d;a=d['im'].copy();a[~d['m']]=(60,60,70);h,w=a.shape[:2];print(n,k,h,w);z=np.zeros((520,400,3),np.uint8);z[:h,:w]=a[:520,:400];o.append(z)
    cv2.imwrite('/home/claude/px/vid/hiddenbump/t/m.png',np.concatenate(o,1)[...,::-1])
