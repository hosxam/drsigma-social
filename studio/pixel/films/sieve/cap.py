"""the smallest vessel: a tilted capillary cut open; flat lining cells like tiles. states bake once"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
HERE='/home/claude/px/vid/sieve/';BT=np.tile(B8+.5,(66,38))[:H,:W]
TH=math.radians(15);CX,CY=150,250;co,si=math.cos(TH),math.sin(TH)
Uu=-(X_-CX)*si+(Y_-CY)*co;Ww=(X_-CX)*co+(Y_-CY)*si
def xy(u,w):return CX+w*co-u*si,CY+w*si+u*co
def vor(a,b,seed,j=.36):
    """jittered voronoi: F1,F2-F1,id,centre offset"""
    ia,ib=np.floor(a).astype(int),np.floor(b).astype(int);F=np.full((3,)+a.shape,9.);I=np.zeros(a.shape,int);DA=np.zeros(a.shape);DB=np.zeros(a.shape);r=np.random.default_rng(seed);T=r.uniform(-j,j,(64,64,2))
    for da in(-1,0,1):
        for db in(-1,0,1):
            x,y=ia+da,ib+db;t=T[x%64,y%64];ax=x+.5+t[...,0]+.5*(y%2)-.25;ay=y+.5+t[...,1];d=np.hypot(a-ax,b-ay);n=d<F[0];F[1]=np.where(n,F[0],np.minimum(F[1],d));I=np.where(n,(x%64)*64+(y%64),I);DA=np.where(n,a-ax,DA);DB=np.where(n,b-ay,DB);F[0]=np.where(n,d,F[0])
    return F[0],F[1]-F[0],I,DA,DB
N1=noise(H,W,7,1);N2=noise(H,W,2.2,2);N3=noise(H,W,16,3);N4=noise(H,W,1.,4)
ENP=hx('2a0818 4c1026 7a1e34 a83444 cc5450 e67a62 f6a27c fccaa0 ffe8cc');NUC=hx('1c0c34 32185a 4e2a86 6e44ac 9068c8 b494e0');TIS=hx('04141a 08222a 0e343a 16494c 226260 347e76 4e9a8c 78b8a4 aad6c0');GAPP=hx('1a0a06 3a1e06 6a3c08 a06a10 d09a24 f0c84a fff0a4');PLG=np.array([244,196,84.])
PER=66;OFF={-1:9.,1:-22.}
def state(g,R,sw,pf):
    """g gap 0..1, R lumen radius, sw swelling 0..1, pf plasma left 0..1"""
    aw=np.abs(Ww);T=12.;im=np.zeros((H,W,3),np.uint8);sd=np.where(Ww<0,-1,1)
    # tissue around
    k=1.;a,b=X_/38+.10*N1,Y_/38+.10*N3;f,e,i,da,db=vor(a,b,5,.30);gw=.09+.26*sw;cell=e>gw
    v=.30+.30*np.clip((e-gw)*3.2,0,1)-.24*(da+db)+.05*N2+((i*37)%7-3)*.018;im[:]=ramp(np.clip(v,0,.99),TIS,.9)
    n=(np.hypot(da*1.1,db)<.17)&cell;im[n]=ramp(np.clip(.62-.8*(da+db)*2,0,.99),NUC,.9)[n]
    s=~cell;q=np.clip(.10+.62*sw+.10*N1+.05*N2,0,.99);im[s]=ramp(q,GAPP,.9)[s];o=np.abs(e-gw)<.030;im[o]=(6,16,22)
    if sw>.25:gl=s&(e<gw*.35)&(N4>1.2);im[gl]=(255,244,190)
    # collagen fibres near the vessel
    fb=(aw>R+T)&(aw<R+T+13);v=.42+.18*np.sin(Uu*.23+aw*1.5+N1*1.6)+.07*N2-.02*(aw-R-T);im[fb&(BT<1.1-(aw-R-T)/13*.5)]=ramp(np.clip(v,0,.99),hx('16202e 28384c 40566c 62809a 90aec0 c4dae2'),.9)[fb&(BT<1.1-(aw-R-T)/13*.5)]
    # back wall, tiles seen face on
    lum=aw<R;th=np.arcsin(np.clip(Ww/R,-.999,.999));f,e,i,da,db=vor(th*74/46+.10*N1,Uu/70+.09*N3+.05*N1,11,.24);jw=.055+.30*g*np.clip(.75+.45*np.sin(i*2.4+Uu*.03),.15,1)
    li=.34+.40*np.clip(np.cos(th+.5),0,1);v=li+.17*np.clip(e*2.2,0,1)-.10-.16*(da+db*.7)+.035*N2+((i*53)%5-2)*.02;c=ramp(np.clip(v,0,.99),ENP,.9)
    nu=(np.hypot(da*1.5,db*1.35)<.18);c[nu]=ramp(np.clip(li+.05-1.1*(da+db),0,.99),NUC,.9)[nu]
    j=e<jw;c[j]=ramp(np.clip(.10+.30*g*pf+.45*g*(jw-e)/.3+.05*N1,0,.99),GAPP,.9)[j] if g>.05 else ramp(np.clip(li*.35,0,.99),ENP,.9)[j]
    ed=(e>=jw)&(e<jw+.05)&(g>.05);c[ed]=np.clip(c[ed].astype(int)+[40,34,26],0,255);ed=(np.abs(e-jw)<.018);c[ed]=(24,4,14)
    c=c*(1-.30*pf)+PLG*(.30*pf)*(.55+.6*li)[...,None] if pf>0 else c.astype(float)
    c*=(1-.55*np.clip((aw-(R-9))/9,0,1))[...,None]*(.62+.38*pf);im[lum]=np.clip(c,0,255).astype(np.uint8)[lum]
    # cut edge: the flat cells in a row
    wall=(aw>=R)&(aw<R+T);off=np.where(sd<0,OFF[-1],OFF[1]);uu=(Uu-off)/PER;ph=(uu%1);id_=np.floor(uu).astype(int);dj=np.minimum(ph,1-ph)*PER;gp=.9+6.5*g
    y=(aw-R)/T;nb=np.exp(-((ph-.5)*PER/11)**2);top=-.62*nb*T;prof=(aw-R>top*1.0)&(aw-R<T)          # nucleus bulges into the lumen
    end=np.clip((dj-gp)/7,0,1)**.5;body=prof&(dj>gp)&(np.abs(aw-R-T*.5)<T*(.18+.36*end)+T*.62*nb)
    im[wall]=ramp(np.clip(.10+.50*g+.05*N1,0,.99),GAPP,.9)[wall]
    v=.60-.26*(sd*(y-.4))*.8+.06*N2+.10*nb;im[body]=ramp(np.clip(v,0,.99),ENP[2:],.9)[body]
    bo=body&~(cv2.erode(body.astype(np.uint8),np.ones((3,3),np.uint8))>0);im[bo]=(34,6,18)
    hl=body&~bo&(cv2.erode(np.roll(body,(1,1),(0,1)).astype(np.uint8),np.ones((3,3),np.uint8))==0)&(Ww<9999);im[hl]=(255,226,196)
    nn=((ph-.5)*PER/12)**2+((aw-R-T*.36)/5.2)**2<1;im[nn&body]=ramp(np.clip(.6-.03*(ph-.5)*PER-.05*(aw-R-T*.36)*sd,0,.99),NUC,.9)[nn&body];ne=nn&~(cv2.erode(nn.astype(np.uint8),np.ones((3,3),np.uint8))>0);im[ne&body]=(22,8,36)
    bm=(aw>=R+T)&(aw<R+T+2.4);im[bm]=(150,190,206) if g<.05 else (120,150,150);im[bm&(dj<gp*.8)&(g>.05)]=(240,200,90)
    return im
ST=[(k/6,76,0.,1.) for k in range(7)]+[(1.,76-34*k/8,k/8,1-.72*k/8) for k in range(1,9)]+[(1.,80,1.,1.)]
def gaps():
    o=[]
    for s in(-1,1):
        for k in range(-5,6):
            u=OFF[s]+k*PER
            if abs(u)<300:o.append((u,s))
    return o
if __name__=='__main__':
    d=[(state(*s),s) for s in ST];pickle.dump(d,open(HERE+'a/cap.pkl','wb'))
    cv2.imwrite(HERE+'t/cap.png',np.concatenate([d[i][0] for i in(0,3,6,10,14)],1)[...,::-1])
