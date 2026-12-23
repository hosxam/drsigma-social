"""the glass man: layers put together, the gold wire with running sparks, the bruise"""
import sys;sys.path[:0]=['/home/claude/px/vid/eyelidwire','/home/claude/px']
from kit import *
from geo_wire import *
from scipy.ndimage import gaussian_filter as gf
HERE='/home/claude/px/vid/eyelidwire/'
BB=lambda h,w:np.tile(B8+.5,(h//8+1,w//8+1))[:h,:w]
def noise2(h,w,s,seed=0):
    g=gf(np.random.default_rng(seed).standard_normal((h,w)),s,mode="wrap");return g/g.std()
dil=lambda m,n=3:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
er=lambda m,n=3:cv2.erode(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
GW=hx('3a1c04 6e3a06 a8640a dc9414 fcbe2a ffdc5c fff0a0 fffce0');GR=hx('17141c 2a2630 403a46 585060 70687a 8a8292')
def viewL(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2) if a<w else w/2;cy=cl(cy,b/2,h-b/2) if b<h else h/2;A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
class Body:
    def __init__(s,n):
        D=pickle.load(open(HERE+'a/%s.pkl'%n,'rb'));s.D=D;s.n=n;s.s=D['s'];s.cen=D['cen'];S=D['skin'];m=S['m'];h,w=m.shape;s.h,s.w=h,w;s.near=n=='near';k=w/300.
        z=np.where(m,S['z'].astype(float),S['z'][m].min());zf=gf(z,1.2*k);gy,gx=np.gradient(zf);nz=1/np.sqrt(1+(gx**2+gy**2)*s.s**2);YY,XX=np.mgrid[0:h,0:w]
        bg=ramp(np.clip(.22+.09*noise2(h,w,24*k,4)+.42*np.exp(-(((XX/w-.40)/.46)**2+((YY/h-.52)/.34)**2)),0,.99),hx('03080a 06120f 0a1f1a 103029 184539'),.9).astype(np.uint8)
        lx=np.clip((-gx*.6*s.s-gy*.7*s.s)*nz,-1,1);v=np.clip((1-nz)**1.25*.66+.12+.12*lx+.03*noise2(h,w,2.*k**.5,8),0,.99);g=ramp(v,hx('08201e 0d332e 14504a 1f746a 3a9c8c 74cbb4 c4f4e0'),.9)
        im=bg.copy();im[m]=g[m];e=m&~er(m,3);im[e]=(150,236,206)
        def lay(q,kk,t=(6,34,32)):
            d=D[q];a=d['m'];im[a]=np.clip(d['im'][a]*kk+np.array(t)*(1-kk),0,255).astype(np.uint8)
        lay('back',.42);lay('spine',.62);lay('lung',.92,(30,10,24));
        d=D['front'];a=d['m'];im[a&(BB(h,w)<.42)]=np.clip(d['im'][a&(BB(h,w)<.42)]*.55,0,255).astype(np.uint8)
        lay('rib1',.95);lay('cord',1.);lay('brain',.86,(40,16,50));lay('eyes',1.)
        ir=D['eyes']['iris'];ex=[s.px((sx*.0365,.810))for sx in(-1,1)]
        for x,y in ex:
            r=np.hypot(XX-x,YY-y);em=D['eyes']['m'];q=em&(r<.0062*s.s);im[q]=hx('3c4a1c 5a6a2a 82903e a8b25a')[np.clip((2+np.sin(np.arctan2(YY-y,XX-x)*9)+BB(h,w))[q].astype(int),0,3)];im[em&(np.abs(r-.0062*s.s)<max(.6,.35*k))]=(20,16,10)
        s.eyes=ex;s.b0=im                                            # no artery, no arm nerves
        s.YY,s.XX=YY,XX;s.C={}
        # wire: shaded tube with a running parameter
        P=np.stack(s.px(WIRE),-1);s.P=P;L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];s.L=L;R=3.6 if s.near else 1.7
        u=np.zeros((h,w));best=np.full((h,w),1e9);sd=np.zeros((h,w));pad=int(R*4+4)
        for i in range(len(P)-1):
            a,b=P[i],P[i+1];x0,x1=sorted((a[0],b[0]));y0,y1=sorted((a[1],b[1]));sl=(slice(max(0,int(y0)-pad),min(h,int(y1)+pad)),slice(max(0,int(x0)-pad),min(w,int(x1)+pad)));xx,yy=XX[sl]-a[0],YY[sl]-a[1];d=b-a;dd=(d@d)+1e-9;t=np.clip((xx*d[0]+yy*d[1])/dd,0,1);ds=np.hypot(xx-t*d[0],yy-t*d[1]);k_=ds<best[sl];best[sl]=np.where(k_,ds,best[sl]);u[sl]=np.where(k_,L[i]+t*(L[i+1]-L[i]),u[sl]);sd[sl]=np.where(k_,(-(xx-t*d[0])*.6-(yy-t*d[1])*.7)/R,sd[sl])
        bl=lambda c,r:np.abs(u/L[-1]-c)*L[-1]<r
        s.uu=u/L[-1];fr=lambda q:float(s.uu_of(q));s.ug=s.uu_of((-.0475,.630));s.uc=s.uu_of((-.0262,.735));s.ux=s.uu_of((-.0065,.624))
        rr=R*(1+.75*np.exp(-((s.uu-s.ug)*L[-1]/(R*3.2))**2)+.55*np.exp(-((s.uu-s.uc)*L[-1]/(R*3.6))**2)) # two swellings: the relay stations
        s.wm=best<rr;s.wo=(best<rr+(1.6 if s.near else 1.1))&~s.wm;s.wh=(best<rr*3.0)&~s.wm&~s.wo;s.sh=np.clip(.52+.40*np.clip(sd*R/rr,-1,1)-.18*(best/rr)**2,0,.99);s.best=best
    def px(s,q):
        q=np.asarray(q,float);return (q[...,0]-s.cen[0])*s.s+s.w/2,s.h/2-(q[...,1]-s.cen[1])*s.s
    def uu_of(s,q):
        x,y=s.px(np.array(q));i=int(np.argmin(np.hypot(s.P[:,0]-x,s.P[:,1]-y)));return s.L[i]/s.L[-1]
    def at(s,u):
        q=cl(u)*s.L[-1];return np.array([np.interp(q,s.L,s.P[:,0]),np.interp(q,s.L,s.P[:,1])])
    def base(s,art=True,plex=None,rib=1.,clav=False):
        """rib: 1 = extra rib in place, 0 = gone, 'ghost' = dotted outline"""
        key=(art,plex,rib,clav)
        if key in s.C:return s.C[key]
        im=s.b0.copy();D=s.D
        def lay(d,kk=1.):
            a=d['m'];o=dil(a)&~a;im[o]=(im[o]*.35).astype(np.uint8);im[a]=np.clip(d['im'][a]*kk,0,255).astype(np.uint8)
        if rib==1.:lay(D['xrib'])
        if art:lay(D['art'],.92)
        if plex is not None:lay(D['plex%d'%plex])
        if clav:d=D['clav'];a=d['m']&(BB(s.h,s.w)<.5);im[a]=d['im'][a]
        s.C[key]=im;return im
    def frame(s,t,wire=1.,upto=1.,cut=0.,bruise=0.,spark=True,sp=.16,sl=None,scan=None,**k):
        """upto: wire drawn as far as this; cut 0..1: grey creeps from the bruise to the eye; scan=(y0,y1) world rows already swept by the scanner"""
        sl=sl or (slice(0,s.h),slice(0,s.w));oy,ox=sl[0].start,sl[1].start;im=s.base(**k)[sl].copy();b=BB(s.h,s.w)[sl];U=s.uu[sl];best=s.best[sl];XX,YY=s.XX[sl],s.YY[sl]
        if scan is not None:
            q=(YY>scan[0])&(YY<scan[1]);g=(im@np.array([.3,.59,.11]))/255.;c=ramp(np.clip(g*1.25+.02,0,.99),hx('02060c 08182a 123450 1f5a80 3a8cb0 74bcd4 b8e4ee f2feff'),.8);im[q]=c[q].astype(np.uint8)
        if wire>0:
            on=U<=upto;dead=(U>s.ug-.004)&(U<s.ug+(1.01-s.ug)*cut) if cut>0 else np.zeros_like(on);wm,wo,sh=s.wm[sl],s.wo[sl],s.sh[sl]
            q=s.wh[sl]&on&~dead&(b<.57*wire*np.clip(1-best/(11 if s.near else 5),0,1));im[q]=np.clip(im[q]*.5+np.array([255,196,60])*.42,0,255).astype(np.uint8)
            im[wo&on]=(26,12,8);q=wm&on;v=sh
            if spark:
                f=((U*7-t*sp*7)%1);pul=np.exp(-((f-.5)/.09)**2)
                if cut>0:pul=np.where(U>s.ug-.01,0,pul)
                v=np.clip(v+.55*pul,0,.99)
            ys,xs=np.nonzero(q);vv,bb=v[ys,xs],b[ys,xs]-.5;pal=GW[np.clip(np.floor(vv*8+bb*.7),0,7).astype(int)]
            if cut>0:dd=dead[ys,xs];pal=np.where(dd[:,None],GR[np.clip(np.floor(vv*6+bb*.7),0,5).astype(int)],pal)
            im[ys,xs]=pal
            if upto>.02:                                                # the place in the brain where it starts
                x,y=s.at(0);r=np.hypot(XX-x,YY-y);R=(8 if s.near else 3.6)*(1+.12*math.sin(t*6));im[r<R+1.6]=(26,12,8);q=r<R;im[q]=GW[np.clip(6.5-r[q]/R*4+(-(XX-x)-(YY-y))[q]/R*1.2,1,7).astype(int)]
        if bruise>0:
            x,y=s.at(s.ug);R=(30 if s.near else 13)*bruise;d=np.hypot(XX-x,(YY-y)*1.1)+(4 if s.near else 1.6)*np.sin(np.arctan2(YY-y,XX-x)*5+1);q=(d<R)&(b<1.25-d/R*.9)&~s.wm[sl];im[q]=np.clip(im[q]*.35+np.array([92,20,96])*.75,0,255).astype(np.uint8);q=(d<R*.85)&s.wm[sl];im[q]=hx('1a0620 3c0e48 641c6e 8c3488 b45aa0')[np.clip(s.sh[sl][q]*5,0,4).astype(int)]
        return im
    def cam(s,cx,cy,z):
        a,b=VW/z,VH/z;return (cl(cx,a/2,s.w-a/2) if a<s.w else s.w/2),(cl(cy,b/2,s.h-b/2) if b<s.h else s.h/2)
    def view(s,t,cx,cy,z,over=None,**k):
        """only the part the camera sees is worked out. over(im,ox,oy) may paint on the world"""
        cx,cy=s.cam(cx,cy,z);a,b=VW/z/2,VH/z/2;y0,y1,x0,x1=max(0,int(cy-b)-3)//8*8,min(s.h,int(cy+b)+4),max(0,int(cx-a)-3)//8*8,min(s.w,int(cx+a)+4);im=s.frame(t,sl=(slice(y0,y1),slice(x0,x1)),**k)
        if over:over(im,x0,y0)
        A=np.array([[1/z,0,cx-a-x0],[0,1/z,cy-b-y0]],np.float32);return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE),(lambda x,y:(int((x-cx+a)*z),int((y-cy+b)*z)))
if __name__=='__main__':
    W_=Body('wide');N_=Body('near');o=[W_.frame(1.,plex=5,clav=True),W_.frame(1.,plex=0,rib=0.),W_.frame(1.,cut=1.,bruise=1.,rib=0.)]
    a=np.concatenate(o,1);f=N_.frame(1.,plex=5);g=N_.frame(1.,rib=0.,cut=.6,bruise=1.);b=np.concatenate([f,g],1)
    cv2.imwrite(HERE+'t/w.png',cv2.resize(a,None,fx=2,fy=2,interpolation=0)[...,::-1]);cv2.imwrite(HERE+'t/n.png',b[...,::-1]);print(N_.ug,N_.uc,N_.ux)
