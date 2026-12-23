import sys;sys.path[:0]=['/home/claude/px/vid/steaksoup','/home/claude/px/vid/eyebrow','/home/claude/px/vid/psacalendar']
from kit import *
import oldman as OM
from manp import shirt
PJ=hx('0c1430 16224a 223468 324c88 4668a6 6286be 82a4d2 a6c2e2 c8dcee e4eff8 ffffff')
class Face(OM.Man):
    def __init__(s,n):
        super().__init__(n);a=s.im.copy();s.im=shirt(s.im,dst=PJ);k=(a!=s.im).any(-1);u=((s.X+.15*(s.Y-690)*np.sign(s.X))/13.)%1;q=k&(u<.24);s.im[q]=np.clip(s.im[q]*np.array([1.25,.62,.62])+np.array([50,0,10]),0,255).astype(np.uint8);b=OM._bb(s.h,s.w);s.nose=s.m&(np.exp(-((s.X/17)**2+((s.Y-770)/17)**2))*.9>b);s.chk=s.m&(np.exp(-(((np.abs(s.X)-36)/15)**2+((s.Y-770)/12)**2))*.45>b)
    def pic(s,cold=0.,**k):
        im=s.draw(**k)
        if cold>0:im=im.copy();im[s.nose]=np.clip(im[s.nose]*np.array([1.12,.66,.62])+np.array([22,0,0]),0,255).astype(np.uint8);im[s.chk]=np.clip(im[s.chk]*np.array([1.08,.80,.78])+[8,0,0],0,255).astype(np.uint8)
        return im
if __name__=='__main__':
    import time;m=Face('bust');o=[];t=time.time()
    for kw in(dict(open=(.22,.22),worry=1.,brow=(.1,.1),mouth=.45),dict(open=(.75,.75),worry=.8,brow=(.4,.4),mouth=0),dict(cold=1,open=(.55,.55),worry=.6),dict(cold=1,open=(.0,.0),worry=1.,mouth=.9),dict(open=(0.,0.),brow=(.25,.25),mouth=.55,smile=.3),dict(open=(1.,1.),smile=1.)):
        a=m.pic(**kw).copy();a[~m.m]=(90,40,70);a=np.pad(a[:520],((0,520-min(520,a.shape[0])),(0,0),(0,0)));c=(a.shape[1]-300)//2;o.append(a[:,c:c+300])
    print((time.time()-t)/6,m.m.shape);cv2.imwrite('/home/claude/px/vid/strawgland/w/face.png',np.concatenate(o,1)[...,::-1])
