"""the long glass body, the opened heart, the lung tree"""
from scen_pe import *
from scipy.ndimage import gaussian_filter as _g
LO=pk('long');HT=pk('heart');LU=pk('lungs');TUN=pk('tun');CLO=pk('clot');PATHS=pk('paths')
LV=LO['vein']['view'];FS=pk('fulls');LH,LW=FS['m'].shape;OX_,OY_=150,260
def lpix(q):
    q=np.asarray(q,float)-LV['c'];return np.stack([q[...,0]*LV['s']+LV['w']/2+OX_,LV['h']/2-q[...,1]*LV['s']+OY_],-1)
def glass(z,m,pal='0a1424 10203a 173152 21486e 3370a0 5aa6cc a4def0',bg=None,sc=860.):
    zf=_g(np.where(m,z.astype(float),z[m].min()),1.4);gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*sc**2);h,w=m.shape;v=np.clip((1-nz)**1.5*.85+.10+.04*noise(h,w,3,8),0,.99);k=ramp(v,hx(pal),.9);im=bg.copy();im[m]=k[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(120,200,226);return im
def lay(im,d,k=1.,tint=(12,24,44)):
    m=d['m'];im[m]=(d['im'][m]*k+np.array(tint)*(1-k)).astype(np.uint8)
def _long():
    n=noise(LH,LW,28,4);YY,XX=np.mgrid[0:LH,0:LW];bg=ramp(np.clip(.32+.10*n,0,.99),hx('060910 0a0f1a 101826 182234'),.9).astype(np.uint8);im=glass(FS['z'],FS['m'],bg=bg);im=im.copy();S_=im[OY_:OY_+1300,OX_:OX_+460];lay(S_,LO['bone'],.62);lay(S_,LO['aorta'],.55);lay(S_,LO['lung'],.60);lay(S_,LO['vein'],.98);return im
LONG=_long()
def heartbeat(im,t,hr=1.7,k=.9):
    y,x,a,m=LO['heart'][int((t*hr%1)*6)];s=im[y+OY_:y+OY_+a.shape[0],x+OX_:x+OX_+a.shape[1]];s[m]=(a[m]*k).astype(np.uint8)
# the clot's road: calf -> thigh -> groin -> vena cava -> right atrium
_P=PATHS['PT1'][:44][::-1];_F=PATHS['FEM'][::-1]
_ip=[(.030,.120,.020),(.022,.140,.012),(.008,.163,.010),(-.006,.182,.010),(-.013,.215,.010),(-.016,.27,.008),(-.020,.33,.006),(-.022,.385,.006),(-.0215,.425,.010),(-.020,.452,.022)]
ROAD=lpix(np.concatenate([_P,_F[6:],np.array(_ip)]))
def _smooth(P,n=400,s=3.):
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];u=np.linspace(0,L[-1],n);return np.stack([_g(np.interp(u,L,P[:,i]),s,mode='nearest') for i in(0,1)],1)
ROAD=_smooth(ROAD);RL=np.r_[0,np.cumsum(np.hypot(*np.diff(ROAD,axis=0).T))]
def road(u):d=cl(u)*RL[-1];return np.interp(d,RL,ROAD[:,0]),np.interp(d,RL,ROAD[:,1])
def viewL(im,cx,cy,z):
    """camera on a world of any size"""
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def clot(v,x,y,s,rot,k,glow=0.):
    """the clot sprite on the screen; s = height in pixels"""
    a,m=CLO[int(k)%16];sc=s/150.
    if glow>0:
        d=np.hypot(np.arange(v.shape[1])[None]-x,np.arange(v.shape[0])[:,None]-y);q=(RIM[:v.shape[0],:v.shape[1]]<glow*np.exp(-(d/min(46,s*.75))**2)) if v.shape[0]<=H and v.shape[1]<=W else None
        if q is not None:v[q]=(v[q]*.45+np.array([255,150,110])*.55).astype(np.uint8)
    h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;S_=(v.shape[1],v.shape[0]);mm=cv2.warpAffine(m.astype(np.uint8),A,S_,flags=0)>0;aa=cv2.warpAffine(a,A,S_,flags=0);o=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;v[o]=(255,214,190) if glow>.6 else (14,2,8);v[mm]=aa[mm]
def dirroad(u):a=road(u-.006);b=road(u+.006);return math.degrees(math.atan2(-(b[1]-a[1]),b[0]-a[0]))
# ---- opened heart
HB_=HT['im'].copy();_hbg=ramp(np.clip(.34+.12*noise(H,W,22,6)+.22*np.exp(-((X-140)**2+(Y-280)**2)/16000),0,.99),hx('060812 0c1222 142038 1e3254'),.9).astype(np.uint8);HBASE=_hbg;HB_[~HT['m']]=_hbg[~HT['m']]
_hd=np.hypot((X-178)/125.,(Y-315)/95.);HWGT=np.clip(1.15-_hd,0,1)
def heartopen(t,hr=1.7):
    s=max(0,math.sin(2*math.pi*(t*hr%1)))**2*.045
    gx=X+(X-178)*s*HWGT;gy=Y+(Y-315)*s*HWGT;return cv2.remap(HB_,gx.astype(np.float32),gy.astype(np.float32),0)
HWAY=_smooth(np.array([(86,520),(86,455),(88,400),(94,345),(104,318),(118,302),(140,304),(166,306),(182,296),(184,268),(178,240),(172,214),(170,186),(168,166)],float),300,4)
HL=np.r_[0,np.cumsum(np.hypot(*np.diff(HWAY,axis=0).T))]
def hway(u):d=cl(u)*HL[-1];return np.interp(d,HL,HWAY[:,0]),np.interp(d,HL,HWAY[:,1])
_hr=np.random.default_rng(8);HC=[(_hr.uniform(0,1),_hr.uniform(-1,1),_hr.integers(8)) for _ in range(46)]
# ---- lungs
LBG=ramp(np.clip(.30+.10*noise(H,W,22,6)+.30*np.exp(-((X-150)**2+(Y-255)**2)/20000),0,.99),hx('070a14 0c1422 13233a 1c3856'),.9).astype(np.uint8)
def lungscene(t,b,dead=1.,air=0.):
    """right lower zone without blood"""
    im=LBG.copy();sc=1+.030*b;A=np.float32([[sc,0,150-150*sc],[0,sc,190-190*sc]]);W_=lambda a:cv2.warpAffine(a,A,(W,H),flags=0)
    d=RIM<dead*np.clip(1.6-np.hypot((X-88)/58.,(Y-300)/72.)*1.05,0,1)*2.2
    a=(LU['lung']['im']*.74).astype(np.uint8);s=(LU['sick']['im']*.62).astype(np.uint8);a[d]=s[d];q=LU['tree']['im'].copy();q2=LU['treedead']['im'];q[d]=(q2[d]*.9).astype(np.uint8);k=LU['tree']['m'];g=.5+.5*math.sin(t*10.7);a[k]=q[k]
    if g>.5:u=k&~d;a[u]=np.minimum(255,a[u].astype(int)+[22,8,8]).astype(np.uint8)
    m=W_((LU['lung']['m']|k).astype(np.uint8))>0;a=W_(a);o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;im[o]=(12,8,18);im[m]=a[m];return im
LCL=(118,262)
# ---- the narrowing tunnel
def tunnel(k):return TUN['im'][int(cl(k)*(len(TUN['im'])-1))]
_tr=np.random.default_rng(12);TC=[(_tr.uniform(0,6.28),_tr.uniform(.45,.92),_tr.uniform(0,1),_tr.integers(8)) for _ in range(46)]
if __name__=='__main__':
    v,_=viewL(LONG,380,780,.355);c=LONG.copy();heartbeat(c,0)
    for u in np.linspace(0,1,60):x,y=road(u);cv2.circle(c,(int(x),int(y)),2,(255,255,0),-1)
    w,_=viewL(c,380,780,.355);z,_=viewL(c,300,660,1.0);h=heartopen(.1)
    for u in np.linspace(0,1,60):x,y=hway(u);cv2.circle(h,(int(x),int(y)),2,(255,255,0),-1)
    l=lungscene(0,.5);cv2.circle(l,LCL,4,(255,255,0),-1);cv2.imwrite('/tmp/pe/r1.png',np.concatenate([w,z]+[i[:480] for i in(h,l,tunnel(0),tunnel(.4),tunnel(.7),tunnel(1))],1)[...,::-1])
    cv2.imwrite('/tmp/pe/s2.png',np.concatenate([bedscene(0,0),bedscene(0,0,0,1),jamscene(1),jamscene(1,1.8),veinscene(1,0,84,slow=1)],1)[...,::-1])
