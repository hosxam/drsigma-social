"""painted and recoloured pieces: lining texture for the tunnel, starved placenta bed, leaking capillary, face, cloud noise"""
import sys;sys.path.insert(0,'/home/claude/px');sys.path.insert(0,'/home/claude/px/vid/afterstorm')
from kit import *
from scipy.ndimage import gaussian_filter as gf,distance_transform_edt as E
D='/home/claude/px/vid/afterstorm/';V='/home/claude/px/vid/';X,Y=X_,Y_;TL=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];ld=lambda p:pickle.load(open(V+p,'rb'))
nz=lambda s,k:noise(H,W,s,k);O={}
def pnoise(h,w,s,seed):
    r=np.random.default_rng(seed).standard_normal((h,w));a=gf(r,s,mode='wrap');return a/a.std()
def rmp(v,p,d=.8):
    h,w=v.shape;b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];p=hx(p) if isinstance(p,str) else p;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+b*d),0,len(p)-1).astype(int)].astype(np.uint8)
# ---- 1 endothelium, seamless both ways (x round the tube, y along it)
def lining():
    h,w=512,512;r=np.random.default_rng(3);nx,ny=16,11;P=np.array([((i+.5*(j%2)+r.uniform(-.24,.24))*w/nx,(j+r.uniform(-.24,.24))*h/ny) for j in range(ny) for i in range(nx)]);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);d1=np.full((h,w),1e9);d2=d1.copy();idx=np.zeros((h,w),int);cx=np.zeros((h,w));cy=np.zeros((h,w))
    for i,(px,py) in enumerate(P):
        dx=(xx-px+w/2)%w-w/2;dy=(yy-py+h/2)%h-h/2;q=np.hypot(dx*1.25,dy*.82);n=q<d1;d2=np.where(n,d1,np.minimum(d2,q));idx[n]=i;cx[n]=dx[n];cy[n]=dy[n];d1=np.where(n,q,d1)
    e=d2-d1;hu=r.uniform(-.06,.06,len(P))[idx];f=pnoise(h,w,(5,1.4),4);v=.56+hu+.10*np.clip(e/14,0,1)-.007*(cx*.8+cy*.5)+.04*f;a=rmp(v,'4a1026 7a1c34 a83244 cc5458 e67c70 f6a48c ffccb0 ffeada');nu=(cx/7.)**2+(cy/11.)**2;a[nu<1.35]=(110,30,70);k=nu<1;a[k]=rmp(.62-.03*(cx+cy),'3c1450 64287a 9448a0 c47cc4')[k];a[e<3.2]=(92,16,42);a[(e>=3.2)&(e<5)&(cx+cy<0)]=(255,220,196)
    # worn: raw floor with threads, curled rims of what is left
    raw=rmp(.40+.14*np.sin(xx/512*2*np.pi*40+2.4*pnoise(h,w,14,6))+.10*pnoise(h,w,1.3,7),'1c0626 3a1046 5e1c5c 8a3068 b4506e d88078');rk=r.random(len(P))[idx]
    return dict(ok=a,raw=raw,rank=rk.astype(np.float32),edge=e.astype(np.float32))
O['lin']=lining()
# ---- 2 the bed of the placenta. placenta above (from an earlier film), her own feeding arteries below: they stay tight and coiled
PC=ld('coveredexit/a/props.pkl')['micro'];pa,pm=PC['plc']
MYO=hx('240a1c 40122a 661c34 903040 b44c4c d47060 ec9a7c fcc8a4')
def bed(wide):
    yw=292+5*np.sin(X/31.)+2*np.sin(X/11.);d=Y-yw;v=.44+.13*np.sin(d/5.5+2*np.sin(X/37)+nz(20,3))+.07*np.sin(d/2.1+X/19)+.05*nz(1.3,5)-.0011*d;im=rmp(v,MYO,.85);k=(d>=0)&(d<24);c=cells(H,W,13,10,hx('4a1626 7a3040 a85460 cc7c80 e6a8a0 f8d2c4 fff0e4'),(70,16,34),5)[0];im[k]=c[k];im[np.abs(d-24)<1.2]=(90,22,40);G=[];M_=np.zeros((H,W),bool)
    for i,x0 in enumerate((62,150,238)):
        s=np.linspace(0,1,140);y=lp(286,520,s);am=(12*np.sin(s*np.pi*5.5+i*1.3)*np.clip(s*4,0,1)*np.clip((1.15-s)*3,0,1)) if not wide else 2.5*np.sin(s*7+i);P=np.stack([x0+am,y],1);q=np.ones((H,W),np.uint8);cv2.polylines(q,[P.round().astype(np.int32)],False,0,1);dt=E(q)
        r=(24*np.clip((420-Y)/110,0,1)+9) if wide else 4.6+.8*np.sin(Y/9.+i);w_=3.5 if wide else 6.5
        k=(dt<r+w_+1.6)&(d>-1);im[k]=(30,4,18);k=(dt<r+w_)&(d>-1);im[k]=rmp(.66-.05*(dt-r)+.12*np.sin(Y/2.4+X/3),'5c1428 8c2834 bc4644 e07860 fab494 ffe0c4')[k];k=(dt<r)&(d>-3);im[k]=rmp(.46-.25*(dt/np.maximum(r,1))**2+.08*nz(3,8),'30040e 5e0a18 901420 c02c30')[k];G.append(P);M_|=k
    return im,(d>=-1),G,M_
O['bed']=bed(False);w=bed(True);O['wide']=w[3];O['plc']=(pa,pm)
# ---- 3 a capillary in the brain: closed, then leaking at the joins
bv=ld('quietpressure/a/brv.pkl');O['tis']=bv['tis']
P=np.array(bez([(-30,150),(60,210),(120,190),(170,262),(214,330),(290,320),(340,390)],60));O['capP']=P
def cap(open_):
    im=O['tis'].copy();im=np.clip(im.astype(float)*[.80,.95,1.0],0,255).astype(np.uint8);d,u=polyd(X,Y,P);u=np.asarray(u);
    if u.max()<=1.01:u=u*(len(P)-1)
    g=np.interp(u,np.arange(len(P)),np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]);R=33;sd=np.sign((Y-np.interp(X,P[:,0],P[:,1])));q=((g+(sd>0)*27)/54.)%1;j=np.minimum(q,1-q)*54;gw=(1.4+4.6*open_)
    k=d<R+13;im[k]=(18,6,30);k=(d<R+11);im[k]=rmp(.60+.22*np.cos((q-.5)*2*np.pi)-.03*(d-R)+.05*nz(2,3)-.09*sd,'5a1c40 8c3454 c05c68 e88c7c fcc0a0 ffe8d0')[k];nu=k&(d>R)&(((q-.5)*54/11)**2+((d-R-5)/3.4)**2<1);im[nu]=(96,40,120);im[nu&(d-R<5)]=(160,96,176)
    b=(d<R);im[b]=rmp(.56-.34*(d/R)**2+.05*nz(3,9),'3a0614 6a0e20 9c1e2c c83a3c ec6c54')[b];im[(np.abs(d-R)<1)]=(255,214,190);z=(d>=R-1)&(d<R+13)&(j<gw);im[z]=rmp(.7-.1*np.abs(j),'1e4a86 3c80c0 7cc0ec d0f2ff')[z] if open_>.2 else np.array([60,12,36]);O['capd']=(d.astype(np.float32),g.astype(np.float32),j.astype(np.float32),sd.astype(np.int8));return im
O['cap']=[cap(k) for k in(0,.35,.7,1.)]
# ---- 4 her face, scarf in coral, gown blue
P_=dict(scarf=hx('2c0a12 4c121a 721e24 9a302c c04838 dc6648 f0885e faaa7c fecca2 ffe6c8'),gown=hx('0c1a30 16294a 223c66 325484 466ea2 6089bc 80a4d0 a4c0e0 c6d8ee e4eef8'))
q=ld('slowdoor/a/people.pkl')['face'][0];im,m,fc,PP=q['ims']['rose'],q['m'],q['face'],q['P'];a=im.astype(int);bl=m&(a[...,2]>a[...,0]+4)&(PP[...,1]<.62);bl=cv2.medianBlur(bl.astype(np.uint8),5)>0;sc=m&~fc&~bl;dk=a.sum(-1)>70
def rec(im,k,p,ga=1.):g=(im.astype(float)@np.array([.3,.59,.11]))/255.*ga;o=im.copy();o[k]=rmp(g,p,.7)[k];return o
z=rec(im,sc&dk,P_['scarf'],1.18);z=rec(z,bl&dk,P_['gown'],1.);O['face']=dict(im=z,m=m,face=fc,P=PP)
# ---- 5 noise for clouds
n=pnoise(640,640,34,1)*.55+pnoise(640,640,15,2)*.30+pnoise(640,640,6,3)*.16+pnoise(640,640,2.5,4)*.07;O['cl']=n.astype(np.float32)
pl=ld('latedip/a/plmesh.pkl');O['pl']=pl;O['baby']=ld('rhesus/assets_local/baby.pkl');O['drip']=ld('coveredexit/a/props.pkl')['drip'];O['rub']=ld('slowdoor/a/misc.pkl')['rub'];WB=ld('coveredexit/a/womb.pkl');O['womb']={k:WB[k] for k in('high','plhigh','FH','navH')}
pickle.dump(O,open(D+'a/paint.pkl','wb'))
T=[O['lin']['ok'][:,:300][:512],O['lin']['raw'][:512,:300],np.where(O['bed'][1][...,None],O['bed'][0],pa),O['cap'][0],O['cap'][-1],O['face']['im']];T=[np.pad(x,((0,520-len(x)),(0,0),(0,0))) for x in T]
cv2.imwrite(D+'t/paint.png',np.concatenate(T,1)[...,::-1])
