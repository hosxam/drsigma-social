"""live face of our nineteen year old, two sizes"""
from gm import *
import facea as FA
FA.PAL['Q']=dict(SK=hx('26100e 482018 6c3824 925234 b26e46 cc8c5e e0ac7e f0c8a0 fadfc0 fff0de'),LIP=hx('32101a 5c2830 86444a a65e5c c07c72 d89c8a ecbcaa'),IR=hx('140806 2c1610 482616 683a1e 8c5428 b07a40 d4a868'),BR=hx('040306 0a0710 140f1a 241c2c 40364a'))
class Man(FA.Man):
    def __init__(s,d):
        s.who='Q';s.p=FA.PAL['Q'];s.im,s.m,vw=d['im'].copy(),d['m'],d['view'];s.s=vw['s'];s.h,s.w=s.m.shape;s.c=vw['c'];y,x=np.mgrid[0:s.h,0:s.w];s.X=((x+.5-s.w/2)/s.s+s.c[0])*1000;s.Y=(s.c[1]-(y+.5-s.h/2)/s.s)*1000;s.C={};s.xx,s.yy=x.astype(np.float32),y.astype(np.float32);s.e=1/s.s*1000
MA,MB=[Man(d) for d in pk('face')]
def eyel(t,o,b=True):return .03 if b and ((t+.9)%2.9)<.12 else o
def man(im,Mn,t,x=150,y=280,dy=0.,dx=0.,chin=0.,sweat=0.,flush=0.,extra=None,lit=None,**k):
    """chin: head tips toward the chest (squash of the head part), extra=(im,m) pasted on top with the same frame"""
    f=Mn.face(**k);m=Mn.m;f=f.copy()
    if flush>0:
        g=flush*(np.exp(-(((np.abs(Mn.X)-40)/17)**2+((Mn.Y-770)/17)**2))+.6*np.exp(-((Mn.X/40)**2+((Mn.Y-850)/20)**2)));kk=m&(g>bay(*m.shape)*.9+.45)&(Mn.Y>690);f[kk]=np.clip(f[kk]*np.array([1.04,.74,.72])+np.array([12,0,0]),0,255).astype(np.uint8)
    ov=extra
    if chin:   # nod: the head moves down over the neck, collar stays
        yy=Mn.yy;c_=int((Mn.c[1]-.668)*Mn.s+Mn.h/2);sh=chin*np.clip((c_-yy)/40.,0,1);f2=cv2.remap(f,Mn.xx,(yy-sh).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE);m2=cv2.remap(m.astype(np.uint8),Mn.xx,(yy-sh).astype(np.float32),0)>0;f,m=f2,m2
    if sweat>0:
        r=np.random.default_rng(5);ys,xs=np.nonzero(Mn.m&(Mn.Y>745)&(Mn.Y<862)&(np.abs(Mn.X)<66)&((np.abs(Mn.X)>52)|(Mn.Y>832)))
        for j in range(15):
            q=r.integers(len(ys));p=(t*r.uniform(.2,.42)+r.uniform())%1;X,Y=int(xs[q]),int(ys[q]+chin+16*max(0,p-.5));cv2.circle(f,(X,Y),2,(120,66,50),-1);cv2.circle(f,(X,Y),1,(206,236,252),-1);f[Y-1,X]=(255,255,255)
    if lit is not None:f=np.clip(f*np.asarray(lit),0,255).astype(np.uint8)
    h,w=m.shape;X0,Y0=int(x-w/2+dx),int(y-h/2+dy);mm=np.zeros(im.shape[:2],bool);z=np.zeros_like(im);a,b=max(0,X0),max(0,Y0);x1,y1=min(im.shape[1],X0+w),min(im.shape[0],Y0+h);s_=(slice(b-Y0,y1-Y0),slice(a-X0,x1-X0));mm[b:y1,a:x1]=m[s_];z[b:y1,a:x1]=f[s_]
    if y1<im.shape[0]:mm[y1:]=mm[y1-1];z[y1:]=z[y1-1]
    sd=np.roll(np.roll(mm,14,1),9,0);sd[:,:14]=False;im[sd&~mm]=(im[sd&~mm]*.55).astype(np.uint8);e=cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0;im[e]=(14,8,22);im[mm]=z[mm]
    return lambda X,Y:(X0+(X/1000-Mn.c[0])*Mn.s+w/2,Y0+h/2-(Y/1000-Mn.c[1])*Mn.s)
