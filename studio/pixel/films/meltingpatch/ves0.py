"""painted insides: a vein that opens, the blocked artery and the balloon, the drip"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
import kit
_b=kit._b;X,Y=X_,Y_
HERE='/home/claude/px/vid/meltingpatch/'
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
def ball(r,pal,line=(20,3,10)):
    n=int(r*2+5)|1;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);M.blob(im,n//2,n//2,r,r,hx(pal) if isinstance(pal,str) else pal,line);a=(im!=(1,2,3)).any(-1);return np.dstack([im,a*255]).astype(np.uint8)
RC=RB[0];RCB=[]
for s in RC:                                              # blue-ish red cells: blood that still needs oxygen
    q=s.copy();g=q[...,:3].astype(float);q[...,:3]=np.clip(g*[.66,.52,.95]+[8,0,34],0,255);RCB.append(q)
AIRB=[ball(r,OX,(8,20,40)) for r in(2.4,3.2,4.2,5.2)];THN=[ball(r,'06343a 0b6a68 14a890 46e8b8 b4ffe0 ffffff',(4,24,30)) for r in(3.0,4.2,5.4)]
def wall(d,s,seed=1,pal=0,empty=None):
    """vessel wall in layers. d = distance outside the lumen edge, s = distance along it"""
    n=noise(H,W,2,seed);n3=noise(H,W,7,seed+1);INT=hx('6a2038 a03c50 cc6a72 eea09a fcd2c4 fff0e6');MUS_=hx('2c0612 541020 821e2c ae363c d25c54 f09078 ffc4a8');ADV=hx('4a2418 7a4428 a86c40 cc9a64 e8c896 faeccc') if pal==0 else hx('2a1c3a 48305a 6a4a7e 8e6ca0 b498c0 dcc8e0')
    im=np.zeros((H,W,3),np.uint8);p=(s/27)%1;c=.5+.22*np.cos((p-.5)*2*np.pi)+.03*n-.055*(d-2);a=ramp(np.clip(c+.2,0,.99),INT,.6);im[:]=a
    nu=(np.abs(p-.5)<.20)&(np.abs(d-6-1.2*np.cos((p-.5)*6))<2.1);im[nu]=(96,40,104);im[nu&(d<5.6)]=(158,88,156);im[(p<.06)&(d>1.5)]=(96,20,40);im[d<1.7]=(255,226,214)
    k=(d>10)&(d<=12.4);im[k]=(58,10,28);im[k&((s+4*np.sin(s*.5))%9<5)]=(250,196,150)
    k=(d>12.4)&(d<=33);v=.46+.24*np.sin(d*1.18+1.8*np.sin(s*.055)+n3)+.07*n-.012*(d-12);q=ramp(np.clip(v,0,.99),MUS_,.7);im[k]=q[k];nn=k&(np.sin(s*.16+d*.9)>.90)&(np.sin(d*1.18+1.8*np.sin(s*.055)+n3)>.2);im[nn]=(86,24,70)
    k=(d>33)&(d<=46);v=.5+.28*np.sin(d*.8+2.6*np.sin(s*.04+1)+1.5*n3)+.05*n;q=ramp(np.clip(v,0,.99),ADV,.7);im[k]=q[k];im[np.abs(d-33)<.8]=(36,8,20);im[np.abs(d-46)<.9]=(24,8,20);return im
def musc(seed=4,rot=.35,pal='1c0408 3a0a12 60141c 8a2628 b0443c d06e58 eca084'):
    """long muscle fibres of the calf"""
    u=X*math.cos(rot)+Y*math.sin(rot);w=-X*math.sin(rot)+Y*math.cos(rot);n=noise(H,W,3,seed);wv=5*np.sin(w/50.);f=((u+wv)/17)%1;v=.24+.52*np.sin(np.pi*f)**.8+.05*n-.10*(f>.72)+.07*np.sin(w*1.05);im=ramp(np.clip(v,0,.99),hx(pal),.75);im[f<.07]=(20,4,10);k=(np.sin(w/23+np.floor((u+wv)/17)*2.4)>.93)&(f>.72)&(f<.9);im[k]=(86,30,86);return im
