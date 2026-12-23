"""stage pieces: monitor room, bowel wall cut lengthways, the wire, brains, volume dial"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/loudwire']
from kit import *
HERE='/home/claude/px/vid/loudwire/'
pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
PPL,AN,PR=pk('ppl'),pk('anat'),pk('props');_t=[f[30:434] for f in pk('tun')]
u8=lambda a:np.clip(a,0,255).astype(np.uint8)
BY=np.tile(B8+.5,(130,60))
RR=np.random.default_rng(8).random((400,6))
GO=(255,206,72);HOT=(255,92,60);TEAL=(40,190,160);CORAL=(228,96,78)
def cached(n,f):
    p=HERE+f'a/c_{n}.pkl'
    if not os.path.exists(p):pickle.dump(f(),open(p,'wb'),4)
    return pickle.load(open(p,'rb'))
# ------------------------------------------------------------ generic
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2);cy=cl(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
def puts(im,s,x,y,sc=1.,rot=0.,al=None,tint=None,line=True,sh=0):
    if sh:
        m=s['m'];h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+sh*.6;A[1,2]+=y-h/2+sh;k=cv2.warpAffine(m.astype(np.uint8),A,(im.shape[1],im.shape[0]),flags=0)>0;im[k]=u8(im[k]*.5)
    if line:put(im,np.zeros(s['m'].shape+(3,),np.uint8)+np.array([18,6,20],np.uint8),cv2.dilate(s['m'].astype(np.uint8),np.ones((3,3)))>0,x,y,sc,rot,al)
    return put(im,s['im'],s['m'],x,y,sc,rot,al,tint)
def tick(v,x,y,q,s=1.):
    if q<=0:return
    P=np.array([(-16,0),(-5,12),(18,-14)])*s+np.array([x,y]);k=cl(q/.16);L=[P[0]]
    if k<.4:L.append(P[0]+(P[1]-P[0])*k/.4)
    else:L+=[P[1],P[1]+(P[2]-P[1])*(k-.4)/.6]
    p=[np.array(L).round().astype(np.int32)]
    for w,c in((int(11*max(1,s*.8)),(6,30,26)),(int(7*max(1,s*.8)),(40,206,150)),(2,(190,255,226))):cv2.polylines(v,p,False,c,w)
def tag(v,x,y,s,col=(22,18,30),bg=(246,240,224),f=None):
    f=f or VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+12;x0=int(x-w/2);v[max(0,y-13):y+18,max(0,x0+3):x0+w+3]=(10,8,16);v[max(0,y-16):y+16,max(0,x0-2):x0+w+2]=(18,14,24);v[max(0,y-14):y+14,max(0,x0):x0+w]=bg;txt(v,(int(x),y),s,f,col,'mm');return w
# ------------------------------------------------------------ the monitor and the room
def _screens():
    yy,xx=np.mgrid[0:404,0:560];d=np.hypot(xx-280,yy-202);o=[]
    for f in _t:
        g=f.copy();g[d>262]=(8,10,16);k=(d>258)&(d<=262);g[k]=(60,74,90);g[:,:6]=(8,10,16);g[:,-6:]=(8,10,16);o.append(g)
    return [o,[cv2.resize(g,(280,202),interpolation=cv2.INTER_AREA) for g in o],[cv2.resize(g,(140,101),interpolation=cv2.INTER_AREA) for g in o]]
SCR=cached('scr',_screens)
def tunf(t):n=len(_t);i=int(t*9)%(2*n-2);return i if i<n else 2*n-2-i
def tunnel(t):
    im=np.zeros((H,W,3),np.uint8);f=_t[tunf(t)];return cv2.resize(f[:,130:430],(300,404),interpolation=0)
def onscreen(v,p,t,tk=None):
    q=np.float32([p(*a) for a in PPL['q']]);wd=q[1,0]-q[0,0];L=0 if wd>330 else 1 if wd>170 else 2;s=SCR[L][tunf(t)].copy();h,w=s.shape[:2]
    if tk is not None and tk>0:tick(s,int(w*.80),int(h*.72),tk,h/404*3.4)
    if int(t*2)%2:cv2.circle(s,(int(w*.055),int(h*.08)),max(2,h//44),(236,50,60),-1)
    M_=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),q);a=cv2.warpPerspective(s,M_,(VW,VH),flags=0);m=cv2.warpPerspective(np.full((h,w),255,np.uint8),M_,(VW,VH),flags=0)>0;v[m]=a[m]
    # soft reflection line
    return q
def room(t,cam,pose,k=0,tk=None,wiggle=0.):
    im=PPL[pose][k]['im'];v,p=view(im,*cam);q=onscreen(v,p,t,tk) if pose in('wide','ok') else None
    r=RR[:14]
    for a in r:x,y=int((a[0]*VW+t*6*a[2])%VW),int((a[1]*VH-t*8*(.3+a[3]))%VH);v[y,x]=(255,236,196)
    return v,p,q
# ------------------------------------------------------------ bowel wall: texture (depth from the lumen, x)
def _wall():
    h,w=64,700;y,x=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,2,3);n2=noise(h,w,6,4);im=np.zeros((h,w,3),np.uint8);xx=x+2*np.sin(y*.3+x*.05)
    # lining with its glands
    P=10.;u=(xx/P)%1-.5;cell=np.abs(((y+3*(np.abs(u)<.5))/3.2)%1-.5);v=.70-.55*np.exp(-(u/.10)**2)*(y>1)*(y<13)+.10*n-.16*(cell>.42)-.010*y+.12*(np.abs(u)>.3)*(np.abs(u)<.42);im[:]=ramp(np.clip(v,0,.99),hx('4a0c1c 7c1e30 ae3e48 d46460 ec8e7c f8b49a fcd4bc ffecdc'),.8)
    k=(np.abs(np.abs(u)-.40)<.09)&(((y+2*np.floor(xx/P)%3)%4)<2)&(y>2)&(y<14);im[k]=(96,34,96)
    k=y>14.5;v=.50+.12*n+.10*n2;q=ramp(np.clip(v,0,.99),hx('5a2230 8a3c3e b8605a'),.8);im[k]=q[k];k=(y>16);v=.62+.13*np.sin(xx*.16+y*.9+4*n2)+.09*n;q=ramp(np.clip(v,0,.99),hx('7a4450 a46a68 c89488 e2b8a4 f4d8c4 fff0e2'),.8);im[k]=q[k]
    # little vessels in the pale layer
    for i in range(34):
        cx=i*21+6*math.sin(i*7);cy=21+2*math.sin(i*3);c=((190,30,44),(250,120,110)) if i%2 else ((44,54,150),(130,150,230));cv2.circle(im,(int(cx),int(cy)),4,(40,8,24),-1);cv2.circle(im,(int(cx),int(cy)),3,c[0],-1);cv2.circle(im,(int(cx)-1,int(cy)-1),1,c[1],-1)
    # ring muscle cut across: bundles of round fibres
    a,_,_=cells(h,w,7,6,hx('5a0e18 861c22 b03430 cc5444 e27a60'),(48,4,16),seed=4) if True else (0,0,0);k=(y>26)&(y<39);im[k]=a[k];k=(np.abs(y-26)<1);im[k]=(70,14,26)
    # nerve net layer
    k=(y>=39)&(y<44);q=ramp(np.clip(.45+.2*n,0,.99),hx('3a1422 5c2430 7e3a40'),.8);im[k]=q[k]
    # long muscle: fibres run with the bowel
    k=(y>=44)&(y<53);v=.52+.24*np.sin(y*2.1+.6*np.sin(xx*.07)+n2)+.08*n;q=ramp(np.clip(v,0,.99),hx('5a0e18 861c22 b03430 d05a48 ea8a6c f8b696'),.8);im[k]=q[k]
    k=y>=53;im[k]=(244,196,176);k=y>=55;im[k]=(150,70,70);k=y>=56;im[k]=(24,6,18);return im
WALL=cached('wall',_wall);FARN=noise(120,700,2,9)*.5+noise(120,700,7,8)*.5;FV=noise(120,700,5,21)
FARP=hx('24060e 4a0f1c 7a2230 a63e42 c86058 e08674 f0aa92 fad0b8 fff0e0')
STP=hx('1c0c04 3a1c08 5c3010 7e481a a06428 bc8240 d6a664 ecca92 fae8c4')
def radius(x,cx0,r0,bub):
    """half width of the lumen; bub=[(x,strength,width)]"""
    hs=r0*(1+.10*np.cos((x-cx0)/96*2*np.pi));b=np.zeros_like(x,float)
    for bx,a,wd in bub:b+=a*np.exp(-((x-bx)/wd)**2)
    return hs+b,b
def bowel(im,cy,r0,t,bub=(),fill=None,flow=0.,off=0,th=1.,hot=0.,light=None,bend=3.):
    """bub = bubbles [(x, radius)]; th = wall squeeze; fill 'loose'/'hard'"""
    h,w=im.shape[:2];x=np.arange(w,dtype=float);st=[(bx,R*.52,R*1.5) for bx,R in bub];r,b=radius(x+off,48,r0,[(bx+off,a,wd) for bx,a,wd in st]);c=cy+bend*np.sin((x+off)/60.);y0,y1=max(0,int(cy-r.max()-62)),min(h,int(cy+r.max()+62));Y=np.arange(y0,y1)[:,None].astype(float);dy=Y-c[None];d=np.abs(dy)-r[None];thin=th*(1+.42*b/(r0*.5))[None];di=(d*thin).astype(int);xi=((x+off).astype(int)%700)[None]+np.where(dy>0,37,0);sub=im[y0:y1]
    k=(d>=0)&(di<56);tex=WALL[np.clip(di,0,63),np.broadcast_to(xi,di.shape)%700];sh=np.where(dy<0,1.03-.008*np.clip(di,0,50),.80+.004*np.clip(di,0,50))
    if hot>0:sh=sh*(1+.10*hot*math.sin(t*40))
    sub[k]=u8(tex*sh[...,None])[k]
    # shadow under the tube
    k=(di>=56)&(di<62)&(dy>0);sub[k]=u8(sub[k]*.55)
    # far wall seen through the cut
    k=d<0;u=np.clip(dy/r[None],-1,1);xf=(x+off)[None]+11*(1-u*u);fold=((xf-96*.5)/96)%1;fv=.44+.20*u-.20*np.abs(u)**4+.05*FARN[np.clip((Y-y0).astype(int),0,119),((x+off).astype(int)%700)[None]]-.26*np.exp(-((fold-.50)/.045)**2)+.18*np.exp(-((fold-.60)/.05)**2);ve=np.abs(FV[np.clip((Y-y0).astype(int),0,119),((x+off).astype(int)%700)[None]])<.05;fv=fv-.12*ve
    if light is not None:fv=fv*.62+.62*np.exp(-np.clip((x[None]-light),0,999)/110.)*(x[None]>light-6)*(np.abs(dy)<8+.55*np.clip(x[None]-light,0,999))
    q=ramp(np.clip(fv,0,.99),FARP,.85)
    if fill=='loose':
        s=FARN[np.clip((Y-y0+6*np.sin((x[None]-flow)/19.)).astype(int),0,119),((x[None]-flow+14*u*u).astype(int)%700)];top=-r*.62+3*np.sin((x-flow*.7)/13.)+2*np.sin((x-flow)/5.);liq=dy>top[None];g=np.clip(.52+.16*s-.10*u+.20*(np.abs(dy-top[None])<2)+.10*(np.sin((x[None]-flow)/9+dy*.5)>.86),0,.99);z=ramp(g,STP[1:],.85);q[liq]=z[liq]
        for i in range(12):
            bx=(RR[i,0]*w+flow*(.7+.5*RR[i,1]))%(w+20)-10;j=int(cl(bx,0,w-1));by=c[j]+(RR[i,2]-.35)*r[j]*1.1-y0
            if by>c[j]+top[j]-y0+4:cv2.circle(q,(int(bx),int(by)),2+int(3*RR[i,3]),(250,226,170),1)
    sub[k]=q[k]
    if fill=='hard':
        for i,a in enumerate((18,62,104,150,192,236,282)):
            if a-w>20:break
            j=int(cl(a,0,w-1));jx=.8*math.sin(t*9+i*2);[M.blob(im,a+jx+ux*9,c[j]+r[j]*.12+uy*8+(i%2)*3,ur*(1-.06*(i%3)),ur*.86,STP[:7],(18,8,6),i*4+zi) for zi,(ux,uy,ur) in enumerate(((-1,-.7,13),(1.,-.9,12),(-.9,1.,13),(1.1,.8,13),(.1,.05,15)))]
            for z in range(5):zx,zy=a+(RR[i*5+z,0]-.5)*22,c[j]+(RR[i*5+z,1]-.4)*r[j]*.9;cv2.line(im,(int(zx),int(zy)),(int(zx+5),int(zy+2)),(60,32,12),1)
    # lining edge
    for sg in(-1,1):
        p=np.stack([x,c+sg*r],1).round().astype(np.int32);cv2.polylines(im,[p],False,(60,8,22),3);cv2.polylines(im,[p+[0,sg]],False,(255,214,196),1)
    for bx,R in bub:gas(im,bx,c[int(cl(bx,0,w-1))],R,t)
    # gold nerve net between the muscle layers, with endings reaching the lining
    for sg in(-1,1):
        rr=(r+41/thin[0]*1.);p=np.stack([x,c+sg*rr+1.2*np.sin((x+off)*.35)],1).round().astype(np.int32);col=np.array([214,160,50])*(1-hot)+np.array([255,236,140])*hot
        for xx in range(int(-off%46),w,46):
            e=int(cl(xx+4*math.sin(xx),0,w-1));pp=[(xx,c[xx]+sg*rr[xx]),(xx+3,c[xx]+sg*(r[xx]+24/thin[0,xx])),(xx-3,c[xx]+sg*(r[xx]+13/thin[0,xx])),(xx+1,c[xx]+sg*(r[xx]+5))];pp=[np.array(pp).round().astype(np.int32)];cv2.polylines(im,pp,False,(40,16,10),4);cv2.polylines(im,pp,False,tuple(int(a) for a in col),2);cv2.circle(im,(int(xx+1),int(c[xx]+sg*(r[xx]+5))),2,(255,240,170),-1);
        cv2.polylines(im,[p],False,(40,16,10),5);cv2.polylines(im,[p],False,tuple(int(a) for a in col),3);cv2.polylines(im,[p-[0,1]],False,(255,232,150),1)
        for xx in range(int(23-off%46),w,46):
            if 0<=xx<w:cv2.circle(im,(xx,int(c[xx]+sg*rr[xx])),5,(40,16,10),-1);cv2.circle(im,(xx,int(c[xx]+sg*rr[xx])),4,tuple(int(a) for a in col),-1);cv2.circle(im,(xx,int(c[xx]+sg*rr[xx])),1,(110,60,20),-1)
    return dict(c=c,r=r,rr=r+41/thin[0])
def gas(im,x,y,R,t):
    """one gas bubble: clear, bright rim, two highlights"""
    a=R*(1+.05*math.sin(t*7));b=R*(1-.05*math.sin(t*7))*.92;h,w=im.shape[:2];x0,x1,y0,y1=[int(cl(q,0,l)) for q,l in((x-a-3,w),(x+a+4,w),(y-b-3,h),(y+b+4,h))]
    if x1<=x0 or y1<=y0:return
    yy,xx=np.mgrid[y0:y1,x0:x1];g=np.hypot((xx-x)/a,(yy-y)/b);s=im[y0:y1,x0:x1];k=g<1;q=s*.62+np.array([120,200,226])*.34*(.55+.75*g[...,None]**3);s[k]=u8(q)[k];lit=((xx-x)/a*-.6+(yy-y)/b*-.7);k=(g<.93)&(g>.76)&(lit>.45);s[k]=(232,252,255);k=(g<.92)&(g>.80)&(lit<-.62);s[k]=(150,226,240);k=np.hypot((xx-x)/a+.36,(yy-y)/b+.40)<.13;s[k]=(255,255,255);k=(np.abs(g-1)<1.6/R);s[k]=(20,50,74);k=(np.abs(g-.93)<1.2/R);s[k]=(190,240,250)
# ------------------------------------------------------------ backdrop: a sleeping sound wave
def _bk(h,w,seed):
    v=.26+.10*noise(h,w,30,seed)+.05*noise(h,w,8,seed+1);return ramp(np.clip(v,0,.99),hx('060818 0c1028 141a3e 1e2858 2c3c78'),.9).astype(np.uint8)
def _bkh(h,w,seed):
    v=.30+.12*noise(h,w,26,seed)+.05*noise(h,w,8,seed+1);return ramp(np.clip(v,0,.99),hx('180414 2e0a22 4a1230 6c1c3c 94304a'),.9).astype(np.uint8)
BKT=cached('bkt',lambda:[_bk(780,300,5),_bkh(780,300,5)])
def backdrop(h,w,t,hot=0.,waves=((214,.8),)):
    im=BKT[1 if hot>.5 else 0][:h,:w].copy();x=np.arange(0,w+4,3)
    for y0,g in waves:
        for j in range(3):
            am=g*(2.2+13*hot)*(1-.25*j);y=y0+am*np.sin(x*(.10+.05*hot)+t*(3+16*hot)+j)*np.sin(x*.031+j*1.3+t)+(am*.5*np.sin(x*.9+t*31+j) if hot else 0);cv2.polylines(im,[np.stack([x,y],1).round().astype(np.int32)],False,((40,54,104),(52,70,128),(66,88,150))[j] if hot<.5 else ((120,30,54),(150,40,60),(196,64,70))[j],1)
    return im
# ------------------------------------------------------------ the wire
def path(P,n=60):
    P=np.array(P,float);s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    from scipy.interpolate import PchipInterpolator as I
    q=np.linspace(0,s[-1],n);return np.stack([I(s,P[:,i])(q) for i in(0,1)],1)
def wire(im,P,t,hot=0.,wd=9,calm=None,speed=.9):
    """a nerve bundle twisted like a cable. calm: 0..1 position of the single quiet pulse"""
    n=len(P);h,w=im.shape[:2];T=np.gradient(P,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9;N=np.stack([-T[:,1],T[:,0]],1);jt=np.zeros((n,2))
    if hot>0:jt=N*(1.8*hot*np.sin(np.arange(n)*.9+t*70))[:,None]
    Q=P+jt
    if hot>0:
        x0,x1,y0,y1=[int(a) for a in(max(0,Q[:,0].min()-46),min(w,Q[:,0].max()+46),max(0,Q[:,1].min()-10),min(h,Q[:,1].max()+10))]
        if x1>x0 and y1>y0:
            g=np.full((y1-y0,x1-x0),255,np.uint8);cv2.polylines(g,[(Q-[x0,y0]).round().astype(np.int32)],False,0,1);d=cv2.distanceTransform(g,cv2.DIST_L2,3);k=BY[:g.shape[0],:g.shape[1]]<hot*(.78+.14*math.sin(t*37))*np.exp(-d/15.)-.05;s=im[y0:y1,x0:x1];s[k]=u8(s[k]*.35+np.array([255,96,40])*.72);k=BY[:g.shape[0],:g.shape[1]]<hot*np.exp(-d/6.);s[k]=u8(s[k]*.3+np.array([255,196,90])*.75)
    q=[Q.round().astype(np.int32)];cv2.polylines(im,q,False,(30,12,8),wd+4);cv2.polylines(im,q,False,(150,92,24) if hot<.5 else (220,110,30),wd)
    ph=np.arange(n)*.55
    for j in range(3):
        o=N*((wd*.36)*np.sin(ph+j*2.09))[:,None];cv2.polylines(im,[(Q+o).round().astype(np.int32)],False,((206,146,44),(240,190,80),(255,226,140))[j],2 if wd>7 else 1)
    if calm is not None and 0<=calm<=1:
        i=int(calm*(n-1));x,y=Q[i];cv2.circle(im,(int(x),int(y)),wd//2+2,(255,244,190),1);cv2.circle(im,(int(x),int(y)),max(2,wd//3),(255,255,230),-1)
    if hot>0:
        for j in range(7):
            i=int(((t*speed*2.2+j/7)%1)*(n-1));x,y=Q[i];cv2.circle(im,(int(x),int(y)),wd//2+4,(255,240,150),-1);cv2.circle(im,(int(x),int(y)),wd//2+1,(255,255,255),-1)
        r=np.random.default_rng(int(t*18))
        for j in range(int(5*hot)):
            i=int(r.integers(4,n-4));p=Q[i];s=r.choice([-1,1]);z=[p]
            for m_ in range(4):z.append(z[-1]+N[i]*s*r.uniform(4,9)+T[i]*r.uniform(-8,8))
            z=[np.array(z).round().astype(np.int32)];cv2.polylines(im,z,False,(255,120,50),3);cv2.polylines(im,z,False,(255,250,200),1)
# ------------------------------------------------------------ brains
def brain(im,which,x,y,t,hot=0.,calm=0.,sc=1.):
    """x,y = centre of the sprite; calm = small glimmer at the stem"""
    s=AN[which];a=s['im'];m=s['m'];h,w=m.shape
    if hot<=0:
        g=(a@np.array([.3,.59,.11]))[...,None];a=u8(a*.62+g*np.array([.20,.24,.40]))
        if calm>0:
            yy,xx=np.mgrid[0:h,0:w];d=np.hypot(xx-w*.52,yy-h*.80);k=(BY[:h,:w]<calm*np.exp(-d/(w*.08)))&m;a=a.copy();a[k]=u8(a[k]*.5+np.array([255,220,120])*.5)
    else:
        yy,xx=np.mgrid[0:h,0:w];d=np.hypot(xx-w*.52,yy-h*.85);r=(t*2.4)%1;z=np.maximum(np.exp(-((d/w-r*1.0)/.09)**2),np.exp(-((d/w-((r+.5)%1)*1.0)/.09)**2));a=u8(a*np.array([1.12,.80,.66])+np.array([26,0,0]));k=(BY[:h,:w]<hot*.85*z);a[k]=u8(a[k]*.40+np.array([255,206,96])*.68)
        x+=1.6*hot*math.sin(t*63);y+=1.3*hot*math.cos(t*51)
        # halo
        o=cv2.dilate(m.astype(np.uint8),np.ones((3,3)));d2=cv2.distanceTransform(1-np.pad(o,30),cv2.DIST_L2,3);k=(np.pad(o,30)==0)&(BY[:h+60,:w+60]<hot*(.75+.15*math.sin(t*30))*np.exp(-d2/9.)-.05);put(im,np.zeros((h+60,w+60,3),np.uint8)+np.array([255,96,50],np.uint8),k,x,y,sc)
    puts(im,dict(im=a,m=m),x,y,sc)
# ------------------------------------------------------------ the dial
LC=lambda f:(70,220,170) if f<.45 else (255,196,70) if f<.72 else (255,80,74)
def dial(v,x,y,R,val,t=0.):
    """small round volume knob with its arc of lamps"""
    jx=int(round(math.sin(t*60)*(val>7.5)));x+=jx;cv2.circle(v,(x,y),R+7,(10,8,18),-1);n=11
    for i in range(n):
        a=math.radians(-225+270*i/(n-1));on=i<=val+.01;c=LC(i/(n-1)) if on else (58,58,80);px,py=x+math.cos(a)*(R+4),y+math.sin(a)*(R+4);v[int(py)-1:int(py)+2,int(px)-1:int(px)+2]=c
    cv2.circle(v,(x,y),R,(40,40,58),-1);cv2.circle(v,(x,y),R-1,(204,196,206),-1);cv2.circle(v,(x+1,y+1),R-3,(120,112,132),-1);cv2.circle(v,(x-1,y-1),R-5,(226,220,226),-1);a=math.radians(-225+27*val);cv2.line(v,(int(x+math.cos(a)*2),int(y+math.sin(a)*2)),(int(x+math.cos(a)*(R-2)),int(y+math.sin(a)*(R-2))),(200,40,50),3)
def panel(v,x,y,name,val,t,w=118,col=None):
    """name + dial + number"""
    c=LC(val/10.);h=42;v[y+3:y+h+3,x+3:x+w+3]=(6,4,10);v[y-1:y+h+1,x-1:x+w+1]=(18,14,24);v[y:y+h,x:x+w]=(22,20,38);v[y:y+2,x:x+w]=c;txt(v,(x+6,y+22),name,VT(32),(250,240,222),'lm');dial(v,x+w-(44 if w>130 else 48),y+22,13,val,t);txt(v,(x+w-5,y+22),str(int(round(val))),VT(32),c,'rm')
_yy,_xx=np.mgrid[0:VH,0:VW].astype(float)
def _pan():
    v=.34+.05*noise(VH,VW,1,3)+.10*np.repeat(noise(VH,8,1.2,5)[:, :1],VW,1)+.16*np.exp(-((_xx-60)**2+(_yy-90)**2)/30000.)-.0002*_yy;im=ramp(np.clip(v,0,.99),hx('0c1418 142228 1e343a 2c4a50 426a6e 6a9694 a4c6c0'),.9).astype(np.uint8)
    for x,y in((22,30),(248,30),(22,430),(248,430)):cv2.circle(im,(x+1,y+2),9,(8,10,14),-1);cv2.circle(im,(x,y),8,(150,160,164),-1);cv2.circle(im,(x-1,y-1),6,(206,212,212),-1);cv2.line(im,(x-5,y-3),(x+5,y+3),(40,44,52),2)
    return im
PAN=_pan()
def bigdial(t,val,name='VOLUME',cy=236):
    im=PAN.copy();cx=135;d=np.hypot(_xx-cx,_yy-cy);a=np.arctan2(_yy-cy,_xx-cx);R=74
    k=np.hypot(_xx-cx-9,_yy-cy-13)<R+6;im[k]=u8(im[k]*.38)
    for i in range(41):
        f=i/40;q=math.radians(-225+270*f);big=i%4==0;c=LC(f) if f*10<=val+.05 else (52,60,66);p0=np.array([cx+math.cos(q)*88,cy+math.sin(q)*88]);p1=p0+np.array([math.cos(q),math.sin(q)])*(13 if big else 7);cv2.line(im,tuple(p0.round().astype(int).tolist()),tuple(p1.round().astype(int).tolist()),(8,10,14),6 if big else 4);cv2.line(im,tuple(p0.round().astype(int).tolist()),tuple(p1.round().astype(int).tolist()),c,4 if big else 2)
        if i%8==0:n=int(f*10);txt(im,(int(cx+math.cos(q)*116),int(cy+math.sin(q)*114)),str(n),VT(32),(240,236,220),'mm')
    th=math.radians(-225+27*val);k=(d<R)&(d>=R-20);v=.46+.34*np.cos(a+2.36)+.17*np.sign(np.sin(30*(a-th)))-.012*(d-R+10);im[k]=ramp(np.clip(v,0,.99),hx('0a0814 1c1828 322c42 50485e 7a7086 aaa0b0 dcd4dc'),.8)[k]
    k=d<R-20;v=.60+.22*np.abs(np.cos(a*1.0+.8))**6+.10*np.cos(a+2.36)+.03*np.sin(d*2.2);im[k]=ramp(np.clip(v,0,.99),hx('3a3044 5e5268 8a7e92 b6aab8 dccfd8 f6eef0 ffffff'),.8)[k]
    for r,c,wd in((R,(12,8,18),2),(R-20,(20,14,28),2)):cv2.circle(im,(cx,cy),r,c,wd)
    e=(int(cx+math.cos(th)*(R-5)),int(cy+math.sin(th)*(R-5)));s=(int(cx+math.cos(th)*20),int(cy+math.sin(th)*20));cv2.line(im,s,e,(40,6,14),10);cv2.line(im,s,e,(226,50,58),6);cv2.line(im,s,e,(255,150,140),1)
    txt(im,(135,62),name,VT(48),(244,238,222),'mm');return im
# ------------------------------------------------------------ colon and ghost
COLW=AN['col']['w'];COLIM,COLMK=AN['col']['im'],AN['col']['m']
