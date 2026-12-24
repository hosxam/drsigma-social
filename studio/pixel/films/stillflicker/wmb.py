"""the womb at ten weeks, cut open from the front, at any scale; and the same place on an amber scan screen. blood lies between the sac and the wall, low on the left"""
from fet10 import *
import film3 as F3
from film3 import ramp
W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W];nz=lambda s,k,ax=1.:noise(H,W,s,k,ax)
MYO=hx('28101c 46182c 6a2438 8c3646 ac4e56 c86c68 e08e80 f0b09c fad2bc feecdc');CX_=hx('38182c 5c2c44 82465c a66476 c4848e dca6a8 ecc6c0 f8e2d8 fff6f0');CHO=hx('38101c 5e1e2c 8a343c b4544c d47c62 eca680 f8cca4 fee8cc fffaf0')
FLU=hx('0c1a34 122a4c 1c3e68 2a5684 40749e 6296b8 90b8d0 c0dae6');BLD=hx('12040c 220814 360e1e 4c162a 662238 82344a a05062');OUT=hx('120c18 1c1422 281c2e 36263a 463248 584058')
def E(u,v,cx,cy,rx,ry,rot=0.):
    c,s=math.cos(rot),math.sin(rot);a,b=u-cx,v-cy;a,b=a*c+b*s,-a*s+b*c;k0=np.hypot(a/rx,b/ry);k1=np.hypot(a/rx**2,b/ry**2)+1e-9;return k0*(k0-1)/k1
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def rb(u,v,cx,cy,hx_,hy,r):q=np.abs(u-cx)-hx_+r;w=np.abs(v-cy)-hy+r;return np.hypot(np.maximum(q,0),np.maximum(w,0))+np.minimum(np.maximum(q,w),0)-r
def taper(u,v,y0,y1,r0,r1):t=np.clip((v-y0)/(y1-y0),0,1);return np.hypot(u,v-(y0+t*(y1-y0)))-(r0+(r1-r0)*t)
SAC=(9.,-52.,66.,82.);PLA=math.radians(-48)                   # the young placenta sits upper right
OS,EX=64.,188.
def place(Z=1.,c=(0.,0.),at=(150.,232.)):return (X-at[0])/Z+c[0],(Y-at[1])/Z+c[1]
def topix(p,Z,c,at):return (at[0]+(p[0]-c[0])*Z,at[1]+(p[1]-c[1])*Z)
def fields(Z=1.,c=(0.,0.),at=(150.,232.),op=0.):
    u,v=place(Z,c,at);sh=lambda a,s:np.sin(a/s)
    wob=1.6*np.sin(np.arctan2(v+52,u-9)*5+1)+1.0*np.sin(np.arctan2(v+52,u-9)*9+2);ds=E(u,v,*SAC)+wob*.5
    body=E(u,v,0,-44,120,136);neck=rb(u,v,0,116,37+3*np.sin((v-60)/40.)+op*.55,76,26);do=smin(body,neck,34)+1.2*np.sin(np.arctan2(v,u)*7)
    dc=smin(smin(ds-5,E(u,v,-32,-10,52,70,.10),10),taper(u,v,18,OS,38,2.),20)
    cw=.9+op*(1+.25*np.exp(-((v-EX)/14)**2)+.2*np.exp(-((v-OS)/14)**2))+.7*np.exp(-((v-EX)/6.)**2);can=(np.abs(u+.9*np.sin(v/9.))-cw);canal=(can<0)&(v>OS-6)&(v<EX+5)
    th=np.arctan2(v+52,u-9);da=np.abs((th-PLA+np.pi)%(2*np.pi)-np.pi);tp=3.2+16*np.exp(-(da/.68)**4)
    return dict(u=u,v=v,Z=Z,ds=ds,do=do,dc=dc,can=can,canal=canal,th=th,da=da,tp=tp,op=op,cw=cw)
def paintw(G,seed=0,bg=True):
    u,v,Z,ds,do,dc,can,canal,th,da,tp=[G[k] for k in('u','v','Z','ds','do','dc','can','canal','th','da','tp')];n1,n2,n3=nz(1.3,5),nz(5,6),nz(15,7);q=min(1.,.6+.4*Z/2)
    im=ramp(np.clip(.30+.10*nz(30,3)+.05*nz(7,4)+.22*np.exp(-(((X-70)/130)**2+((Y-90)/170)**2)),0,.99),OUT,.95).astype(float)
    wall=(do<0);inside=dc<0;mus=wall&~inside
    # muscle: bundles that run round the cavity, vessels in the outer third
    f=np.clip(dc/np.maximum(dc-do,1),0,1);thk=np.maximum(dc-do,1);an=np.arctan2(v+44,u);z=np.sqrt(np.clip(1-(1-np.clip(-do,0,26)/26)**2,0,1))*17*Z;gy,gx=np.gradient(gaussian_filter(z,1.));sha=(-gx*.55-gy*.62)/np.sqrt(1+gx*gx+gy*gy)
    fib=.10*np.sin(dc/2.6+2.4*np.sin(an*9)+n3*1.3)+.06*np.sin(dc/1.15+an*14+n2)+.045*n1;val=.47+.34*np.clip(sha,-1,1)+fib-.10*f;m=ramp(np.clip(val,0,.99),MYO,.8).astype(float)
    r=np.random.default_rng(5)
    for i in range(34):
        a=-np.pi+i*2*np.pi/34+r.uniform(-.05,.05);ra=lambda k:(0+k*math.cos(a)*100,-44+k*math.sin(a)*117)
        c0=ra(r.uniform(.98,1.06))
        if c0[1]>52:continue
        e=np.hypot((u-c0[0])/r.uniform(3.2,5),(v-c0[1])/r.uniform(2.6,3.8));k=mus&(e<1.35);m[k]=(60,12,34);k=mus&(e<1);m[k]=ramp(np.clip(.82-.5*e,0,.99),hx('5a1022 9c2a3a cc5450 f49a80') if i%2 else hx('1a2450 30468a 5878bc a0bee4'),.8)[k]
    # neck of the womb: pale firm tissue, closed folds along the passage
    nk=np.clip((v-52)/22,0,1)*wall;cr=.09*np.sin((v+np.abs(u)*.7)/2.1+n2)*np.sin((v-np.abs(u)*.7)/2.7)+.04*n1+.10*np.exp(-((np.abs(u)-G['cw']-3)/2.4)**2)-.05*np.exp(-((np.abs(u)-G['cw']-7)/2.)**2);cc=ramp(np.clip(.56+.34*np.clip(sha,-1,1)+cr,0,.99),CX_,.8);k=mus&(BB<nk);m[k]=cc[k]
    im[wall]=m[wall]
    # lining along the cavity
    li=mus&(dc<5.5);w=ramp(np.clip(.66+.13*np.sin(an*60+2*n2)+.10*np.sin(dc*1.3)+.06*n1-.04*dc,0,.99),CX_,.8);im[li]=w[li]
    # blood in the pocket: dark, still
    bl=inside&(ds>4.2);w=ramp(np.clip(.34+.10*nz(9,12)+.05*np.sin(ds/3+n3*2)+.03*n1+.20*np.exp(-((ds-7)/5)**2)*np.clip(-(u+20)/40,0,1)-.14*np.exp(-np.clip(-dc,0,30)/5),0,.99),BLD,.9);im[bl]=w[bl]
    # the sac: fronds, a bright double line, clear water
    fl=ds<=-tp;gl=np.exp(-(((u+18)/40)**2+((v+92)/46)**2));w=ramp(np.clip(.26+.46*gl+.04*np.sin(v/6+u/13+n3)-.16*np.exp(ds/9)+.02*n2,0,.99),FLU,.95);im[fl]=w[fl]
    ch=(ds>-tp)&(ds<=4.2);co=F3.cells(H,W,int(5+3.2*Z),int(5+2.8*Z),CHO,(58,16,32),4)[0];w=ramp(np.clip(.60+.16*np.sin(th*70*q+2*np.sin(ds))+.08*n1-.02*(ds+tp)+.05*n3,0,.99),CHO,.8);im[ch]=w[ch];dep=(ds+tp)/np.maximum(tp,1);br=.5+.5*np.cos(th*46+1.5*np.sin(dep*5)+n2*.5);tw=np.cos(th*118+4*np.sin(dep*9+n3)+n2);w=ramp(np.clip(.30+.30*br+.14*tw+.10*np.sin(dep*16+th*30)+.05*n1-.10*dep,0,.99),CHO,.8);k=ch&(tp>5)&(ds>-tp+2.4)&(BB<(tp-5)/4);im[k]=w[k]*.8+co[k]*.2
    s=max(.9,1.25/Z)
    for a,c_ in((ds+tp,(255,236,214)),(ds-4.2,(40,8,20)),(ds-2.4,(250,206,176))):
        k=(np.abs(a)<s*.75)&inside;im[k]=c_
    am=np.abs(E(u,v,8,-51,57,70)+1.2*np.sin(th*4));k=(am<s*.55)&(ds<-tp-2)&(BB<.55);im[k]=im[k]*.45+np.array([200,226,240])*.55
    # the passage
    cn=canal&(wall|(v>EX-4));w=ramp(np.clip(.26+.16*np.sin(v/2.2)-.24*np.clip(-can/np.maximum(G['cw'],1),0,1)+.05*n2,0,.99),hx('240814 401226 642440 8c3c58 b45c70'),.8);im[cn]=w[cn]
    e=wall&(do>-1.6*max(1,.8*Z)/Z);im[e]=(24,6,16);e=mus&(dc<1.0/Z*1.2)&(v<OS+2);im[e]=(76,22,40);e=(np.abs(can)<.9/Z)&(v>OS)&(v<EX+2)&wall;im[e]=(62,18,36)
    return np.clip(im,0,255).astype(np.uint8),dict(blood=bl,sac=ds<4.2,water=fl,wall=wall,canal=cn,neck=wall&(v>70),mus=mus)
VIEWS=dict(full=(1.,(0.,20.),(150.,250.)),pocket=(2.15,(-46.,6.),(150.,236.)),sac=(1.95,(9.,-50.),(150.,232.)),wall=(1.75,(-20.,-20.),(150.,232.)),neck=(2.0,(0.,112.),(150.,236.)))
FC=(9.,-47.)                                                  # middle of the baby in the sac
def baby(Z,c,at,k=0.,j=0.,SC=21.5):p=topix(FC,Z,c,at);return young(k,j,SC=SC*Z,ox=p[0]+1.5*Z,oy=p[1]+0*Z)
# ---------------------------------------------------------------- the amber scan
AMB=hx('040302 0e0905 1c1209 2e1d0d 443013 5e441b 7c5c26 9c7834 bc9648 d8b466 eed08e fae8bc fffbea')
AX,AY,R0,R1,AW=150.,-190.,196.,660.,.40;D_=np.hypot(X-AX,Y-AY);A_=np.arctan2(X-AX,Y-AY);FAN=(np.abs(A_)<AW)&(D_>R0)&(D_<R1);bx,by=(X-AX)/D_,(Y-AY)/D_
def speck(seed,rs=.75,ts=1.5):
    r=np.random.default_rng(seed);nr,nt=520,320;n=[gaussian_filter(r.standard_normal((nr,nt)),(rs,ts)) for _ in(0,1)];a=np.sqrt(n[0]**2+n[1]**2);a/=a.mean();return cv2.remap(a.astype(np.float32),((A_/AW*.5+.5)*(nt-1)).astype(np.float32),((D_-R0)/(R1-R0)*(nr-1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def spec(mask,s=1.3):m=gaussian_filter(mask.astype(float),s);gy,gx=np.gradient(m);n=np.hypot(gx,gy)+1e-6;return np.clip(n*s*2.6,0,1)**1.4*np.abs((gx*bx+gy*by)/n)**2.
def scan(G,F,i,S0,hb):
    """F = baby() output"""
    u,v,ds,do,dc,can,tp,th=[G[k] for k in('u','v','ds','do','dc','can','tp','th')];d=F[1];m,P=d['m'],d['P'];Z=G['Z'];x,y,z=P[...,0],P[...,1],P[...,2]
    b=.20+.07*nz(14,4)+.05*nz(5,9)+.10*np.sin(D_*.35+.8*np.sin(A_*12))*np.exp(-((D_-R0)/60)**2);wl=do<0;b=np.where(wl,.33+.05*nz(6,3)+.03*np.sin(dc/3),b);b=b+.30*np.exp(-(do/2.2)**2)*np.abs(by)
    b=np.where(wl&(dc<6)&(dc>0),.62,b);b=np.where((dc<0)&(ds>4),.085+.03*nz(6,8),b);b=np.where((ds<=4)&(ds>-tp),.74+.08*nz(3,3),b);b=np.where(ds<=-tp,.012,b);b=b+.4*np.exp(-((ds)/3.)**2)*np.abs(by)**1.5
    b=np.where(wl&(v>OS),.30+.05*nz(4,11),b);b=b+.42*np.exp(-(can/1.6)**2)*(v>OS)*(v<EX)*wl;b=np.where((v>EX+4)&(np.abs(u)<60)&~wl,.24,b)
    b=np.where((v>30)&(np.abs(u-9)<55)&(v<80)&wl,b*1.18,b)
    h_=(m==1);bd=(m>=5);cord=(m==2)|(m==4);b=np.where(cord,.30,b);b=np.where(bd,.46+.05*nz(4,6),b);b=np.where(h_,.36,b);br=((x+1.38)/.70)**2+((y+.02)/.62)**2;b=np.where(h_&(br<1),.13,b);b=np.where(h_&(((x+1.5)/.40)**2+((y+.05)/.22)**2<1),.50,b);b+=.75*spec(h_|bd,1.1)+.30*spec(cord,1.)
    ht=(((x-.10)/.20)**2+((y+.02)/.17)**2);b=np.where(bd&(ht<1.2),.10,b);b+=bd*np.exp(-(ht/.55)**1)*(.12+.95*hb)
    b=gaussian_filter(b,(.55,1.1))*np.clip(1.08-.0009*(D_-R0),.5,1.1);sp=.76*S0+.24*speck(40+i);q=np.clip(b,0,1.4)**1.12*(.30+.70*sp)+.018*sp;q=q/(q+.36)*1.15;im=ramp(np.clip(q,0,.995),AMB,.75);im[~FAN]=(4,4,6);return im.astype(np.uint8)
def rgbb(a,F):k=F[0][...,3]>0;a[k]=F[0][...,:3][k];return a
if __name__=='__main__':
    import time;t0=time.time();o={}
    if 'q' in sys.argv:
        T=[]
        for n in VIEWS:
            Z,c,at=VIEWS[n];G=fields(Z,c,at);a,M=paintw(G);F=baby(Z,c,at)
            if n!='neck':a=rgbb(a,F)
            T.append(a);print(n,time.time()-t0,F[1]['heart'],flush=True)
            if n=='full':S0=speck(7);T.append(scan(G,F,0,S0,.6))
        show(T,D+'t/w.png',k=1.1)
    else:
        for n in VIEWS:
            Z,c,at=VIEWS[n];G=fields(Z,c,at);a,M=paintw(G);o[n]=dict(im=a,M={k:np.packbits(b) for k,b in M.items()},u=G['u'].astype(np.float32),v=G['v'].astype(np.float32),view=(Z,c,at))
            if n!='neck':o[n]['fet']=[(lambda F:(F[0],F[1]['heart']))(baby(Z,c,at,k,j)) for k,j in((0,0),(.25,.3),(.5,.8),(.8,1.),(.6,.5),(.2,.1))]
            print(n,time.time()-t0,flush=True)
        Z,c,at=VIEWS['neck'];o['open']=[paintw(fields(Z,c,at,op))[0] for op in(5.,10.,15.)]
        Z,c,at=VIEWS['full'];G=fields(Z,c,at);S0=speck(7);o['scan']=[scan(G,baby(Z,c,at,*((0,0),(.25,.3))[(i//4)%2]),i,S0,.5-.5*math.cos(i*2*math.pi/8)) for i in range(8)]
        pickle.dump(o,open(AD+'womb.pkl','wb'));print(time.time()-t0)
