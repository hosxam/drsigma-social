"""our man, 72: brown skin, short white beard, green jumper with cream bands"""
import sys;sys.path[:0]=['/home/claude/px/vid/steaksoup','/home/claude/px/vid/eyebrow','/home/claude/px']
from kit import *
import oldman as OM
FA=OM.FA
FA.PAL['D']=dict(FA.PAL['D'],SK=hx('200e0a 3a1c12 582e1c 764228 925a38 ac744a c49062 d8ae82 eccaa6 fae6cc'),LIP=hx('2c100e 4e2220 6e3630 8a4c42 a66658 c08674 daac98'))
SH=hx('04160e 08261a 0e3a28 165038 206a4a 2e845e 469e76 6ab894 98d0b4 c8e8d6 f2fcf6');SRC=hx('14060e 260a1a 3e1024 5a1830 78223c 96324a b04c5c c86e76 de9a98 f0c6c0 fff0ea')
class Face(OM.Man):
    def __init__(s,n='bust'):
        super().__init__(n);o=s.im.copy();q=np.zeros(s.m.shape,bool)
        for a,b in zip(SRC,SH):k=(np.abs(s.im.astype(int)-a).max(-1)<=1);o[k]=b;q|=k
        s.im=o;u=((s.Y+.05*np.abs(s.X)-655)/22.)%1;k=q&(u<.32);g=(o.astype(float)@np.array([.3,.59,.11])/255)[...,None];o[k]=np.clip(np.array([252,240,214])*(.34+1.0*g)+8,0,255).astype(np.uint8)[k]
        s.bc=np.clip(s.bc.astype(float)*1.18+12,0,255).astype(np.uint8)
def canvas(f,bg,**kw):
    a=f.draw(**kw);h,w=f.m.shape;im=bg.copy();c=(w-300)//2;A,M_=a[:,c:c+300],f.m[:,c:c+300];h=min(h,520);im[520-h:][M_[:h]]=A[:h][M_[:h]] if h<520 else A[:520][M_[:520]];return im
if __name__=='__main__':
    m=Face();bg=np.zeros((520,300,3),np.uint8)+[90,150,150];bg=bg.astype(np.uint8);print(m.m.shape)
    cv2.imwrite('/home/claude/px/vid/thinpouch/w/face.png',np.concatenate([canvas(m,bg,**k) for k in({},dict(open=(.0,.0)),dict(open=(.85,.85),worry=.5,brow=(.3,.3)),dict(gaze=(0,-4),worry=.2))],1)[...,::-1])
