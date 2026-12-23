"""empty womb on ultrasound (6 speckle frames), the womb wall with fibres and a vessel"""
import sys;sys.path.insert(0,'/home/claude/px/vid/headcount')
from kit import *
from scipy.ndimage import gaussian_filter,map_coordinates
AD='/home/claude/px/vid/headcount/a/';HT='/home/claude/px/vid/headcount/t/';W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float)
def scan():
    """sagittal view: pear lying across the screen, thin bright lining, nothing in it"""
    ax,ay=150,20;R=np.hypot(X-ax,Y-ay);A=np.arctan2(X-ax,Y-ay);sec=(np.abs(A)<.80)&(R>52)&(R<452)
    t=np.radians(-14);cx,cy=146,238;u=(X-cx)*math.cos(t)+(Y-cy)*math.sin(t);v=-(X-cx)*math.sin(t)+(Y-cy)*math.cos(t)
    _u=np.linspace(-118,118,473);_h=gaussian_filter(np.interp(_u,[-118,-104,-94,-60,-20,20,50,80,100,110,118],[-30,8,34,53,52,38,29,28,20,4,-30]),14);half=np.interp(u,_u,_h);bod=np.abs(v)<half;cap=np.abs(np.abs(v)-half)*(np.abs(u)<112);cap=np.where(np.abs(u)<112,cap,99)
    mid=3*np.sin(u/30);lin=(np.abs(v-mid)<np.interp(u,[-74,-60,0,40,84],[0,4.2,3.4,2.2,1.0]))&(u>-74)&(u<88)
    e=.30+.10*noise(H,W,26,4);e=np.where(R<100,.46,e);lay=.10*np.sin(R/5.+noise(H,W,20,8))*(R<150);e=e+lay;e=np.where(bod,.27+.05*noise(H,W,7,6),e);e=np.where(cap<3.2,np.clip(.74-.10*cap+.12*noise(H,W,9,12),.3,1),e);hal=bod&(np.abs(v-mid)<11)&(u>-80)&(u<90);e=np.where(hal,.13,e);e=np.where(lin,.98,e)
    bl=((u-34)/66)**2+((v+88)/30)**2<1;e=np.where(bl,.03,e);bw=((u-60)/60)**2+((v-92)/26)**2<1;e=np.where(bw,.42+.2*noise(H,W,9,3),e)
    e=e*np.interp(R,[50,120,300,452],[1.1,1.,.95,.62]);O=[]
    for i in range(6):
        r=np.random.default_rng(40+i);g=[gaussian_filter(r.standard_normal((460,340)),(1.0,1.5)) for _ in(0,1)];b=np.random.default_rng(7);h=[gaussian_filter(b.standard_normal((460,340)),(1.0,1.5)) for _ in(0,1)];q=np.hypot(h[0]+.35*g[0],h[1]+.35*g[1]);q/=q.mean();sp=map_coordinates(q,[np.clip(R,0,459),np.clip((A+.85)/1.7*339,0,339)],order=1)
        z=np.clip(e*(.30+.70*sp),0,1)**.88;im=ramp(np.clip(z,0,.99),hx('04060a 0c1418 1a262a 2c3c3e 465a58 667c76 8ea298 b8c8ba dce6d6 fbfff2'),.7);im[~sec]=(4,6,8);k=np.abs(R-52)<1;im[k&(np.abs(A)<.8)]=(120,150,140);O.append(im)
    pickle.dump(dict(im=O,sec=sec,R=R.astype(np.float32),A=A.astype(np.float32),womb=(cx,cy)),open(AD+'scan.pkl','wb'));return O[0]
TOP,V0,V1=96,322,404
def flow(x,y):return .42*np.sin(x/64.+y/120.)+.30*np.sin(y/47.+1.2)-.05
def wall():
    n1=noise(H,W,1.2,3,1.6);n2=noise(H,W,7,5);n3=noise(H,W,22,9);top=TOP+7*np.sin(X/31.+.6)+4*np.sin(X/13.)+26*np.exp(-((X-88)/15.)**2)
    im=ramp(np.clip(.30+.08*n2+.03*n1,0,.99),hx('2e0c18 4a1624 6a2432 8a3640 a84c50'),.8)
    r=np.random.default_rng(5);C_=[hx('5a1c2a 8a343e b8564e d87e66 efa888 fccfb2 ffeedc'),hx('4c1828 7a2e3c a84c4a cc705c e69a7c f8c4a4 ffe8d2'),hx('62202c 963c42 c26054 e08a6e f4b294 fed8bc fff2e2')]
    P=[]
    for gy in np.arange(130,H+20,7.6):
        off=r.uniform(0,50)
        for gx in np.arange(-60,W+60,43):P.append((gx+off+r.uniform(-5,5),gy+r.uniform(-2.4,2.4)))
    r.shuffle(P)
    for i,(x,y) in enumerate(P):                            # spindle muscle cells
        L=r.uniform(25,33);w=r.uniform(4.6,6.0);n=17;q=[(x,y)];
        for sg in(1,-1):
            a,b=x,y;p=[]
            for j in range(n//2):f=flow(a,b);a+=sg*L/(n//2)*math.cos(f);b+=sg*L/(n//2)*math.sin(f);p.append((a,b))
            q=q+p if sg>0 else p[::-1]+q
        q=np.array(q);T=np.gradient(q,axis=0);T/=np.linalg.norm(T,axis=1,keepdims=True);N=np.stack([-T[:,1],T[:,0]],1);u=np.linspace(-1,1,len(q));h=w*(1-u*u)**.75;pal=C_[r.integers(3)];tn=r.integers(-1,1) if r.random()<.35 else 0
        for s0,s1,ci in((-1.22,1.22,None),(-1,1,2),(-1,.45,3),(-.95,-.10,4),(-.82,-.45,5)):
            poly=np.concatenate([q+N*(h*s0)[:,None],(q+N*(h*s1)[:,None])[::-1]]);cv2.fillPoly(im,[np.round(poly*8).astype(np.int32)],(44,10,24) if ci is None else tuple(int(c) for c in pal[max(0,ci+tn)]),shift=3)
        if r.random()<.72:
            a=math.degrees(flow(x,y));c=(int(x),int(y));cv2.ellipse(im,c,(7,2),a,0,360,(52,16,66),-1);cv2.ellipse(im,(c[0],c[1]),(5,1),a,0,360,(120,60,130),-1)
    k=(n1>1.9);im[k]=np.clip(im[k].astype(int)+26,0,255)
    # soft lining on top of the muscle
    dl=Y-top;LT=30+3*np.sin(X/17.);k=(dl>=0)&(dl<LT);v=.62-.010*dl+.07*n2+.05*n1+.06*np.sin(X/2.4+n2*1.4+dl*.10);im[k]=ramp(np.clip(v,0,.99),hx('4c1430 7c2844 a84458 cc6870 e8928c f8bcae ffe0d2'),.8)[k]
    for i in range(130):
        x=r.uniform(0,W);y=np.interp(x,X[0],top[0])+r.uniform(7,27);cv2.ellipse(im,(int(x),int(y)),(3,2),r.uniform(-40,40),0,360,(86,26,84),-1);im[int(y),int(x)]=(170,96,160)
    im[(np.abs(dl-LT)<1.2)]=(74,18,40);im[np.abs(dl)<1.6]=(255,232,214);im[np.abs(dl-2.8)<1]=(226,130,130)
    k=dl<-1.5;b=ramp(np.clip(.22+.10*n3+.05*n2+.22*np.exp(dl/22.),0,.99),hx('14060e 240a18 3a1024 561a32 7a2c42'),.9);im[k]=b[k]
    # vessel
    wob=5*np.sin(X/44.)+2.5*np.sin(X/19.+2);a=V0+wob;b=V1+wob*.7;lum=(Y>a)&(Y<b);d=np.where(Y<(a+b)/2,a-Y,Y-b)
    k=(d>-1)&(d<19);v=.50+.16*np.sin(d*1.15+n2)-.012*d+.05*n1+np.where(Y<a,.0,.12);im[k]=ramp(np.clip(v,0,.99),hx('42101e 6c1c28 9c3036 c44c46 e2745c f6a482 ffd2b2'),.8)[k]
    im[np.abs(d-19)<1.1]=(50,10,24);im[(d>0)&(d<4.5)]=(248,176,170);im[np.abs(d-4.8)<.8]=(120,26,44);im[np.abs(d)<.9]=(255,236,220)
    for x0 in range(-4,W,23):
        for yy,s in((a,-1),(b,1)):xx=int(cl(x0+r.uniform(-3,3),0,W-1));cv2.ellipse(im,(xx,int(yy[0,xx]+s*2.4)),(6,2),0,0,360,(92,34,104),-1);cv2.ellipse(im,(xx,int(yy[0,xx]+s*2.4)),(4,1),0,0,360,(166,92,166),-1)
    w=ramp(np.clip(.34+.10*n2+.16*np.sin(np.clip((Y-a)/(b-a),0,1)*np.pi)+.05*n1,0,.99),hx('28040c 420814 62101c 861c26 a42c30'),.9);k=lum&(np.abs(d)>.9);im[k]=w[k]
    pickle.dump(dict(im=im,lum=k,top=top[0].astype(np.float32),a=a[0],b=b[0]),open(AD+'wall.pkl','wb'));return im
if __name__=='__main__':
    q=np.concatenate([scan(),wall()],1);cv2.imwrite(HT+'paint.png',cv2.resize(q[...,::-1],None,fx=2.2,fy=2.2,interpolation=0))
