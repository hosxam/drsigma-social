"""our man: 60s, grey hair and moustache, green polo. live face from the eyebrow film with his own palette"""
import sys;sys.path.insert(0,'/home/claude/px/vid/eyebrow')
from geo import *
import facea as FA
FA.LA=AD
FA.PAL['B']=dict(SK=hx('2c100e 502018 783826 9c5236 ba6e46 d08a5c e2a678 f0c096 f9d8b6 feeacc'),LIP=hx('341014 64282a 8c4440 aa5e54 c47a6c dc9a88 efbeac'),IR=hx('1e0e06 3e2210 60381c 82522c a4703e c49860 e4c898'),BR=hx('2c2a30 46444c 64626a 88868e b0aeb6'))
class Man(FA.Man):
    def __init__(s,n):super().__init__(n,'B');s.K={}
    def draw(s,**k):
        key=tuple(sorted((a,str(np.round(b,2))) for a,b in k.items()))
        if key in s.K:return s.K[key]
        im=super().face(**k).copy();X,Y=s.X,s.Y;sm=k.get('smile',0.);u=np.abs(X)/29.;top=742.2-3.2*u**2+.8*np.exp(-(X/3.)**2)*-1.6;bot=731.0-4.6*np.clip(u-.35,0,1)**1.3+sm*2.5*u**2
        hr=np.sin(X*2.0+np.sign(X)*(742-Y)*(.5+1.2*u)*1.1+np.sin(Y*1.7)*.8);b=BB(s.h,s.w);q=np.minimum((top-Y)/2.2,np.minimum((Y-bot)/1.6,(1.04-u)*9));m=(q+.32*hr>b*.7)&(u<1.06)
        sh=np.roll(m,(max(1,int(1.2/s.e)),1),(0,1))&~m&s.m;im[sh]=(im[sh]*.62).astype(np.uint8)
        im[m]=ramp(np.clip(.44+.24*hr+.10*(Y-bot)/8-.10*u,0,.99),hx('24222a 3c3a44 5a5862 7c7a84 a09ea8 c6c4cc e8e6ea'),.7)[m]
        if len(s.K)>60:s.K.clear()
        s.K[key]=im;return im
if __name__=='__main__':
    o=[]
    for n in('bust','head'):
        for kw in({},dict(open=(.0,1.),brow=(-.1,.6),worry=.7),dict(smile=.7,gaze=(1,0))):
            m=Man(n);a=m.draw(**kw).copy();a[~m.m]=(20,60,70);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    cv2.imwrite('/home/claude/px/vid/crumb/t/m.png',np.concatenate(o,1)[...,::-1])
