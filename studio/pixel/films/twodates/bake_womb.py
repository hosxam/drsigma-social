"""the womb at eleven weeks: colour cut-away, and the same place seen by ultrasound"""
import sys;sys.path.insert(0,'/home/claude/px/vid/twodates')
from r3 import *
import film3 as F3
ramp=F3.ramp;W,H=300,520;Y,X=np.mgrid[0:H,0:W].astype(float);CX,CY=150.,250.
CORD=hx('3a1a2c 603048 8c5068 b47888 d4a0a4 ecc4bc f8e0d4 fff4ea');PLC=hx('24040e 460a1c 6c142a 942438 b83c48 d46060 ea8c80 f8baa6 ffe0d0');MYO=hx('260812 441020 681c30 8c3040 ac4a52 c86c6a de9284 f0b8a2 fcdcc8')
th=np.arctan2((Y-CY)*1.25,X-CX);_n=noise(H,W,16,5)
RS=np.sqrt(((X-CX)/131)**2+((Y-CY)/104)**2)+.014*np.sin(th*3+1)+.010*np.sin(th*7)+.006*_n
AM=np.sqrt(((X-CX+2)/120)**2+((Y-CY-6)/84)**2)+.012*np.sin(th*4+2)
ang=np.degrees(np.arctan2(Y-CY,X-CX));q_=np.clip(np.abs(ang+84)/52,0,1.2);TH=.40*np.sqrt(np.clip(1-q_**3,0,1));PL=(RS<1.04)&(RS>1.04-TH*.62)&(q_<1)
def womb():
    im=ramp(np.clip(.28+.10*noise(H,W,6,3,2)+.05*_n,0,.99),hx('0c0616 180c26 28163a 3a2450 543a6a'),.9)
    r=RS;g=np.exp(-(((X-95)/90)**2+((Y-190)/80)**2));fl=ramp(np.clip(.24+.40*g+.05*np.sin(Y/9+X/23+_n)-.18*np.clip((r-.6)/.4,0,1),0,.99),hx('16102e 2a1a48 442a62 643e78 8a5a8c b4829e dab2b4'),.9);k=r<1;im[k]=fl[k]
    wl=(r>=1)&(r<1.62);u=(r-1)/.62;v=.50+.16*np.sin(u*40+2.0*np.sin(th*7)+_n*1.2)+.09*noise(H,W,1.4,8,4)-.30*np.abs(u-.35)-.16*((X-150)/150*.6+(Y-CY)/200*.8);z=ramp(np.clip(v,0,.99),MYO,.8);im[wl]=z[wl]
    k=wl&(u<.20);z=ramp(np.clip(.62+.12*np.sin(th*44+3*np.sin(u*20))+.08*noise(H,W,1.2,2)-.8*u,0,.99),PLC,.8);im[k]=z[k]
    for i in range(26):                                    # vessels in the wall
        a=i*2*math.pi/26+.1;c=(CX+math.cos(a)*131*1.36,CY+math.sin(a)*104*1.36);e=np.hypot((X-c[0])/6,(Y-c[1])/4.2);im[e<1.35]=(52,6,22);k=e<1;im[k]=ramp(np.clip(.7-.4*e,0,.99),hx('5a0818 a01c2c d8443c ff9070') if i%2 else hx('141a4c 2c3e8c 5474c4 a0bcec'),.8)[k]
    for a,b,c in((.996,1.012,(250,206,190)),(1.012,1.03,(70,14,30)),(1.61,1.635,(18,4,12)),(1.635,1.66,(140,84,110))):im[(r>=a)&(r<b)]=c
    co=F3.cells(H,W,12,12,PLC,(40,6,18),4)[0];im[PL]=co[PL];d=(1.04-r)/np.maximum(TH*.62,1e-3);k=PL&(d>.80);im[k]=ramp(np.clip(.62+.2*_n-.1*(X-100)/100,0,.99),CORD,.8)[k];im[PL&(d<.08)]=(82,12,28);dd=cv2.distanceTransform(PL.astype(np.uint8),cv2.DIST_L2,3);im[PL&(dd<1.6)]=(26,4,14)
    I=np.array([174.,163.]);
    for i in range(6):
        e=I+np.array([(i-2.5)*24,2-7*math.cos((i-2.5)*.6)]);p=bez([I,(I+e)/2+[0,-1],e],12).astype(np.int32);col=((196,52,60),(80,106,200))[i%2];cv2.polylines(im,[p],False,col,1)
    k=(np.abs(AM-1)<.010)&~PL&(r<.985);im[k]=(im[k]*.35+np.array([236,206,226])*.65).astype(np.uint8);k=(np.abs(AM-1.016)<.008)&~PL&(r<.985)&(np.tile(B8+.5,(66,38))[:H,:W]<.4);im[k]=(im[k]*.6+np.array([190,150,190])*.4).astype(np.uint8)
    return im
# ---------------------------------------------------------------- ultrasound engine
G=hx('020305 0a0d11 151a20 232a31 353e46 4c565e 69747b 8a949a adb5b8 d0d5d5 eff1ef ffffff')
AX,AY,R0,R1,AW=150.,-150.,206.,612.,.36   # curved probe on top
D_=np.hypot(X-AX,Y-AY);A_=np.arctan2(X-AX,Y-AY);FAN=(np.abs(A_)<AW)&(D_>R0)&(D_<R1)
bx,by=(X-AX)/D_,(Y-AY)/D_
def speck(seed,rs=.75,ts=1.5):
    """complex speckle in probe coordinates, coarser with depth"""
    r=np.random.default_rng(seed);nr,nt=520,320;n=[gaussian_filter(r.standard_normal((nr,nt)),(rs,ts)) for _ in(0,1)];a=np.sqrt(n[0]**2+n[1]**2);a/=a.mean()
    return cv2.remap(a.astype(np.float32),((A_/AW*.5+.5)*(nt-1)).astype(np.float32),((D_-R0)/(R1-R0)*(nr-1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def spec(mask,s=1.3):
    """bright echo where a surface faces the beam"""
    m=gaussian_filter(mask.astype(float),s);gy,gx=np.gradient(m);n=np.hypot(gx,gy)+1e-6;return np.clip(n*s*2.6,0,1)**1.4*np.abs((gx*bx+gy*by)/n)**3.2
NEAR=.50+.20*np.sin((D_-R0)*.42+.9*np.sin(A_*14))*np.exp(-((D_-R0)/44)**2)+.05*noise(H,W,3,5)
def layers(b):                                             # skin, fat and muscle: bands that follow the curved probe
    k=np.clip((262+0*X-D_)/22,0,1);b=b*(1-k)+NEAR*k;return b+.45*np.exp(-((D_-R0-3)/3.)**2)+.30*np.exp(-((D_-R0-47-2*np.sin(A_*20))/1.6)**2)
def finish(b,i,S0,seed):
    b=gaussian_filter(b,(.55,1.15))*np.clip(1.06-.00095*(D_-R0),.45,1.1)*(1-.20*np.exp(-((A_-.27)/.03)**2))*(1-.16*np.exp(-((A_+.31)/.02)**2));sp=.62*S0+.38*speck(seed+i);v=np.clip(b,0,1.4)**1.12*(.26+.74*sp)+.022*sp;v=v/(v+.36)*1.17;im=ramp(np.clip(v,0,.995),G,.75);im[~FAN]=(2,3,5);return im
def scan_y(d,i,S0,hb):
    m,P=d['m'],d['P'];x,y,z=P[...,0],P[...,1],P[...,2];X_=(X-150)/44;Y_=-(Y-262)/44
    b=layers(.27+.09*noise(H,W,14,4)+.05*noise(H,W,5,9))
    pl=PL;b=np.where(pl,.50+.07*noise(H,W,4,3),b);fl=(RS<1)&~pl;b=np.where(fl,.015+.03*np.exp(-((RS-1)/.05)**2),b)
    b+=.55*np.exp(-((RS-1.02)/.020)**2)*(~pl)*np.abs(by*np.sin(th)*1.+bx*np.cos(th)*.5)**1.2
    b=np.where((RS>1.02)&(Y>CY),b*(1.25-.0012*(Y-CY)),b)                   # brighter behind fluid
    b+=.34*np.exp(-((AM-1)/.011)**2)*fl*np.abs(by*np.sin(th))**1.5
    cord=(m==2)|(m==4);b=np.where(cord,.34,b);b+=.45*spec(cord,1.)
    limb=(m==6)|(m==7);b=np.where(limb,.36,b)
    # the body in the middle slice
    hd=(((X_+1.28)*math.cos(.10)-(Y_-.02)*math.sin(.10)*-1)/.95)**2+((Y_-.02)/.86)**2;H_=(m==1);body=(m==5)|(limb&(X_<1.5)&(Y_<.42))
    b=np.where(H_,.34,b);b=np.where(body,.38+.05*noise(H,W,5,6),b)
    br=((X_+1.38)/.70)**2+((Y_+.02)/.62)**2;b=np.where(H_&(br<1),.13,b);b=np.where(H_&(((X_+1.52)/.42)**2+((Y_+.06)/.24)**2<1),.60,b);b=np.where(H_&(np.abs(Y_+.06-.02*np.sin(X_*7))<.018)&(br<.9),.72,b);b=np.where(H_&(((X_+.98)/.14)**2+((Y_+.22)/.15)**2<1),.05,b)
    sk=np.exp(-((br-1.10)/.075)**2)*H_;fac=np.abs((X_+1.38)*bx*1.0+(-(Y_+.02))*by)/np.hypot(X_+1.38,Y_+.02);b+=sk*(.03+1.25*fac**2.4)
    for x0,x1,y0,y1 in((-1.02,-.86,.72,.88),(-.80,-.62,.70,.76),(-.72,-.50,.60,.64)):           # nose bone, upper and lower jaw
        t_=np.clip((X_-x0)/(x1-x0),0,1);b+=.95*np.exp(-((Y_-lp(y0,y1,t_))/.022)**2)*(X_>x0)*(X_<x1)
    sy=-.36-.05*np.cos((X_+.5)*1.1)+.10*np.clip(X_-1.2,0,1)+.24*np.clip(-.35-X_,0,1);on=(X_>-.78)&(X_<1.62)&(body|H_)       # spine: two rows of dots along the back
    dots=.45+.55*(np.sin(X_*34)>-.1);b+=on*dots*(.62*np.exp(-((Y_-sy)/.022)**2)+.42*np.exp(-((Y_-sy-.10)/.020)**2))
    ht=((X_-.02)/(.20*(1-.10*hb)))**2+((Y_-.04)/(.17*(1-.16*hb)))**2;b=np.where(body&(ht<1),.10,b);b+=body*.45*np.exp(-((ht-1.1)/.16)**2);b=np.where(body&(np.abs(X_-.02-.3*(Y_-.04))<.018)&(ht<1),.6,b)
    b=np.where(body&(((X_-.62)/.13)**2+((Y_+.02)/.075)**2<1),.03,b);b=np.where(body&(((X_-1.34)/.085)**2+((Y_+.05)/.07)**2<1),.03,b);b=np.where(body&(X_>.24)&(X_<.52)&(Y_>-.2),b+.07,b)
    al=(m>0);b+=1.05*spec(al&~cord,1.2)*(.75+.35*noise(H,W,9,21))
    for x0,x1,y0,y1 in((1.45,1.86,.06,.56),(1.98,2.36,.50,.10),(-.08,.20,.18,.56),(.20,-.18,.66,1.0)):                          # long bones
        p=np.array([x0,y0]);q=np.array([x1,y1]);v=q-p;t_=np.clip(((X_-x0)*v[0]+(Y_-y0)*v[1])/(v@v),0,1);dd=np.hypot(X_-x0-t_*v[0],Y_-y0-t_*v[1]);b+=.42*np.exp(-(dd/.030)**2)*al*np.abs(v[0]/np.hypot(*v))
    sh=np.zeros((H,W));a0,a1=np.arctan2(CX-1.95*44-AX,262-AY),np.arctan2(CX-.75*44-AX,262-AY);b*=1-.34*np.clip((A_-a0)/.05,0,1)*np.clip((a1-A_)/.05,0,1)*np.clip((Y-296)/12,0,1)                 # faint shadow behind the skull
    rv=.10*np.exp(-((Y-168-.0*X)/5)**2)*fl;b+=rv
    return finish(b,i,S0,100)
lp=lambda a,b,k:a+(b-a)*k
def scan_head(sz,i,S0):
    """late scan: the head cut across, seen from above. sz = size of the head only"""
    cx,cy=150.,262.;a,b0=92*sz,70*sz;x=(X-cx);y=(Y-cy);c,s=math.cos(-.10),math.sin(-.10);u,w=(x*c-y*s),(x*s+y*c);e=np.sqrt((u/a)**2+(w/b0)**2);t=np.arctan2(w/b0,u/a)
    b=layers(.27+.09*noise(H,W,14,14)+.05*noise(H,W,5,19));rr=np.sqrt(((X-150)/142)**2+((Y-262)/124)**2)+.022*noise(H,W,20,8);b=np.where(rr<1,.02,b);b+=.5*np.exp(-((rr-1)/.02)**2)*np.clip(np.abs(Y-262)/124,0,1)
    b=np.where(e<1.09,.42,b);b=np.where(e<.93,.20+.05*noise(H,W,6,5),b);sk=np.exp(-((e-1.0)/.045)**2);fac=np.abs(np.sin(t))**1.6*1.2+.16;b+=1.1*sk*fac
    I=e<.88;b+=I*.75*np.exp(-(w/1.5)**2)*((np.abs(u)>.24*a)|(np.abs(u)<.04*a));b+=.5*np.exp(-((np.abs(w)-4.5*sz)/1.)**2)*(np.abs(u+.36*a)<9*sz);b=np.where((np.abs(w)<3.2*sz)&(np.abs(u+.36*a)<8*sz),.06,b)      # midline, the small box in front
    for g in(-1,1):
        q=((u+.02*a)/(16*sz))**2+((w-g*10*sz)/(8.5*sz))**2;b=np.where(I&(q<1),.13,b)                                             # thalami
        q=((u-.46*a)/(27*sz))**2+((w-g*(.34*b0))/(9*sz))**2;b=np.where(I&(q<1),.05,b);b=np.where(I&(((u-.50*a)/(17*sz))**2+((w-g*.34*b0)/(6.2*sz))**2<1),.62,b);b+=I*.4*np.exp(-((q-1.05)/.14)**2)
        for k in range(6):
            f=.70+.05*math.sin(k*2);p=(math.cos(-1.9+k*.62)*a*f,g*abs(math.sin(-1.9+k*.62))*b0*f);d=np.hypot(u-p[0],w-p[1]);b+=I*.13*np.exp(-((d-7*sz)/1.8)**2)*(w*g>4)*(p[0]*x>-1e9)
    b*=1-.30*np.exp(-((np.abs(A_)-np.arctan(a*.93/(262-AY)))/.018)**2)*np.clip((Y-262)/20,0,1);return finish(b,i,S0,200)
if __name__=='__main__':
    F=pickle.load(open(AD+'fet.pkl','rb'));S0=speck(7);w=womb()
    if 'test' in sys.argv:
        a=w.copy();f=F['big'][0][0];k=f[...,3]>0;a[k]=f[...,:3][k];show([a,scan_y(F['big'][0][1],0,S0,0)],D+'tmp/w1.png',k=2.4);show([scan_head(z,i,S0) for i,z in enumerate((.72,.9,1.1))],D+'tmp/w2.png',k=1.6)
    else:
        us=[scan_y(F['big'][i][1],i,S0,.5-.5*math.cos(i*2*math.pi*3/8)) for i in range(8)];hd=[[scan_head(z,3*j+i,S0) for i in range(3)] for j,z in enumerate((.72,.81,.90,1.0,1.1))]
        pickle.dump(dict(womb=w,us=us,hd=hd),open(AD+'womb.pkl','wb'))
