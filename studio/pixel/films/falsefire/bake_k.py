"""skin, cut: capillary loops that can fly open, sweat glands with ducts to the surface"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
from scipy.ndimage import gaussian_filter
OUT='/home/claude/px/vid/falsefire/a/';X,Y=X_,Y_
n1,n2,n3=noise(H,W,1.2,3),noise(H,W,5,4),noise(H,W,16,5)
SY=150+4*np.sin(X/31.)+2.5*np.sin(X/13.+1)
LX=[18,82,146,210,274];GX=[50,178,242]
rid=11*np.cos((X-18)/64*2*np.pi)          # pegs go down between the loops, papillae sit over them
JN=SY+47-rid*1.0+2*n2
AY,VY=338,364
def loop(x):return np.concatenate([bez([(x-13,AY),(x-15,290),(x-9,250),(x-9,205),(x-6,186),(x,180)],22),bez([(x,180),(x+6,186),(x+9,205),(x+10,250),(x+16,300),(x+13,VY)],22)[1:]]).astype(float)
def coil(x,y):
    a=np.linspace(0,1,60);r=np.random.default_rng(int(x));return np.stack([x+17*np.sin(a*21+r.uniform(0,6))*np.sin(np.pi*np.clip(a*.92+.08,0,1))**.4,y+15*np.cos(a*13+1)*np.sin(np.pi*np.clip(a*.92+.08,0,1))**.4],1)
def duct(x):
    y=np.linspace(392,147,90);w=np.where(y<205,5*np.sin(y/5.2),2.2*np.sin(y/22.));return np.stack([x+w,y],1)
AP=np.array([(i,AY+3*math.sin(i/28.)) for i in range(-10,312,6)],float);VP=np.array([(i,VY+3*math.sin(i/33.+1)) for i in range(-10,312,6)],float)
DL=[polyd(X,Y,loop(x)) for x in LX];DA=polyd(X,Y,AP);DV=polyd(X,Y,VP);DU=[polyd(X,Y,duct(x))[0] for x in GX];DC=[polyd(X,Y,coil(x,404)) for x in GX]
ART=hx('3a040c 6c0a16 a01620 d02c2c ee5440 fc8a68 ffc4a0');VEN=hx('14082c 241450 3a2478 563a9c 7a5cba a68ad4 d4c0ec')
def base(d):
    v=.40+.10*n3+.06*n2+.05*n1+.11*np.sin((Y*.55+9*n3+X*.12)/3.3)*np.clip((Y-JN)/40,0,1);im=ramp(np.clip(v+.03*d,0,.99),hx('4a1630 6e2440 963a50 b85662 d47a78 eaa094 f8c8b4'),.8).astype(np.uint8)
    # warm flush under the surface
    k=(Y>JN)&(Y<JN+90)&(np.tile(B8+.5,(66,38))[:H,:W]<.55*d*(1-(Y-JN)/90));im[k]=(im[k]*.6+np.array([236,60,48])*.4).astype(np.uint8)
    # fat
    r=np.random.default_rng(8);pt=np.array([(x+r.uniform(-7,7)+(j%2)*17,y+r.uniform(-6,6)) for j,y in enumerate(range(440,560,30)) for x in range(-10,330,34)]);D=np.sort(np.stack([np.hypot(X-a,(Y-b)*1.1) for a,b in pt]),0);e=(D[1]-D[0])/2;f=Y>432+6*np.sin(X/24.)+4*n2;im[f]=ramp(np.clip(.34+.045*np.clip(e,0,14)+.05*n2-.0012*(X-150),0,.99),hx('5a3010 94581a c88a2c ecb850 fcdc88 fff2c4'),.8)[f];im[f&(e<1.3)]=(96,40,24)
    # epidermis: basal row, spinous cells, dead sheets
    ep=(Y<=JN)&(Y>SY);u=np.clip((JN-Y)/(JN-SY),0,1);cx=np.floor(X/7+.5*(np.floor((JN-Y)/6)%2));rr=np.random.default_rng(3).uniform(-1,1,997);cv_=rr[((cx*37+np.floor((JN-Y)/6)*91)%997).astype(int)];v=.24+.42*u+.07*cv_+.04*n1;im[ep]=ramp(np.clip(v,0,.99),hx('4c1850 70286a 9a4080 c2628e e08ea0 f4bcb4 fce0d0'),.8)[ep];g=ep&(((X/7+.5*(np.floor((JN-Y)/6)%2))%1<.14)|((JN-Y)%6<.9))&(u<.80);im[g]=(92,30,84)
    nn=ep&(u<.72)&(np.hypot(((X/7+.5*(np.floor((JN-Y)/6)%2))%1-.55)*7,(JN-Y)%6-3)<1.5);im[nn]=(60,16,72)
    c=(Y>SY)&(Y<SY+11);im[c]=ramp(np.clip(.62+.2*np.sin((Y-SY)*2.0+n2)+.06*n1-.0008*(X-150),0,.99),hx('8a5a48 b88468 dcb090 f2d4b4 fdeeda'),.7)[c];im[np.abs(Y-SY)<1]=(30,10,18);im[np.abs(Y-JN)<1]=(70,16,56)
    return im
def tubeim(im,D,r,pal,lo=0.):
    k=D<r+1.6;im[k]=(34,6,18);k=D<r+.4;im[k]=ramp(np.clip(.80-.10*D/r*1-.35*(D/r)**2+lo,0,.99),pal,.6)[k];q=D<r*.62;im[q]=tuple(int(a) for a in pal[1])
def level(d):
    im=base(d);f=lambda a,b:a+(b-a)*d
    for (D,T) in DC:                      # coiled gland
        k=D<5.4;im[k]=(20,30,50);k=D<4.3;im[k]=ramp(np.clip(.92-.14*D+.04*n1,0,.99),hx('1c4466 2c6e94 4a9cc0 80c8dc c0ecf0'),.6)[k];im[D<1.2]=(16,60,100)
    for D in DU:
        k=(D<3.6)&(Y>SY-1);im[k]=(24,30,54);k=(D<2.6)&(Y>SY-1);im[k]=(130,206,226);k=(D<1.3)&(Y>SY-1);im[k]=(20,70,112)
    tubeim(im,DV[0],f(6,12),VEN);tubeim(im,DA[0],f(4.5,11.5),ART)
    for D,T in DL:
        r=f(1.7,6.6);k=D<r+1.7;im[k]=(34,6,18);tt=np.clip((T/ T.max()-.35)/.4,0,1);A=ramp(np.clip(.85-.42*(D/r)**2,0,.99),ART,.6);V=ramp(np.clip(.85-.42*(D/r)**2,0,.99),VEN,.6);mix=np.tile(B8+.5,(66,38))[:H,:W]<tt;k=D<r+.3;im[k]=np.where(mix[...,None],V,A)[k];q=D<r*.60;im[q]=np.where(mix[...,None],np.array([44,16,72]),np.array([96,8,20]))[q].astype(np.uint8)
    im[Y<=SY-1]=(1,2,3);return im.astype(np.uint8)
if __name__=='__main__':
    L=[level(i/8) for i in range(9)];pickle.dump(dict(f=L,air=Y<=SY-1,sy=SY[0].astype(np.float32),loop=[loop(x) for x in LX],AP=AP,VP=VP,duct=[duct(x) for x in GX],GX=GX,LX=LX),open(OUT+'skin.pkl','wb'));cv2.imwrite(OUT+'../tmp/k.png',cv2.resize(np.concatenate([L[0],L[4],L[8]],1),None,fx=1.6,fy=1.6,interpolation=0)[...,::-1])
