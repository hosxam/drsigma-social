"""the same womb seen by ultrasound: her head end on the left, the neck of the womb on the right"""
from womb import *
import time
G=hx('020305 0a0d11 151a20 232a31 353e46 4c565e 69747b 8a949a adb5b8 d0d5d5 eff1ef ffffff')
AX,AY,R0,R1,AW=150.,-150.,206.,612.,.36
D_=np.hypot(X-AX,Y-AY);A_=np.arctan2(X-AX,Y-AY);FAN=(np.abs(A_)<AW)&(D_>R0)&(D_<R1);bx,by=(X-AX)/D_,(Y-AY)/D_
def speck(seed,rs=.75,ts=1.5):
    r=np.random.default_rng(seed);nr,nt=520,320;n=[gaussian_filter(r.standard_normal((nr,nt)),(rs,ts)) for _ in(0,1)];a=np.sqrt(n[0]**2+n[1]**2);a/=a.mean()
    return cv2.remap(a.astype(np.float32),((A_/AW*.5+.5)*(nt-1)).astype(np.float32),((D_-R0)/(R1-R0)*(nr-1)).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def spec(mask,s=1.3):m=gaussian_filter(mask.astype(float),s);gy,gx=np.gradient(m);n=np.hypot(gx,gy)+1e-6;return np.clip(n*s*2.6,0,1)**1.4*np.abs((gx*bx+gy*by)/n)**2.2
OS=(196.,282.);ZS=1.30;TH=math.radians(17)
def scan(n=6,lift=.55):
    w=womb(ZS,(150,300),st=1.,lift=lift);rx,ry=X-OS[0],Y-OS[1];e1=(math.cos(TH),math.sin(TH));e2=(-math.sin(TH),math.cos(TH));v=rx*e1[0]+ry*e1[1];u=rx*e2[0]+ry*e2[1];c,s=math.cos(TILT),math.sin(TILT)
    mx=(150+u*c-v*s).astype(np.float32);my=(300+u*s+v*c).astype(np.float32);R=lambda a,b=0.:cv2.remap(np.asarray(a,np.float32),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=b)
    ins=R(w['ins'])>.5;pl=R(w['plm'])>.5;sol=R(w['solid'])>.5;can=R(w['can'])>.5;nk=R(w['neck'])>.5;gap=R(w['gap'])>.5;off=(mx<0)|(my<0)|(mx>=W)|(my>=H)
    b=.27+.08*noise(H,W,14,4)+.05*noise(H,W,5,9);k=np.clip((252-D_)/22,0,1);b=b*(1-k)+k*(.50+.20*np.sin((D_-R0)*.42+.9*np.sin(A_*14))*np.exp(-((D_-R0)/44)**2)+.05*noise(H,W,3,5));b+=.45*np.exp(-((D_-R0-3)/3.)**2)+.30*np.exp(-((D_-R0-40-2*np.sin(A_*20))/1.6)**2)
    b=np.where(sol,.30+.06*noise(H,W,3,7),b);b=np.where(nk,.38+.06*noise(H,W,4,8),b);b=np.where(can,.12,b);b=np.where(ins|((my<0)&(mx>0)&(mx<W)&(D_>255)&(X<130)),.02,b);b=np.where(pl,.56+.07*noise(H,W,4,3)-.10*np.exp(-((noise(H,W,9,12)-1.3)/.3)**2),b);b=np.where(gap&~pl,.08,b)
    b+=.60*spec(ins)+.45*spec(pl,1.)+.35*spec(sol|ins,1.4)
    # her bladder, black, in front of the lower part
    bl=((X-218)/42.)**2+((Y-168-.18*(X-218))/19.)**2+.10*np.sin(X/9.)<1;b=np.where(bl,.02,b);b+=.5*spec(bl)
    # the baby's head: skull ring, midline, shadow under it
    hx_,hy=96.,252.;a=math.radians(12);q=(X-hx_)*math.cos(a)+(Y-hy)*math.sin(a);p=-(X-hx_)*math.sin(a)+(Y-hy)*math.cos(a);r=np.sqrt((q/62)**2+(p/47)**2);hd=(r<1.03)&~pl;b=np.where(hd,.13+.03*noise(H,W,4,5),b);f=np.abs(q/62**2*bx+p/47**2*by)/(np.hypot(q/62**2,p/47**2)+1e-9);b+=np.exp(-((r-.98)/.045)**2)*(~pl)*(.10+1.1*f**2);b+=.45*np.exp(-(p/1.3)**2)*(np.abs(q)<44)
    S0=speck(1);o=[]
    for i in range(n):
        z=gaussian_filter(b,(.55,1.1))*np.clip(1.06-.0009*(D_-R0),.45,1.1);sp=.62*S0+.38*speck(20+i);vv=np.clip(z,0,1.4)**1.12*(.26+.74*sp)+.022*sp;vv=vv/(vv+.36)*1.17;im=ramp(np.clip(vv,0,.995),G,.75);im[~FAN]=(4,8,14);o.append(im.astype(np.uint8))
    e=pl&~(cv2.erode(pl.astype(np.uint8),np.ones((3,3)))>0);return dict(fr=o,pl=pl&FAN,edge=e&FAN,os=OS,neck=(OS[0]+66*e1[0],OS[1]+66*e1[1]),e1=e1)
if __name__=='__main__':
    t=time.time();O=scan();pickle.dump(O,open(AD+'scan.pkl','wb'));a=O['fr'][0].copy();b=a.copy();b[O['pl']&(BB<.4)]=(200,60,70);b[O['edge']]=(255,200,90);print(time.time()-t);show([a,b],D+'tmp/s.png',k=1.8)
