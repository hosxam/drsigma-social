import numpy as np
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
_B=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64.-.5
SK=hx('2a0d12 4c1a1c 74302a 9a4a38 ba664a d48660 e6a67c f2c29a fadcb8 fff0d8')
RD=hx('340c14 5e1a22 8a3030 ae4840 ca6452 de826a eca088 f6bca4 fcd6c0 ffecdc')
GLV=hx('06122e 0c2250 143a7c 1e58a8 3078c8 509adc 7cbaec a8d6f6 d2ecfc ffffff')
SLV=hx('060c2c 0c1648 142268 1c3288 2646aa 345ec8 4c7cde 6e9cec 98bcf6 c4dafc')
def bb(h,w):return np.tile(_B,(h//8+1,w//8+1))[:h,:w]
def skin(o,glove=False,sleeve=None,red=0.):
    """sleeve = position along the arm (hand units, 0 = wrist) below which it is cloth"""
    h,w=o['m'].shape;b=bb(h,w);v=np.clip(o['v'],0,.999);ix=np.clip(np.floor(v*10+b*.62),0,9).astype(int)
    if glove:im=GLV[np.clip(np.floor((v*.92+.03)*10+b*.6),0,9).astype(int)]
    else:
        im=SK[ix];k=(o['red']*.85+red+b*.7>.46);im[k]=RD[ix][k];k=o['nail']>0;im[k]=np.clip(im[k]*.72+np.array([255,222,216])*.27,0,255);k=o['ne'];im[k]=im[k]*np.array([.80,.66,.62])
    im[o['e']]=(12,20,50) if glove else (40,12,20)
    if sleeve is not None:
        a=o['a'];k=o['m']&(a<sleeve);f=.10*np.sin(a*52+o['b']*7+2*np.sin(o['b']*9));q=np.clip(np.floor((v*.85+f)*10+b*.7),0,9).astype(int);im[k]=SLV[q][k];cf=k&(a>sleeve-.09);im[cf]=SLV[np.clip(q-1,0,9)][cf];im[k&(a>sleeve-.012)]=(8,14,44);im[k&(np.abs(a-sleeve+.09)<.008)]=(12,22,64)
    return im.astype(np.uint8)
