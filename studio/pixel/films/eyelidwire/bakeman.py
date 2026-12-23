"""man sprites (front bust, head, eyes; side head) with real hair texture + shirt; brows/eyes/mouth are painted live by people.py"""
import sys;sys.path.insert(0,'/home/claude/px/mesh')
from organ import *
def noise(h,w,s,seed=0):
    g=gaussian_filter(np.random.default_rng(seed).standard_normal((h,w)),s,mode='wrap');return g/g.std()
L='/home/claude/px/vid/eyelidwire/a/'
HAIR=hx('08060a 0e0b10 17121a 221a22 30252c 40323a 54444a 6c5a5e 88767a a8989a c8bcbc');SH=hx('08161e 0d2430 143643 1c4a58 26606e 347a86 4a949c 6aaeb2 92c8c8 bfe0dc e6f4f0')
N1=noise(256,256,(6,.75),3);N2=noise(256,256,(9,1.3),4);N3=noise(300,300,5,8)
def bb(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def strands(P):
    x,y,z=P[...,0],P[...,1]-.86,P[...,2]+.02;ph=np.arctan2(x,z+1e-9);r=np.arctan2(np.hypot(x,z),y+.05)
    i=(r*130).astype(int)%256;j=((ph*190)+14*np.sin(r*3)).astype(int)%256;return N1[i,j]*.6+N2[(i*2)%256,(j*2)%256]*.5
def finish(d,shirt,HAIR,SH):
    im,m,pid,P,nm=d['im'],d['m'],d['pid'],d['P'],d['names'];h,w=m.shape;lum=(im@np.array([.3,.59,.11]))/255.
    hr=pid==nm.index('hair');sk=m&~hr;s=d['view']['s'];R=np.random.default_rng(2)
    sm=cv2.GaussianBlur(np.where(hr,lum,0).astype(np.float32),(0,0),2)/np.maximum(cv2.GaussianBlur(hr.astype(np.float32),(0,0),2),1e-3)
    st=strands(P);v=np.clip((sm-.08)*.62+.05+.085*st,0,.99)
    ph=np.degrees(np.arctan2(np.abs(P[...,0]),P[...,2]+1e-9));hl=np.interp(ph,[0,18,34,48,60,72,84,100,125,150,180],[.8825,.8845,.888,.872,.848,.812,.800,.826,.806,.786,.778])+.0016*N1[(ph*9).astype(int)%256,(P[...,2]*0).astype(int)]
    wd=np.interp(ph,[0,35,55,75,180],[.004,.006,.016,.034,.036]);al=np.clip((P[...,1]-hl)/wd,0,1);k=hr&((bb(h,w)+.5+.17*st)<al*1.45+.06)&(al>0)
    skc=0;bal=d['bald'];im2=bal['im'].copy();P=np.where(bal['m'][...,None],bal['P'],P);sk=bal['m']&~k;lum=(im2@np.array([.3,.59,.11]))/255.
    near=sk&hr&(al>0);im2[near]=(im2[near]*.60).astype(np.uint8);im2[k]=HAIR[np.clip(np.floor(v*11+bb(h,w)*.7),0,10).astype(int)][k];mm=bal['m']|k
    ed=k&~cv2.erode(mm.astype(np.uint8),np.ones((3,3),np.uint8)).astype(bool);im2[ed]=(14,6,10);d['m']=mm;m=mm
    e=hr&(lum<.06);
    if shirt:
        x,y=P[...,0],P[...,1];col=np.where(P[...,2]>-.02,.612+1.25*np.abs(x)**1.42,.632+.9*np.abs(x)**1.4);c=sk&(y<col)
        f=.12*np.sin(x*60+18*y*np.sign(x)+N3[(np.abs(y)*160).astype(int)%300,(np.abs(x)*300).astype(int)%300]*.8)*np.clip(np.abs(x)/.08,0,1)
        vv=np.clip(lum*.80-.02+.012*N3[(np.abs(y)*900).astype(int)%300,(np.abs(x)*900).astype(int)%300]+f*.45,0,.99);im2[c]=SH[np.clip(np.floor(vv*11+bb(h,w)*.75),0,10).astype(int)][c]
        rib=c&(y>col-.012);im2[rib]=SH[np.clip(np.floor((vv*.8+.10+.05*np.sign(np.sin(x*1500)))*11+bb(h,w)*.5),0,10).astype(int)][rib];im2[c&(np.abs(y-col+.012)<.7/s*1.2)]=(8,20,28);im2[c&(y>col-1.1/s)]=(8,20,28)
        sdw=sk&~c&(y<col+.010);im2[sdw]=(im2[sdw]*.66).astype(np.uint8)
    d['im']=im2;return d
def sv(n,d):d={k:v for k,v in d.items() if k!='pix'};pickle.dump(d,open(L+n+'.pkl','wb'));print(n,flush=True)


sk=hx('260e0a 48201a 703a2a 965438 b67048 ce8c5e e0a87a eec298 f7d8b6 fdecd2 fffaf0');ha=hx('060408 0c090e 141016 1e171c 2a2024 382c2e 48393a 5a4a48 6e5e5a 887876 a89a96');sh=hx('1c040e 330a1a 4e1226 6c1c34 8a2a42 a63e52 bf5866 d47a80 e6a2a0 f4cac4 fff0ea')
LY=[('skinm','.',sk,'skin'),('hair','.','bone','smooth')]
T=time.time() if 'time' in globals() else 0
for n,kw in (('bust',dict(w=380,h=600,ext=600/1100,cen=(0,.68,0.),yaw=0,pitch=0)),('head',dict(w=420,h=520,ext=520/1350,cen=(0,.80,0.),yaw=0,pitch=0)),('eyes',dict(w=420,h=520,ext=520/2050.,cen=(0,.800,0.),yaw=0,pitch=0)),('one',dict(w=340,h=520,ext=520/4600.,cen=(-.036,.808,0.),yaw=0,pitch=0)),('back',dict(w=420,h=560,ext=560/1500,cen=(0,.74,0.),yaw=208,pitch=-4))):
    if len(sys.argv)>1 and n not in sys.argv[1:]:continue
    D_=sprite(LY,**kw);D_['bald']=sprite(LY[:1],**kw);D_=finish(D_,n not in('eyes','one'),ha,sh);D_.pop('bald');D_.pop('P');D_.pop('pid');sv(n+'E',D_)
