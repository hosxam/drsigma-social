"""her: lying on her side under a blanket (sculpted). midwife, face: recoloured from earlier films"""
import sys;sys.path.insert(0,'/home/claude/px/vid/latedip')
from r3 import *
import film3 as F3
from film3 import ramp
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax);OL=(20,12,26)
P_=dict(gold=hx('2a1408 4c260c 744012 9c5e1c c4822c dca444 ecc06a f6d892 fcecc0 fff8e6'),cream=hx('4a3440 745460 9c7c80 c0a49c dcc4b0 eed8c0 f8e8d2 fdf3e2 fffaf0 ffffff'),emer=hx('06200e 0c3a1c 14562c 207240 388e58 5caa76 8cc49c bcdec4 e2f4e6 ffffff'),coral=hx('3a0c14 641a20 922e2c b84a3c d66c54 e89074 f4b498 fcd4be fff0e2 ffffff'))
MSK=hx('3a1610 5e281c 86402c a85c3e c67c54 dc9c70 ecbc92 f8dcba fff0da');LIN=hx('4a5078 6e76a0 98a2c4 c0c8de e0e6f2 fafcff ffffff')
bb=lambda h,w:np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def rec(im,k,pal,ga=1.,off=0.):
    g=(im.astype(float)@np.array([.3,.59,.11]))/255.*ga+off;h,w=g.shape;q=pal[np.clip(np.floor(np.clip(g,0,.999)*len(pal)+bb(h,w)*.7),0,len(pal)-1).astype(int)];out=im.copy();out[k]=q[k];return out.astype(np.uint8)
def dress(im,m,hij,cl,fg=1.25,cg=1.02):
    a=im.astype(int);r,g,b=a[...,0],a[...,1],a[...,2];dark=a.sum(-1)<70;pink=m&~dark&(r>b)&(b>g-2);blue=m&~dark&(b>r+4)
    pink=cv2.medianBlur(pink.astype(np.uint8),3)>0;blue=(cv2.medianBlur(blue.astype(np.uint8),3)>0)&~pink;pink&=m&~dark;blue&=m&~dark;o=rec(im,pink,P_[hij],fg);return rec(o,blue,P_[cl],cg)
