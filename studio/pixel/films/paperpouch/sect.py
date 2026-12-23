"""cut through the sigmoid lying on its side: hollow on top, muscle with gaps, pouches hanging into the yellow fat"""
import sys;sys.path.insert(0,'/home/claude/px')
from kit import *
HERE='/home/claude/px/vid/paperpouch/'
X,Y=X_,Y_;BB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
OL=(20,3,10)
MU=hx('2a0810 541424 86283a b24450 d46a68 ec9484 f8bea8 ffe2d0');SUB=hx('5a2c1c 8a5030 b87c4c d8a670 eecb98 fbe8c6');MUS=hx('240608 4a0e14 741c20 9c3230 bc4c42 d87260 eea084');BACK=hx('0c0410 1c0a1e 321230 4c1e40 6a2e50 8a4460 a86274')
FAT=hx('3a2204 6a4408 9a6a10 c69220 e6b838 f8d860 fdee9c fffbd8');HOT=hx('28020a 5a0812 921420 c62a28 ea5238 fc8450 ffb87c ffe4b4');FH=hx('3a0808 701410 a83018 d85a20 f08a30 fcb850 fee08c fff4cc')
n1=noise(H,W,2.2,3);n2=noise(H,W,1.1,5);n3=noise(H,W,16,7);n4=noise(H,W,5,9)
FC,_,_=cells(H,W,17,14,FAT,(66,34,6),seed=4,tone=-.10+.09*n3-.14*np.clip((Y-330)/190,0,1)-.10*np.clip((60-Y)/60,0,1));FR,_,_=cells(H,W,17,14,FH,(70,10,8),seed=4,tone=-.08+.06*n3)
XH=160.;NW=8.
def geo(press,infl):
    yb=178+34*press;yt=122-30*press;r=36+7*infl+5*press*infl;cy=yb+38+r*.92;return yb,yt,r,cy
HA_=np.radians(52)                      # where the pinhole sits on the dome
def hole(press,infl):
    yb,yt,r,cy=geo(press,infl);return XH+r*1.03*np.cos(HA_),cy+r*1.0*np.sin(HA_)
def smin(a,b,k):h=np.clip(.5+.5*(b-a)/k,0,1);return b*(1-h)+a*h-k*h*(1-h)
def world(press=.15,infl=1.,tear=0.,pin=1.):
    yb,yt,r,cy=geo(press,infl);fold=5*(1-press)
    b_=yb+3*np.sin(X*.05+1)-fold*np.abs(np.sin(X*.062+.4))**8*4;t_=yt+3*np.sin(X*.045)+fold*np.abs(np.sin(X*.055+1.3))**8*4
    dt=np.maximum(Y-b_,t_-Y)
    P=[(XH,NW,r,cy,1),(46,6,21+2*press,yb+36+20,1),(268,6,24+2*press,yb+36+22,1),(232,6,17,yt-36-15,-1),(66,5,14,yt-36-12,-1)]
    d=dt.copy();gap=np.zeros((H,W),bool);dh=None
    for i,(x,nw,rr,c,s) in enumerate(P):
        yy=(Y-(yb if s>0 else yt))*s;neck=np.maximum(np.abs(X-x)-nw*(1+.15*np.sin(yy*.2+i)),np.maximum(-(yy+22),yy-(abs(c-(yb if s>0 else yt)))))
        a=np.arctan2(Y-c,X-x);b=np.hypot((X-x)/1.03,(Y-c))-rr*(1+.025*np.sin(a*3+i)+.02*np.sin(a*5+i*2));q=smin(neck,b,9)
        if i==0:dh=b;ah=a
        d=smin(d,q,6);gap|=(np.abs(X-x)<nw+9+1.5*n1*.3+3*np.clip((np.abs(yy-22)/12),0,2))&(yy>4)&(yy<44)
    dome=np.clip((Y-(cy-r*.35))/(r*.7),0,1)*np.exp(-(np.clip(np.abs(X-XH)-r*1.25,0,None)/4)**2)*(Y>yb+34)
    w=9-(6.2*infl)*dome                                    # the wall gets as thin as paper on the dome
    bulge=1.1*np.sin(X*.55+1.2*np.sin(Y*.4))+.9*n1
    g=d+bulge*.45*(1-dome*infl*.7)
    im=FC.copy();hd=np.clip(dh-w,0,None);glow=infl*np.exp(-hd/30.)*(Y>yb+22);k=BB<glow*1.25;im[k]=FR[k]
    # angry streaks
    st=infl*np.exp(-hd/36.)*(Y>yb+30);ang=np.arctan2(Y-cy,X-XH);sv=np.sin(ang*15+2.2*n3+.05*hd)+.35*n4;k=(sv>1.02)&(st>.22)&(BB<st*1.6);im[k]=(im[k]*.45+np.array([170,24,28])*.55).astype(np.uint8)
    # muscle sleeve
    m=(dt>8)&(dt<35)&~gap;v=.46+.17*np.sin((dt-8)*1.15+.6*n1)+.06*n2+.09*np.sin(X*.16+n3)-.10*np.clip((dt-22)/14,0,1);q=ramp(np.clip(v,0,.99),MUS,.8);im[m]=q[m]
    lo=(dt>=27)&m;q=ramp(np.clip(.52+.15*np.sin(X*.9+n1)+.06*n2,0,.99),MUS,.8);im[lo]=q[lo];im[m&(np.abs(dt-27)<.8)]=(60,14,18)
    e=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>0;im[e]=OL
    # little artery + vein that dive through each gap
    for i,(x,nw,rr,c,s) in enumerate(P):
        y0=yb if s>0 else yt
        for j,(o,co,hi) in enumerate(((nw+12,(170,24,32),(255,130,110)),(nw+17,(52,58,150),(140,160,240)))):
            pts=np.array([(x-o-10-4*j,y0+s*52),(x-o-3,y0+s*40),(x-o,y0+s*24),(x-o-1,y0+s*10)]);p=np.round(bez(pts,20)).astype(np.int32);cv2.polylines(im,[p],False,OL,5);cv2.polylines(im,[p],False,co,3);cv2.polylines(im,[p-[1,0]],False,hi,1)
    # lining: submucosa + mucosa
    m=(g<w)&(g>=0);v=.66+.10*n1+.08*n2;q=ramp(np.clip(v,0,.99),SUB,.8);im[m]=q[m]
    lim=np.minimum(6.,w*.68);cr=np.abs(np.sin((X+Y*.6)*.60+.5*n4));mu=(g<lim)&(g>=0);v=.80-.42*(1-cr)*np.clip(g/5,0,1)-.02*g+.05*n2;q=ramp(np.clip(v,0,.99),MU,.8);qh=ramp(np.clip(v-.10,0,.99),HOT,.8);hz=(infl*np.exp(-np.clip(dh,0,None)/14.)*(Y>yb+26))>BB;im[mu]=q[mu];im[mu&hz]=qh[mu&hz];sb=m&~mu&hz;im[sb]=ramp(np.clip(v-.02,0,.99),FH,.8)[sb]
    k=(np.abs(g-lim)<.6)&(w>5);im[k]=(im[k]*.5).astype(np.uint8);e=np.abs(g-w)<.95;im[e&~((dt>6)&(dt<33)&~gap)]=OL
    # hollow
    h=g<0;ins=np.clip(-g/26,0,1);v=.34+.14*np.sin(X*.07+.8*n3)*(dt<0)+.05*n1+.04*n2-.18*ins+.10*(1-ins);q=ramp(np.clip(v,0,.99),BACK,.85);im[h]=q[h]
    ih=h&(dh<2)&(Y>yb+20);v=.42-.30*np.clip((X-XH+Y-cy)/(2*r)*-1,-.6,.6)+.06*n1+.05*n4;q=ramp(np.clip(v,0,.99),HOT if infl>.5 else BACK,.85)
    k=ih&(BB<.35+.65*infl);im[k]=(q[k]*.72).astype(np.uint8)
    e=np.abs(g)<.9;im[e]=OL;e=(g>.9)&(g<2.0)&(BB<.7);im[e]=(255,214,196)
    # the pinhole / tear
    hx0,hy0=hole(press,infl);c_,s_=np.cos(HA_),np.sin(HA_);rad=(X-hx0)*c_+(Y-hy0)*s_;tn=-(X-hx0)*s_+(Y-hy0)*c_
    hw=(1.6+10*tear)*pin;L=w+2+36*tear;tw=hw*np.where(rad>w,np.sqrt(np.clip(1-((rad-w-10*tear)/(28*tear+1e-3))**2,0,1))*(1+.9*tear),1)+(.8*n1+1.2*n4)*tear
    if pin>0:
        k=(rad>-6)&(rad<L)&(np.abs(tn)<tw);v=.30+.05*n1;im[k]=ramp(np.clip(v,0,.99),HOT,.8)[k] if tear<.05 else ramp(np.clip(.10+.003*rad+.04*n1,0,.99),HOT,.8)[k]
        k=(rad>-1)&(rad<L+1.4)&(np.abs(np.abs(tn)-tw)<1.1);im[k]=OL
        if tear>.05:
            k=(rad>-1)&(rad<w+3)&(np.abs(tn)>=tw)&(np.abs(tn)<tw+4);im[k]=ramp(np.clip(.55+.1*n2,0,.99),HOT,.8)[k]
    return im.astype(np.uint8)
if __name__=='__main__':
    import time;T=time.time()
    if sys.argv[1]=='t':cv2.imwrite(HERE+'t/s.png',np.concatenate([world(.1,0,0,0),world(.1,.5,0,0),world(.1,1),world(.6,1),world(1,1),world(1,1,1)],1)[...,::-1]);print(time.time()-T)
    else:
        o=dict(infl=[world(.1,k,0,1. if k>.9 else 0.) for k in np.linspace(0,1,8)],press=[world(.1+.9*k,1.) for k in np.linspace(0,1,14)],tear=[world(1.,1.,k) for k in np.linspace(0,1,8)],calm=[world(p,0,0,0) for p in np.linspace(.1,1.,10)]);pickle.dump(o,open(HERE+'a/sect.pkl','wb'),4);print(time.time()-T)
