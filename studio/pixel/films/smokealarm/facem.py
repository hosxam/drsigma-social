"""his face, painted live, lit by three lights that add up"""
from kit import *
src=open('/home/claude/px/vid/sleeppar/sp_face.py').read();exec(src[src.index('SKP='):])
A_='/home/claude/px/vid/smokealarm/a/';ld=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
BRD=hx('050306 0b0709 140d10 1f1518 2c1f22 3c2c2e 50403e')
def groom(d):
    im=d['im'];s_=d['view']['s'];h,w=d['m'].shape;y,x=np.mgrid[0:h,0:w];X=((x+.5-w/2)/s_)*1000;Yy=(d['view']['c'][1]-(y+.5-h/2)/s_)*1000;r=np.random.default_rng(7);sk=d['skin'];hr=d['hr'];bb=np.tile(B8,(h//8+1,w//8+1))[:h,:w];K=s_/1120.
    from scipy.ndimage import gaussian_filter as gf
    # short textured hair
    n=gf(r.standard_normal((h,w)),(1.5*K,.8*K));n/=n.std();lum=im.mean(-1)/60.;im[hr]=BRD[np.clip((lum*2.6+n*1.1+1.2+bb*.8).astype(int),0,5)][hr]
    top=np.array([np.nonzero(hr[:,i]&(Yy[:,i]>800))[0].max() if (hr[:,i]&(Yy[:,i]>800)).any() else -1 for i in range(w)])
    for _ in range(int(1100*K)):
        i=int(r.integers(w))
        if top[i]<0 or abs((i+.5-w/2)/s_*1000)>76:continue
        a=r.uniform(-.6,.6);L=r.uniform(4,12)*K;y0=top[i]-r.uniform(1,10)*K;cv2.line(im,(i,int(y0)),(int(i+L*np.sin(a)),int(y0+L)),tuple(int(q) for q in BRD[int(r.integers(4))]),1)
    for sd in(-1,1):
        e=((X-sd*8.6)/4.8)**2+((Yy-757.5+.12*(X*sd-8.6))/2.5)**2;im[sk&(e<1)]=(58,20,20);k=sk&(np.abs(((X-sd*12.5)/6.8)**2+((Yy-761)/7.2)**2-1)<.16)&(X*sd>13)&(Yy>755);im[k]=(im[k]*.66).astype(np.uint8)
    # beard: a cheek line, a moustache, short hairs that follow the jaw
    aX=np.abs(X);yc=np.interp(aX,[0,20,27,38,52,62,70,78],[720,721,742,745,752,766,794,824])+2.2*np.sin(X*.55)+1.6*r.standard_normal((h,w));lo=np.interp(aX,[0,30,58,76],[664,672,692,722])
    b=(Yy<yc)&(Yy>lo+4*r.standard_normal((h,w)));ms=(aX<31)&(Yy<754.5+1.2*r.standard_normal((h,w))-.004*aX**2)&(Yy>734-.12*aX);b|=ms;b&=~(((X/29.)**2+((Yy-728)/12.5)**2)<1)|ms;k=sk&b
    fl=np.sin(X*1.9+np.sin(Yy*.22)*2.4+Yy*.35*np.sign(X))*.5+.35*gf(r.standard_normal((h,w)),.8)/.35*.5;L=im.mean(-1)/235.;v=.12+.42*L+.12*fl;q=BRD[np.clip((v*7+bb*.9).astype(int),0,6)];im[k]=q[k];ed=sk&~b&(Yy<yc+7)&(Yy>yc)&(r.random((h,w))<.35)&~(((X/29.)**2+((Yy-728)/12.5)**2)<1);im[ed]=(im[ed]*.55).astype(np.uint8)
    d['beard']=k;return d
FD=ld('face');FACE,BUST=Man(groom(FD['face'])),Man(groom(FD['bust']))
_fc={}
def facei(m,red=0.,lamp=0.,night=1.,**k):
    rr=lambda v:tuple(round(float(q),1) for q in v) if isinstance(v,(tuple,list)) else round(float(v),1)
    k={a:rr(b) for a,b in k.items()};key=(id(m),round(red,1),round(lamp,1),round(night,1),tuple(sorted(k.items())))
    if key not in _fc:
        if len(_fc)>70:_fc.clear()
        d=m.d;a=m.face(**k).astype(np.float32);bd=d['beard']&False;g=d['gn'].astype(np.float32)*key[3]*(1-.55*key[1])+d['gr'].astype(np.float32)*key[1]+d['gl'].astype(np.float32)*key[2];_fc[key]=np.clip(a*g,0,255).astype(np.uint8)
    return _fc[key]
