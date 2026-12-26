"""the opened head. Cut faces (midline and coronal) are painted at pixel size; the rooms are ray-traced one by one so the film can light, fill and fade each"""
from vr import *
from sect import section
sys.path.insert(1,'/home/claude/px/vid/fullbox')
import geope
from geope import hijab as HJF,drape
P_['hj']=hx('0a2622 103c36 185650 22746a 329488 4eb2a4 74ccbc 9ee2d2 c6f2e6 e6fcf6 ffffff');P_['gown']=hx('160e34 261a52 3a2a72 503e94 6a56b2 8674cc a294de beb4ec d8d2f6 f0ecfc ffffff')
S0=4000;TW,TH=900,900
def tex(ax,val,c):
    f=f'{A}lab{ax}.npy'
    if not os.path.exists(f):np.save(f,section(ax,val,c,S0,TW,TH))
    return np.load(f)
CT={0:(.006,.822),2:(0,.822)}            # texture centres (screen right = -z would be mirrored: see uv)
def cam(yaw,pitch,cen,s):return dict(R=nview(yaw,pitch),c=np.array(cen,float),s=s,yaw=yaw,pitch=pitch)
def pj(K,X,w=300,h=520):q=(np.asarray(X,float)-K['c'])@K['R'].T;return np.stack([q[...,0]*K['s']+w/2,h/2-q[...,1]*K['s']],-1)
def uv(K,ax,val,w,h):
    """for each picture pixel: where it lies on the cut plane"""
    R,c,s=K['R'],K['c'],K['s'];X,Y=np.meshgrid((np.arange(w)+.5-w/2)/s,(h/2-np.arange(h)-.5)/s);o=2 if ax==0 else 0
    M=np.array([[R[0,o],R[0,1]],[R[1,o],R[1,1]]]);k=R[:2,ax]*(val-c[ax]);I=np.linalg.inv(M);a=I[0,0]*(X-k[0])+I[0,1]*(Y-k[1])+c[o];y=I[1,0]*(X-k[0])+I[1,1]*(Y-k[1])+c[1];return a,y
Cen={0:(-.004,.836),2:(0,.836)}
def lookup(lab,ax,a,y,k):
    """k = how hard the water pushes: tissue slides out towards the bone, the bone and the back rooms' floor stay"""
    sg=-1 if ax==0 else 1;q=Cen[ax];da,dy=a-q[0],y-q[1];r=np.hypot(da,dy)+1e-9;th=np.arctan2(dy,da)
    if (ax,'R') not in lookup.c:
        t=np.linspace(-np.pi,np.pi,361);o=[]
        for t_ in t:
            rr=np.arange(0,.11,.0004);u=((sg*(q[0]+rr*np.cos(t_))-CT[ax][0]*1)*S0+TW/2).astype(int).clip(0,TW-1);v=(TH/2-(q[1]+rr*np.sin(t_)-CT[ax][1])*S0).astype(int).clip(0,TH-1);z=lab[v,u]>=3;o.append(rr[z].max() if z.any() else .05)
        lookup.c[(ax,'R')]=(t,np.array(o))
    t,o=lookup.c[(ax,'R')];Rm=np.interp(th,t,o);rho=np.clip(r/Rm,0,1);w=np.clip((y-.806)/.022,0,1);w=w*w*(3-2*w);f=np.where(r<Rm,rho**(.42*k*w),1.);a2,y2=q[0]+da*f,q[1]+dy*f
    u=((sg*a2-CT[ax][0])*S0+TW/2).astype(int);v=(TH/2-(y2-CT[ax][1])*S0).astype(int);ok=(u>=0)&(u<TW)&(v>=0)&(v<TH);l=np.zeros(a.shape,np.uint8);l[ok]=lab[v[ok],u[ok]];return l,a2,y2,rho
lookup.c={}
PAL={2:hx('6a5438 a08a62 cdb88c e6d7b0 f6ecd0 fffaea'),3:hx('24101e 341628 46203a 5a2c4a'),4:hx('6a1e30 94323e b84c50 d66c66 ea8e80 f8b29c'),5:hx('b88468 dcae8c f0cdac fae2c8 fff2e0 ffffff'),6:hx('6a3c1c 94602c ba8440 d8a65c ecc684 fae2b2'),7:hx('5c1c3c 822e50 a64664 c4647a dc8a94 f0b4b0'),8:hx('6c3440 925058 b47072 ce9290 e2b2aa f2d0c4'),9:hx('4a3a2c 6e5a42 8e785a a8936e bca984 cdbd9a')}
def paint_cut(K,ax,val,k,w=300,h=520):
    a,y=uv(K,ax,val,w,h);l,a2,y2,rho=lookup(LAB[ax],ax,a,y,k);px=1/K['s']
    br=(l>=4);d=distance_transform_edt(~br)*px;l=np.where((l==3)&(d>.0052),9,l)          # far from the brain: skull base and soft tissue, plain bone colour
    b=np.tile(B8,(h//8+1,w//8+1))[:h,:w];Q=np.stack([a2,y2,0*a2],-1);n1=vn(Q,170,3);n2=vn(Q,520,8);im=np.zeros((h,w,3));out=l<=1
    for i,p in PAL.items():
        m=l==i
        if not m.any():continue
        e=distance_transform_edt(m)*px;v=.60+.07*n1+.05*n2-.10*(rho>.9)
        if i in(4,7):v=v-.24*np.exp(-(e/.0011)**2)+.06
        elif i==5:v=v+.05-.16*np.exp(-(e/.0008)**2)
        elif i==2:v=v-.18*(n2>.42)-.2*np.exp(-(e/.0010)**2)
        elif i==3:v=.45+.2*n1
        else:v=v-.18*np.exp(-(e/.001)**2)
        im[m]=p[np.clip(np.floor(np.clip(v,0,.99)*len(p)+b*.8),0,len(p)-1).astype(int)][m]
    # a thin dark line where one tissue meets another
    ed=np.zeros((h,w),bool)
    for dy,dx in((0,1),(1,0)):ed|=(np.roll(l,(dy,dx),(0,1))!=l)&(np.minimum(l,np.roll(l,(dy,dx),(0,1)))!=3)
    im[ed&~out&(l!=5)&(l!=4)]*=.55
    return im.clip(0,255).astype(np.uint8),~out,l
from scipy.ndimage import distance_transform_edt
FIT=lambda v:(np.asarray(v,float)-np.array([-.005,.872,-.03]))*np.array([1.07,1.06,1.06])+np.array([0,.913,.036])
UNF=lambda P:(P-np.array([0,.913,.036]))/np.array([1.07,1.06,1.06])+np.array([-.005,.872,-.03])
def head(K,w=300,h=520,aon=14):
    F='/home/claude/px/vid/fullbox/a/tunic.glb';ly=[('skinf','.','skin','skin'),('hijab','.','hj','x')]+([(F,'.','gown','skin')] if os.path.exists(F) else [])
    d=sprite(ly,w,h,ext=h/K['s'],cen=K['c'],yaw=K['yaw'],pitch=K['pitch'],aon=aon,deform=lambda v,n:FIT(drape(v) if n not in('VH_F_skin','hijab') else HJF(v,n)))
    fm=d['m']&np.isin(d['pid'],[i for i,n in enumerate(d['names']) if n=='VH_F_skin']);return dict(im=d['im'],m=d['m'],face=fm,P=UNF(d['P']).astype(np.float32))
def rooms(K,w=300,h=520,aon=12,only=None):
    o={k:[] for k in KS};ext=h/K['s'];last={}
    for i,st in enumerate(ST):
        if only is not None and i not in only:continue
        for k in KS:
            key=(k,{'4':0,'3':st[1],'p':(st[0],st[1]),'L':st[2],'R':st[2]}[k])
            if key not in last:d=vent(i,w,h,ext,K['c'],K['yaw'],K['pitch'],aon,[k]);last[key]=(d['im'],d['m'],np.where(d['m'],d['P'][...,1],0).astype(np.float32))
            o[k].append(last[key])
    return o
LAB={0:tex(0,-.0045,CT[0]),2:tex(2,-.004,CT[2])}
YW=-58
if __name__=='__main__':
    import time;t0=time.time();T='test' in sys.argv;q=4 if T else 14;only=(0,5,12) if T else None;out={}
    V_=dict(win=(cam(YW,4,(0,.800,-.004),1180),0,-.0045),near=(cam(YW,4,(0,.814,-.006),2500),0,-.0045),front=(cam(0,3,(0,.815,0),1330),2,-.004))
    for n,(K,ax,val) in V_.items():
        o=dict(K=K);ks=[(0,0)]+[(.12*st[1]+.88*st[2],0) for st in ST[1:]];ks=[ks[i] for i in only] if T else ks;o['cut']=[paint_cut(K,ax,val,k[0])[:2] for k in ks];o['r']=rooms(K,aon=q,only=only)
        if n!='near':o['head']=head(K,aon=q)
        out[n]=o;print(n,time.time()-t0,flush=True)
    pickle.dump(out,open(A+('win_t.pkl' if T else 'win.pkl'),'wb'))
    R_=[]
    for n,o in out.items():
        for i in(0,len(o['cut'])//2 if T else 5,len(o['cut'])-1):
            im=np.full((520,300,3),(60,30,50),np.uint8)
            if 'head' in o:m=o['head']['m'];im[m]=o['head']['im'][m]
            c,m=o['cut'][i];im[m]=c[m]
            for k in('L','4','p','3','R'):a,m,_=o['r'][k][i];im[m]=a[m]
            R_.append(im)
    cv2.imwrite(ME+'t/w.png',np.concatenate(R_,1)[...,::-1])
