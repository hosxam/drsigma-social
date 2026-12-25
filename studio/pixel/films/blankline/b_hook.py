"""close on the white sheet: his hand darts in, pinches and pulls the sheet up into a little tent"""
import sys;sys.path.insert(0,'/home/claude/px/vid/blankline')
from hcup import *
import geo as G,time
from geo import hx,camera
t0=time.time();HERE='/home/claude/px/vid/blankline/';Q_='q' in sys.argv;AO=5 if Q_ else 14
SHEET=hx('2c3448 445068 62708a 8290a8 a2aec2 c0cad8 d6dee8 e8edf3 f5f8fa ffffff ffffff')
import hcup as HC;HC.SLV=hx('08202c 0e3244 16485e 21627a 307e96 459aae 64b4c2 8cccd4 b6e0e4 dcf1f2')
up=-NN;                               # away from the sheet
z=up*.80-U_*.52+LAT*.10;z/=np.linalg.norm(z);R=Rv(U_,z)
OPN=dict(curl={2:(18,26,14),3:(20,28,16),4:(24,32,18),5:(28,34,18),1:(0,6,10)},spr={2:6,3:1,4:-4,5:-10,1:4},op=(18,-10),flex=14)
PIN=dict(curl={2:(46,44,16),3:(54,50,26),4:(62,60,34),5:(66,62,34),1:(16,18,18)},spr={2:2,3:0,4:-2,5:-5,1:-2},op=(46,-4),flex=18)
W0,H0,PPM=330,560,150.
def tip(p):
    _,_,I=build(sub=0,**p);j=I['jp'];return (np.array(j[1][3])+np.array(j[2][3]))/2
TP=tip(PIN);BASE=TP-up*.10
CEN=TP+U_*.22+LAT*.10
def fold(a,b,s):return .085*np.sin(a*2.1+b*3.3+1.4*np.sin(a*1.1-b*.8+s))+.030*np.sin(a*5.2-b*2.4+1.7*np.sin(b*1.9)+s*2)
def cloth(h,drop):
    """sheet plane lies drop below the pinch point; pulled up by h at that point"""
    n_=260;xs=np.linspace(-3.2,3.2,n_);a,b=np.meshgrid(xs,xs,indexing='ij');r=np.hypot(a,b);th=np.arctan2(b,a)
    y=fold(a,b,1.)*np.clip(r/.5,.3,1)+h*np.exp(-r/.40)*(1-.10*np.exp(-(r/.12)**2))+.16*min(1,h*1.6)*np.cos(th*6+.8*np.sin(th*2)+1)*np.exp(-((r-.62)/.50)**2)*np.clip(r/.3,0,1)
    V=(TP-up*drop)[None]+a.reshape(-1,1)*U_+b.reshape(-1,1)*LAT+y.reshape(-1,1)*up;F=[]
    i=np.arange(n_*n_).reshape(n_,n_);p,q,s,t=i[:-1,:-1].ravel(),i[:-1,1:].ravel(),i[1:,:-1].ravel(),i[1:,1:].ravel();F=np.concatenate([np.stack([p,s,q],1),np.stack([q,s,t],1)]);return trimesh.Trimesh(V,F,process=False)
CAMH=dict(R=R,c=CEN,ppm=PPM)
def sh(h,drop,off):
    """sheet seen by the same eye, mirrored so the hand becomes a right hand"""
    cam=dict(R=R,c=CEN+off,ppm=PPM);m=cloth(h,drop);v=(np.asarray(m.vertices)-cam['c'])@R.T*[-1,1,1];mm=trimesh.Trimesh(v,m.faces[:,::-1],process=False);c2=dict(R=np.eye(3),c=np.zeros(3),ppm=PPM)
    d=G.render([(mm,None,SHEET,'x','sheet')],c2,w=W0,h=H0,aon=AO,aol=.5,edge=.25);v=.10+.80*np.clip(d['N']@G.LK,0,1)*(.45+.55*d['ac'])+.10*d['ac'];X=d['X'];w=.03*np.sin(X[...,0]*95)*np.sin(X[...,1]*95);b=np.tile(B8,(H0//8+1,W0//8+1))[:H0,:W0]
    return SHEET[np.clip(np.floor(np.clip(v-.10+w,0,.999)*11+b*.75),0,10).astype(int)].astype(np.uint8),d['z']
def frame_(p,h,off,hand=True):
    """off: hand + eye shift: the hand moves over a sheet that stays put"""
    drop=.10+h if hand else .10
    im,zs=sh(h,.10,off*0) 
    if not hand:return dict(im=im,m=None)
    o=shotd(None,R,CEN-off,H0/PPM,W0,H0,AO,lx=-1,**p);q=paint(o,'ra');s,sm=sleeve(R,CEN-off,H0/PPM,W0,H0,-1,cut=-.30,**p);hi=np.zeros((H0,W0,3),np.uint8);hi[o['m']]=q[o['m']];zz=np.where(o['m'],((o['X']-(CEN-off))@R.T)[...,2],-9);k=sm&~(o['m']&(o['a']>-.30));hi[k]=s[k];zz=np.where(k,2.,zz);m=o['m']|sm;hi,m,zz=hi[:,::-1],m[:,::-1],zz[:,::-1]
    vis=m&((zz>zs-.02));out=im.copy();dy,dx=int(16+26*min(1,abs(off@up)*2)),int(10+10*abs(off@up));a=np.zeros_like(m);a[dy:,:-dx]=m[:-dy,dx:];a&=~vis;out[a]=(out[a]*.62).astype(np.uint8);out[vis]=hi[vis];return dict(im=out,m=vis)
if __name__=='__main__':
    Z=np.zeros(3);S=[('in0',OPN,0.,up*.75-U_*1.5+LAT*.2),('in1',OPN,0.,up*.40-U_*.62+LAT*.1),('in2',mixd(OPN,PIN,.45),0.,up*.10-U_*.12),('pin',PIN,.03,Z),('p1',PIN,.24,up*.22),('p2',PIN,.48,up*.45),('p3',PIN,.62,up*.58)]
    if Q_:S=[S[1],S[3],S[6]]
    o={'bare':frame_(None,0.,Z,False)}
    for n,p,h,off in S:o[n]=frame_(p,h,off);print(n,round(time.time()-t0,1),flush=True)
    if not Q_:pickle.dump(o,open(HERE+'a/hook.pkl','wb'))
    cv2.imwrite(HERE+'t/hook.png',np.concatenate([d['im'] for d in o.values()],1)[...,::-1])
