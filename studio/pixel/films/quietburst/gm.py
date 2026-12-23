"""glass germs, shards, white cells, drops, cameras"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/quietburst']
from kit import *
HERE='/home/claude/px/vid/quietburst/';A_=HERE+'a/'
pk=lambda n:pickle.load(open(A_+n+'.pkl','rb'))
def bay(h,w):return np.tile(B8,(h//8+1,w//8+1))[:h,:w]
def rp(v,p,d=.8):h,w=v.shape;return p[np.clip(np.floor(np.clip(v,0,.999)*len(p)+bay(h,w)*d),0,len(p)-1).astype(int)].astype(np.uint8)
VIO=hx('1c0636 3a1066 5e1e98 8436c4 a85ae2 c684f2 e0b2fa f6e2ff')
GHOST=hx('101a3c 1e2e5e 35508a 5478ae 7ca0ca a8c6e0 d0e4f0 f2faff')
def germ(R,rot,seed=1,pal=VIO,line=(20,4,38)):
    """a pair of lance-shaped round germs, glassy. returns rgb, mask"""
    n=int(R*4.9)|1;c=(n-1)/2;y,x=np.mgrid[0:n,0:n]-c;co,si=math.cos(rot),math.sin(rot);u=x*co+y*si;v=-x*si+y*co;im=np.zeros((n,n,3),np.uint8);M_=np.zeros((n,n),bool)
    nz=noise(n,n,max(.6,R*.10),seed) if R>5 else np.zeros((n,n))
    for s in(-1,1):
        q=(u*s-.90*R)/(1.10*R);w=v/(R*(1-.30*np.clip(q,0,1)));d=np.hypot(q,w);m=d<1;h=np.sqrt(np.clip(1-d*d,0,1));nu,nv=q*s,w;nx,ny=nu*co-nv*si,nu*si+nv*co
        l=-.55*nx-.62*ny+.45*h;val=.20+.34*np.clip(l,0,1)+.42*np.clip(d,0,1)**5*np.clip(.62*nx+.62*ny+.35,0,1)+.05*nz
        if R>14:
            k=np.sin(u*.9/R*7+2.2*np.sin(v/R*4+s))+np.sin(v/R*8.5+s);val+=.10*(np.abs(k)<.34)*(d<.72)+.05*(d<.80)*(d>.76)
        o=(np.hypot(q,w)<1+1.6/R)&~m&~M_;im[o]=line;M_|=o
        im[m]=rp(val,pal,.8)[m];sp=(np.hypot(nx+.42,ny+.46)<(.22 if R>8 else .28))&m;im[sp]=(255,240,255) if pal is VIO else (255,255,255);sp=(np.hypot(nx+.12,ny+.66)<.09)&m&(R>8);im[sp]=(246,220,255);M_|=m
    return im,M_
def caps(im,x,y,R,rot,k=.5):
    """thin sugar coat"""
    pass
NR=16
class G:
    def __init__(s,R,K=9,seed=2,pal=VIO):
        s.R=R;s.f=[germ(R,i*math.pi/NR,3,pal) for i in range(NR)];a,m=s.f[0];n=m.shape[0];r=np.random.default_rng(seed);ys,xs=np.nonzero(m);P=[]
        for sd in(-1,1):
            for j in range((K+1)//2):q=r.uniform(0,2*math.pi);d=R*(.25+.6*r.random());P.append((n/2+sd*.9*R+d*math.cos(q),n/2+.85*d*math.sin(q)))
        P=np.array(P);id_=np.hypot(xs[:,None]-P[:,0],ys[:,None]-P[:,1]).argmin(1);s.sh=[]
        for j in range(len(P)):
            k=id_==j
            if k.sum()<4:continue
            x0,x1,y0,y1=xs[k].min(),xs[k].max()+1,ys[k].min(),ys[k].max()+1;q=np.zeros((n,n),bool);q[ys[k],xs[k]]=True;b=q[y0:y1,x0:x1];e=b&~(cv2.erode(np.pad(b,1).astype(np.uint8),np.ones((3,3)))[1:-1,1:-1]>0);c=a[y0:y1,x0:x1].copy()
            if R>14:c[e]=np.minimum(255,c[e].astype(int)//2+np.array([120,96,140])).astype(np.uint8)
            s.sh.append((c,b,(x0+x1)/2-n/2,(y0+y1)/2-n/2,r.uniform(-1,1),r.uniform(.7,1.3)))
    def draw(s,im,x,y,rot,al=None,tint=None,sc=1.):
        i=int(round((rot%math.pi)/math.pi*NR))%NR;blit(im,*s.f[i],x,y,al,tint) if sc==1 else blitr(im,*s.f[i],x,y,0,sc,al,tint)
    def burst(s,im,x,y,rot,q,soft=0.,life=1.4,spread=2.6,fall=30.):
        """q seconds after the burst. soft: pieces drift down like snow and fade"""
        if q<0:return
        e=1-math.exp(-q*(5.5 if soft<.5 else 1.6));sp=lp(spread,.55,soft);co,si=math.cos(rot),math.sin(rot);al=cl((life-q)/(life*.45));
        if al<=0:return
        for a,m,dx,dy,w,f in s.sh:
            X=dx*co-dy*si;Y=dx*si+dy*co;k=1+sp*e*f;blitr(im,a,m,x+X*k+soft*3*math.sin(q*2.4+w*5),y+Y*k+fall*q*q*lp(.6,.25,soft)*f+soft*q*9*f,math.degrees(rot)+w*lp(260,46,soft)*e*(1+q),lp(1,.92,q/life),al,((170,196,236),.55*min(1,q*2)) if soft>.5 else None)
def blit(im,a,m,x,y,al=None,tint=None):
    h,w=m.shape;X=int(round(x-w/2));Y=int(round(y-h/2));x0,y0=max(0,X),max(0,Y);x1,y1=min(im.shape[1],X+w),min(im.shape[0],Y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-Y:y1-Y,x0-X:x1-X];c=a[y0-Y:y1-Y,x0-X:x1-X]
    if al is not None and al<1:q=q&(bay(im.shape[0],im.shape[1])[y0:y1,x0:x1]+.5<al) if False else q&((B8[(np.arange(y0,y1)%8)[:,None],(np.arange(x0,x1)%8)[None]]+.5)<al)
    if tint is not None:c=(c*(1-tint[1])+np.array(tint[0])*tint[1]).astype(np.uint8)
    im[y0:y1,x0:x1][q]=c[q]
def blitr(im,a,m,x,y,deg,sc=1.,al=None,tint=None):
    h,w=m.shape;n=int(math.hypot(h,w)*max(sc,.05))+3;A=cv2.getRotationMatrix2D((w/2,h/2),-deg,sc);A[0,2]+=n/2-w/2;A[1,2]+=n/2-h/2;aa=cv2.warpAffine(a,A,(n,n),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(n,n),flags=0)>0;blit(im,aa,mm,x,y,al,tint)
def ring(im,x,y,r,c,th=2,dash=False):
    if r>1:cv2.ellipse(im,(int(x),int(y)),(int(r),int(r)),0,0,360,c,th)
# toxin drops, antibiotic darts, steroid pearls
def ball_(r,pal,line):
    n=int(r*2+5)|1;im=np.zeros((n,n,3),np.uint8);im[:]=(1,2,3);M.blob(im,n/2,n/2,r,r,pal,line);return im,(im!=(1,2,3)).any(-1)
TOXP=hx('6a0a20 b01c30 ec4a34 ff8a3c ffcc6c fff2bc');TOX=[ball_(r,TOXP,(50,4,16)) for r in(2.4,3.4,4.6)]
PEARL=hx('12306e 2458a8 4a8ade 86bcf6 c4e2ff ffffff');PRL=[ball_(r,PEARL,(8,18,50)) for r in(3.2,4.6,6.4,13)]
def dart(sz=1.):
    """antibiotic: small white-gold six-sided key"""
    n=int(17*sz)|1;c=n//2;im=np.zeros((n,n,3),np.uint8);m=np.zeros((n,n),np.uint8);P=np.array([(c+6.4*sz*math.cos(a),c+6.4*sz*math.sin(a)) for a in np.arange(6)*math.pi/3+.5]);cv2.fillPoly(m,[P.astype(np.int32)],1);m=cv2.dilate(m,np.ones((3,3)))>0;im[m]=(24,40,20);k=np.zeros((n,n),np.uint8);cv2.fillPoly(k,[P.astype(np.int32)],1);y,x=np.mgrid[0:n,0:n]-c;im[k>0]=rp(.62-.045*(x+y)/sz,hx('4a6a10 86a81c c2de3c ecfa86 ffffe0'),.7)[k>0];cv2.circle(im,(c,c),max(1,int(2*sz)),(70,96,20),-1);return im,m
DRT=dart();DRTB=dart(1.9)
def wcell(sz,angry):
    """neutrophil: lobed nucleus, granules"""
    n=int(sz*2.6)|1;c=n//2;y,x=np.mgrid[0:n,0:n]-c;r=np.hypot(x,y)/sz;a=np.arctan2(y,x);R=1+(.05*np.sin(a*7)+.03*np.sin(a*12+1) if not angry else .10*np.sin(a*11)+.06*np.sin(a*17+1));m=r<R;o=r<R+2.2/sz;im=np.zeros((n,n,3),np.uint8);nz=noise(n,n,1.1,3)
    P=hx('26386e 48649e 7494c6 a4c0e0 cfe2f2 f6fcff') if not angry else hx('5a1010 98241a d4502a f48a48 fcc284 fff0ca');im[o]=(14,14,40) if not angry else (50,6,10)
    im[m]=rp(.60-.22*(x+y)/sz-.22*r**4+.07*nz,P)[m];g=m&(nz>1.5)&(r<.9);im[g]=(120,150,214) if not angry else (255,236,150)
    k=np.zeros((n,n),bool)
    for u,w,q in((-.34,-.26,.30),(.12,-.40,.26),(.36,.02,.27),(.04,.34,.30)):k|=np.hypot(x/sz-u,y/sz-w)<q
    e=cv2.dilate(k.astype(np.uint8),np.ones((3,3)))>0;im[e&m]=(24,16,60);im[k]=rp(.56-.28*(x+y)/sz,hx('2c1c62 4c3492 7052ba 9a80d6 c8b8f0'))[k];return im,o
WC=[wcell(30,0),wcell(30,1)];WS=[wcell(17,0),wcell(17,1)]
GB_,GM_,GS_=G(48,16),G(17,10),G(8.5,7)
def cam(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2
    v=cv2.warpAffine(im,np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32),(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);return v,(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
JADE=hx('021c22 043438 08504c 0e7060 1c9476 48b890 92dcb4 dcf8e0');EMB=hx('240410 4c0a16 7e161a b02e1c d85424 f0843a fab868 ffeebc');COOL=hx('06143a 0c2458 143c7e 2058a2 3a7cc0 6aa6da a8cef0 e6f6ff')
_a=cv2.resize(noise(128,128,3,3).astype(np.float32),(256,256));_b2=cv2.resize(noise(128,128,2.2,8).astype(np.float32),(256,256));_a/=_a.std();_b2/=_b2.std()
_c3=noise(256,256,15,11).astype(np.float32)
def fluid(im,box,t,hot=0.,mask=None,cool=0.,base=.40,ed=None):
    """moving fluid painted in box=(x0,y0,x1,y1)"""
    x0,y0,x1,y1=[int(q) for q in box];ys=np.arange(y0,y1)[:,None];xs=np.arange(x0,x1)[None]
    a=_a[(ys-int(t*5))&255,(xs+int(t*11))&255];b=_b2[(ys+int(t*7))&255,(xs-int(t*6))&255];v=base+.10*a+.09*b+.18*(b+a>4.4);
    if ed is not None:v=v-ed[y0:y1,x0:x1]
    z=B8[ys&7,xs&7];i=np.clip((np.clip(v,0,.999)*8+z*.8).astype(int),0,7);c=JADE[i]
    if hot>0:k=(z+.5)<np.clip((hot*1.9-.45+.55*_c3[(ys+int(t*3))&255,(xs-int(t*4))&255])*1.1,0,1)*(hot>.02);c=np.where(k[...,None],EMB[i],c)
    if cool>0:k=(z+.5)<cool*(.8+.2*a);c=np.where(k[...,None],COOL[i],c)
    r=im[y0:y1,x0:x1]
    if mask is None:r[:]=c
    else:q=mask[y0:y1,x0:x1];r[q]=c[q]
