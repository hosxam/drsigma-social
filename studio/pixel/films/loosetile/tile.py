"""the glazed tile pattern used on every wall of the film (u,v in tiles)"""
import numpy as np
hx=lambda s:np.array([[int(c[i:i+2],16) for i in(0,2,4)] for c in s.split()],float)
IV=hx('5a5a74 7c7c92 9c9aa8 b8b4ba d0cac8 e2dcd2 efe8da f8f3e6 fdfaf0 ffffff');CB=hx('060c34 0a1650 10246e 183690 244cb0 3a68c8 5c88dc 88ace8 b8d0f4 e8f2ff')
OC=hx('4a2404 743c08 9c580e c07816 de9a26 f0b840 fad068 fee498 fff2c8 ffffff');GR=hx('04241c 083a2c 0e523c 176c4e 288864 46a47e 70c09c a0d8bc d0eedc f4fff8')
def tile(u,v,s,bb):
    """s shade 0..1, bb dither -.5...5 -> rgb float"""
    i,j=np.floor(u),np.floor(v);x,y=np.abs(u-i-.5),np.abs(v-j-.5);m,d=np.maximum(x,y),x+y;q=lambda p,w:p[np.clip(np.floor(np.clip(w,0,.999)*10+bb*.8),0,9).astype(int)].astype(float)
    h=np.sin(i*12.9898+j*78.233)*43758.5;h=(h-np.floor(h)-.5)*.16;gl=.22*np.exp(-(((u-i-.30)/.16)**2+((v-j-.72)/.10)**2));w=s+h+gl
    o=q(IV,w+.12);st=(m<.285)|(d<.405);k=st;o[k]=q(CB,w-.02)[k];k=(m<.185)|(d<.262);o[k]=q(IV,w+.1)[k];k=(m<.13)|(d<.185);o[k]=q(OC,w)[k]
    k=(.5-x)+(.5-y)<.20;o[k]=q(GR,w-.04)[k];k=(m>.40)&(m<.435)&~((.5-x)+(.5-y)<.24);o[k]=q(CB,w+.12)[k];k=m>.478;o[k]=o[k]*0+np.array([84,78,96])*(.5+.7*np.clip(s,0,1))[k][:,None] if np.ndim(s) else np.array([84,78,96])
    return o
