from r3 import *
import film3 as F3
from film3 import ramp,cells,polyd,M
W,H=300,520
Y,X=np.mgrid[0:H,0:W].astype(float);BB=np.tile(B8+.5,(66,38))[:H,:W]
MOM=hx('04121c 08202c 0e3240 164858 206272 34808c 5aa4a8 94cccc');BABY=hx('16040c 280812 3e0e1a 581824 742630 92383e b0524e d07c6c')
CY_=hx('0c0a2a 1a1648 2e2468 48388c 6650ac 8a70c8 b098de d4c4f0 f4ecff');NU=hx('0a0420 1a0a3c 301460 4a2286 6a38a8 9058c8 ba88e4 e4c8fa')
SYN=hx('1e0818 3e1430 62244a 883a64 ac567e cc7c98 e6a8b4 f8d4d2 fff0ea');END=hx('4a0e26 74203c a23a50 cc6064 ea9084 fcc4ac ffe8d8')
def plasma(pal,seed,lift=0.):return ramp(np.clip(.34+lift+.09*noise(H,W,20,seed,2.2)+.05*noise(H,W,5,seed+1,3)-.10*(Y/H-.5),0,.99),pal,1.)
# ---------------- vessel of the mother
def wall(ybase,sd,seed,im):
    """endothelium; sd=+1 lumen is above the wall"""
    yb=ybase+5*np.sin(X/47+seed)+2*np.sin(X/19+seed*2);d=(Y-yb)*sd
    C=46;u=(X+seed*13+6*np.sin(Y/9))%C;s=np.minimum(u,C-u);bul=5*np.exp(-((u-C/2)/10)**2);e0=-bul+np.clip(1-s/6,0,1)**2*4;k=(d>e0)&(d<13);v=.86-.055*(d-e0)-.10*(u-C/2)/C+.03*noise(H,W,1,seed);im[(d>e0-1.6)&(d<14)]=(26,4,18);z=ramp(np.clip(v,0,.99),END,.7);k&=s>.9;im[k]=z[k]
    nu=((u-C/2)/9)**2+((d-3.5)/3.6)**2;q=k&(nu<1);z=ramp(np.clip(.62-.09*d*1-.03*(u-C/2),0,.99),NU,.6);im[q]=z[q];q=k&(nu>=1)&(nu<1.35);im[q]=(70,14,44)
    k=d>=14;t=.40+.14*np.sin(d*.62+1.8*np.sin(X/24+seed)+noise(H,W,7,seed)*.9)+.10*noise(H,W,1.5,seed+3,4)-.0032*d;z=ramp(np.clip(t,0,.99),hx('16060f 2e0e1c 4c1828 6e2836 923e46 b45c58 d2867a'),.8);im[k]=z[k]
    g=(s<1.6)&(d>e0)&(d<13);im[g]=(58,10,30)
def momvessel():
    im=plasma(MOM,3,.03);wall(66,-1,1,im);wall(410,1,2,im);return im
# ---------------- the border: mother's blood above, baby's capillary below
YT=lambda x:196+7*np.sin(x/41+.8)+3*np.sin(x/17)
YB=lambda x:286+5*np.sin(x/52+2)+2*np.sin(x/21)
def border():
    im=plasma(MOM,3,.05);b=plasma(BABY,9,.02);yt,yb=YT(X),YB(X);im[Y>yb-4]=b[Y>yb-4]
    u=(Y-yt)/(yb-yt)*90        # 0..90 depth in the barrier
    k=(u>=0)&(u<=50);v=.50+.26*np.clip(1-u/12,0,1)-.004*u+.06*noise(H,W,1.6,5)+.05*noise(H,W,5,6)-.10*(X-150)/150;z=ramp(np.clip(v,0,.99),SYN,.8);im[k]=z[k]
    r=np.random.default_rng(3)
    for i in range(7):         # nuclei of the outer layer
        x=18+i*44+r.uniform(-5,5);y=float(YT(x))+29+r.uniform(-4,4);M.blob(im,x,y,13,8.5,NU,(30,8,36),seed=i,rot=r.uniform(-.3,.3))
        M.blob(im,x+3,y+1,3,2.4,hx('2a1060 5a2c9c 9058c8'),(24,8,50))
    for i in range(60):        # little vesicles
        x,y=r.uniform(0,300),r.uniform(6,44);yy=float(YT(x))+y;
        if im[int(yy),int(min(x,299)),2]<150:cv2.circle(im,(int(x),int(yy)),int(r.integers(1,3)),(246,196,196),1)
    k=(u>50)&(u<=53);im[k]=(248,206,190);k=(u>53)&(u<55);im[k]=(50,8,32)
    k=(u>=55)&(u<=74);v=.42+.14*np.sin(u*.9+2*np.sin(X/21)+noise(H,W,6,3))+.12*noise(H,W,1.4,4,4);z=ramp(np.clip(v,0,.99),hx('2c0c22 4c1a34 702e48 96485e ba6c78 daa09c f0ccc0'),.8);im[k]=z[k]
    for i in range(6):x=30+i*50+r.uniform(-9,9);M.blob(im,x,float(YT(x))+64,12,3.6,NU,(40,10,30),rot=r.uniform(-.2,.2))
    C=52;w=(X+14)%C;s=np.minimum(w,C-w);dn=(Y-(yt+(yb-yt)*74/90));bu=5*np.exp(-((w-C/2)/11)**2);k=(dn>=0)&(dn<12+bu-np.clip(1-s/6,0,1)**2*4);im[(dn>=-1)&(dn<14+bu)&(s>.0)&(dn<13+bu-np.clip(1-s/6,0,1)**2*4)]=(30,4,18);z=ramp(np.clip(.80-.05*dn-.1*(w-C/2)/C+.03*noise(H,W,1,2),0,.99),END,.7);k&=s>.9;im[k]=z[k]
    nu=((w-C/2)/9)**2+((dn-8)/3.8)**2;q=k&(nu<1);z=ramp(np.clip(.8-.08*dn-.02*(w-C/2),0,.99),NU,.6);im[q]=z[q]
    # brush border: microvilli
    for x in range(-2,303,5):
        y=float(YT(x));h=9+3*math.sin(x*1.7)+1.5*math.sin(x*.4);x2=x+1.6*math.sin(x*.9);
        cv2.line(im,(int(x),int(y+2)),(int(x2),int(y-h)),(36,8,30),5)
        cv2.line(im,(int(x),int(y+2)),(int(x2),int(y-h)),(214,124,146),3);cv2.line(im,(int(x)-1,int(y+1)),(int(x2)-1,int(y-h)),(255,214,214),1)
    # lower wall of the baby's capillary
    wall(452,1,5,im);return im
def tear(im,back,g):
    """open a ragged gap of half width g (px) at x=150 through the barrier"""
    if g<=0:return im.copy()
    j=noise(H,1,4,8)[:,0]*3.0+noise(H,1,1.2,9)[:,0]*1.0;c=150+j[:,None]+.10*(Y-240);d=X-c;yt,yb=YT(X),YB(X);t=np.clip((Y-yt)/(yb-yt),0,1);hw=g*(.72+.55*np.abs(t-.5)*2);sgn=np.sign(d);src=X-sgn*hw*np.exp(-np.maximum(np.abs(d)-hw,0)/38)
    o=im.copy();band=(Y>yt-15)&(Y<yb+6);xs=np.clip(np.round(src).astype(int),0,W-1);q=im[Y.astype(int),xs];o[band]=q[band]
    hole=band&(np.abs(d)<hw);mix=np.where((BB<t)[...,None],plasma(BABY,9,.06),plasma(MOM,3,.05));o[hole]=mix[hole]
    e=band&(np.abs(d)>=hw)&(np.abs(d)<hw+2.2);o[e]=(52,4,20);e=band&(np.abs(d)>=hw+2.2)&(np.abs(d)<hw+4.5)&(BB<.7)&(Y>yt);o[e]=(255,176,160);return o
# ---------------- white cells
def white(R,seed=0,ph=0.):
    s=S();s.ell((0,0,0),(1,1,.9),1,0);r=np.random.default_rng(seed)
    for i in range(46):
        a=i*2.39996;z=1-2*(i+.5)/46
        if z<-.35:continue
        q=math.sqrt(1-z*z);k=.93+.05*math.sin(ph+i);s.ell((q*math.cos(a)*k,q*math.sin(a)*k,z*.86*k),(.19,.19,.17),1,0,.13)
    n=int(2*R*1.24)|1;o=s.render(n,n,0,0,R,4,.35);x,y=o['P'][...,0],o['P'][...,1]
    im,m=shade(o,{1:(CY_,.22,1.12)},ol=(10,4,30),dz=.8,edge=.25,tint=.02*noise(n,n,1.5,4));dd=((x-.10)/.60)**2+((y+.06)/.54)**2;bb=np.tile(B8+.5,(n//8+1,n//8+1))[:n,:n];nn=noise(n,n,max(2,R/16),6)
    z=ramp(np.clip(.52+.11*nn-.24*(x-.1)+.28*(y+.05)-.18*dd,0,.99),NU,.8);k=m&(dd<1)&(bb<.86);im[k]=z[k];k=m&(dd>=.93)&(dd<1.08);im[k]=(22,8,60);return rgba(im,m)
def memory(R=128):
    """big cell, opened so we see the room inside"""
    n=2*R+31;c=n//2;yy,xx=np.mgrid[0:n,0:n]-float(c);th=np.arctan2(yy,xx);r=np.hypot(xx,yy);rim=R*(1+.022*np.sin(11*th+.5)+.018*np.sin(17*th+2)+.012*np.sin(29*th));d=r/rim;im=np.zeros((n,n,4),np.uint8);bb=np.tile(B8+.5,(n//8+1,n//8+1))[:n,:n]
    nz=np.sqrt(np.clip(1-d*d,0,1));lg=-(xx*.5+yy*.78)/R
    v=.30+.10*lg+.10*nz+.05*noise(n,n,2.2,3)+.04*noise(n,n,9,5);z=ramp(np.clip(v,0,.99),CY_,.9);a=d<1;im[a,:3]=z[a];im[a,3]=255
    k=(d>.90)&a;v=.62+.30*lg-3.5*np.abs(d-.95)+.05*noise(n,n,1.5,8);z=ramp(np.clip(v,0,.99),CY_,.8);im[k,:3]=z[k];k=(d>.885)&(d<.90);im[k,:3]=(20,12,60);k=(d>=1)&(d<1.016);im[k]=(10,4,30,255)
    J=im[...,:3].copy();q=np.random.default_rng(5)
    for i in range(26):        # folded sheets, mitochondria
        an=q.uniform(0,6.28);rr=q.uniform(.55,.80)*R;x,y=c+rr*math.cos(an),c+rr*math.sin(an)
        if i%3:M.blob(J,x,y,9,4.6,hx('4a1428 8a2c3c c85a50 f09c78 ffdcb4'),(24,8,40),seed=i,rot=q.uniform(-1.5,1.5),fn=lambda U,V,v:v-.25*(np.sin(U*9)>.4))
        else:p=bez([(x-14,y),(x-4,y-9),(x+4,y+9),(x+14,y)],9);cv2.polylines(J,[p.astype(np.int32)],False,(18,10,56),4);cv2.polylines(J,[p.astype(np.int32)],False,(150,128,220),2)
    e=np.hypot((xx)/(R*.63),(yy-4)/(R*.60));k=e<1;v=.40+.26*lg+.12*np.sqrt(np.clip(1-e*e,0,1))+.085*noise(n,n,4.5,6)+.05*noise(n,n,1.6,7)-.20*np.clip((e-.86)/.14,0,1);z=ramp(np.clip(v,0,.99),NU,.8);J[k]=z[k];k=(e>=.955)&(e<.985)&(bb<.8);J[k]=(176,140,232);k=(e>=1)&(e<1.03);J[k]=(12,4,40);im[a,:3]=J[a];return im
def frame_(kind,cells_):
    """picture frame 70x82; kind 'his' or 'empty'"""
    w,h=71,83;yy,xx=np.mgrid[0:h,0:w].astype(float);im=np.zeros((h,w,4),np.uint8);im[...,3]=255;G=hx('3c1c02 6e3c04 a86808 dc9a18 fcc83c ffe686 fffadc')
    d=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy));tl=(np.minimum(xx,yy)<np.minimum(w-1-xx,h-1-yy));v=.45+.22*np.sin(d*1.05+.3)+np.where(tl,.18,-.12)+.07*np.sin((xx+yy)*.9)*(d>3)*(d<7);z=ramp(np.clip(v,0,.99),G,.5);im[...,:3]=z;im[d<1,:3]=(28,10,4);im[(d>=10)&(d<11),:3]=(28,10,4);k=d>=11
    g=np.hypot((xx-w/2)/30,(yy-h/2)/38);z=ramp(np.clip(.62-.34*g+.04*noise(h,w,2,3)+(0 if kind=='his' else -.10),0,.99),hx('0a2030 124052 1e6474 3a8e96 74bcb8 b8e4d8'),.9);im[k,:3]=z[k]
    if kind=='his':
        s=cells_['hisf'];a=s.shape[0];y0,x0=h//2-a//2+1,w//2-a//2;sub=im[max(0,y0):y0+a,max(0,x0):x0+a];s=s[max(0,-y0):,max(0,-x0):][:sub.shape[0],:sub.shape[1]];q=(s[...,3]>0)&(d[max(0,y0):y0+a,max(0,x0):x0+a]>=11);sub[q]=s[q]
    else:
        cv2.line(im,(24,30),(46,52),(18,52,64,255),1);
    return im
if __name__=='__main__':
    C=pickle.load(open(AD+'cells.pkl','rb'));OUT={}
    OUT['ves']=momvessel();b=border();OUT['bor']=[tear(b,None,g) for g in(0,3,6,10,14,19,24)]
    OUT['wb']=[white(46,1,i*1.05) for i in range(6)];OUT['ws']=[white(24,1,i*1.05) for i in range(6)];OUT['mem']=memory();OUT['fr']=frame_('his',C);OUT['fr0']=frame_('empty',C)
    # top view of the cot
    v=.66+.022*noise(H,W,12,3)+.02*np.sin(X/2.0)*np.sin(Y/2.0)+.03*np.sin(X/16+Y/34+noise(H,W,26,4)*.7)-.20*np.hypot((X-120)/190,(Y-180)/330);im=ramp(np.clip(v,0,.99),hx('16282e 24424a 3a626a 58868a 80a8a6 aecac2 d6e6da f2f6ea'),.9)
    r=np.random.default_rng(2)
    for j in range(12):
        for i in range(7):
            x,y=i*50+25*(j%2)+4,j*46+10
            for a,b in((0,0),(1,0),(-1,0),(0,1),(0,-1),(2,0),(-2,0),(0,2),(0,-2)):
                if 0<=x+a<W and 0<=y+b<H:im[y+b,x+a]=(242,204,110) if (i+j)%2 else (250,250,240)
    for x0 in(0,276):
        k=(X>=x0)&(X<x0+24);u=(X-x0)/24;z=ramp(np.clip(.42+.34*np.sin(u*3.0+.5)-.3*u+.05*np.sin(X*1.4+2.2*np.sin(Y/41)+.6*np.sin(Y/13))+.02*noise(H,W,2,7,.3),0,.99),hx('2a120a 4e2814 7a4522 a86a38 cf9658 ecc48c fce8c0'),.8);im[k]=z[k];im[:,x0+(23 if x0==0 else 0)]=(24,10,8)
        k=(X>=24)&(X<34)&(BB<.5) if x0==0 else (X>200)&(X<0);im[k]=(im[k]*.6).astype(np.uint8)
    OUT['cot']=im
    # skin, fat, muscle for the injection
    y0=214+4*np.sin(X/45);d=Y-y0;im=ramp(np.clip(.30+.08*noise(H,W,24,5)+.25*np.exp(-((X-110)**2+(Y-90)**2)/16000),0,.99),hx('0c1826 142a3c 1e4054 2e5c70 4a8090 80aeb4'),.9)
    dw=9+4*np.sin(X/5.5);k=(d>=0)&(d<dw+1);im[k]=ramp(np.clip(.80-.045*d+.05*noise(H,W,1.2,1),0,.99),hx('6a2a20 a4543a d08658 eeac82 fcd4ac fff0d8'),.7)[k]
    dw=9+4*np.sin(X/5.5)+0*d;k=(d>=dw)&(d<40);im[k]=ramp(np.clip(.52+.16*np.sin(d*.8+1.5*np.sin(X/13))+.10*noise(H,W,1.5,2,3),0,.99),hx('5a1a24 8a3038 b8505060'[:20]+' d87870 f0a894 fcd0bc'),.8)[k];k=(d>=dw)&(d<dw+1.6);im[k]=(96,26,34)
    f=cells(H,W,19,17,hx('6a3c0c a06a1a cc9a34 eec662 fae49c fff6d4'),(92,46,12),6)[0];k=(d>=40)&(d<92);im[k]=f[k];k=(d>=39.5)&(d<41.5);im[k]=(70,20,24)
    m=(d>=92);b=(d-92+3*np.sin(X/33))/15;fr=b%1;v=.62-.5*np.abs(fr-.38)+.10*np.sin(X*1.15+np.floor(b)*2)+.05*noise(H,W,1.4,8);z=ramp(np.clip(v,0,.99),hx('2a0610 540e1c 84202c b03c40 d4645a ee9880 fccab0'),.7);im[m]=z[m];k=m&(fr>.93);im[k]=(44,6,18);k=(d>=91)&(d<94);im[k]=(240,214,200)
    OUT['inj']=im
    pickle.dump(OUT,open(AD+'bg.pkl','wb'));show([OUT['cot'],OUT['inj']],k=2);show([OUT['mem'],OUT['wb'][0],OUT['ws'][0],OUT['fr'],OUT['fr0']],'/tmp/rh2.png',k=2)
