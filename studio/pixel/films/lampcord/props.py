import sys;sys.path.insert(0,'/home/claude/px/vid/stucktraveller')
from pr3 import *
import film3 as F3
ramp=F3.ramp;AD='/home/claude/px/vid/lampcord/a/';W_,H_=300,520
yy,xx=np.mgrid[0:H_,0:W_].astype(float);BB=np.tile(B8+.5,(66,38))[:H_,:W_]
CER=hx('3a3a50 5c607c 868ea6 b0b8c8 d4dade ecf0ee fcfcf6 ffffff ffffff');BLU=hx('08123a 102464 1c3e94 2c60c0 4c8ce0 8cc0f8 dcf0ff');CRU=hx('2c1206 542408 82400e b0641c d68c34 efb45c fcd890 fff0c4');CRM=hx('8a5420 b07a34 d2a24e eac474 f8de9c fff0c4 fffbe6');BUT=hx('a87410 d8a01c f6c832 ffe468 fff4a8 fffce0 ffffff');STL=hx('10161e 283440 485a68 708694 9cb0bc c6d4dc eaf2f6 ffffff');WD=hx('2a120c 4a2216 6e3822 94542e b87642 d89c62 f0c48c')
def crop(a,p=2):
    k=a[...,3]>0;y,x=np.nonzero(k);return a[max(0,y.min()-p):y.max()+p+1,max(0,x.min()-p):x.max()+p+1].copy()
TL=rotm(38,0,0)
def plate():
    s=S();s.at(TL);s.ell((0,0,0),(2.5,.30,2.5),1,0);s.ell((0,.42,0),(2.15,.36,2.15),1,0,.1,1);o=s.render(260,170,0,0,46,5,.4);P=o['P']@TL;r=np.hypot(P[...,0],P[...,2]);m=o['m'].copy();a=np.arctan2(P[...,2],P[...,0]);m[(o['m']==1)&(((r>2.18)&(r<2.32))|((r>1.86)&(r<2.10)&(np.abs(np.sin(a*9))>.72)))]=2;o['m']=m
    return crop(rgba(*shade(o,{1:(CER,.35,1.02),2:(BLU,.4,1.05)},dz=.6,edge=.3,ol=(24,20,40))))
def toast(b=1.):
    """a slice, lying tilted to us, with butter spread b over it"""
    s=S();Q=TL@rotm(0,16,0);s.at(Q);s.box((0,0,.1),(1.30,.22,1.05),.20,1,0);s.ell((-.62,0,-1.0),(.80,.21,.55),1,0,.2);s.ell((.62,0,-1.0),(.80,.21,.55),1,0,.2);o=s.render(200,150,0,0,46,5,.4);P=o['P']@Q;m=o['m'].copy();n=noise(150,200,1.4,3);n2=noise(150,200,5,4);top=(o['m']==1)&(P[...,1]>.14);x,z=P[...,0],P[...,2]
    inn=top&(np.maximum(np.abs(x)/1.14,np.abs(z+.22)/1.20)<1)&(np.hypot(np.abs(x)-.62,(z+1.0)*1.3)<9);m[inn]=2;bu=inn&(x+.25*n2*.5+.18*np.sin(z*5)<lp(-1.3,.55,b))&(np.abs(z+.2)<.95+.08*n2);m[bu]=3;o['m']=m;t=.05*n*(m==2)+.05*n2*(m==2)+.09*np.sin(x*9+2*np.sin(z*4))*(m==3)
    return crop(rgba(*shade(o,{1:(CRU,.1,.95),2:(CRM,.05,.95),3:(BUT,.55,1.0)},dz=.8,edge=.3,ol=(40,16,8),tint=t)))
lp=lambda a,b,k:a+(b-a)*k
def knife():
    s=S();s.box((1.55,0,0),(1.55,.24,.05),.05,1,0);s.ell((3.0,.02,0),(.42,.25,.05),1,0,.05);s.cone((-.0,0,0),(-2.1,0,0),.17,.24,2,0);s.box((-.02,0,0),(.12,.24,.16),.06,3,0);o=s.render(240,60,.4,0,38,3,.3);P=o['P'];bt=(o['m']==1)&(P[...,0]>1.6)&(P[...,1]<.02+.08*np.sin(P[...,0]*6));m=o['m'].copy();m[bt]=4;o['m']=m
    return rgba(*shade(o,{1:(STL,.7,1.1),2:(hx('0c1a3a 163262 24508e 3c74ba 6ca2dc b0d4f6 f0faff'),.5,1.),3:(hx('46260c 744412 a46a1e cc9630 eac45a fae69a'),.5,1.),4:(BUT,.4,1.05)},dz=.6,edge=.2,ol=(20,18,34)))
def mug():
    s=S();s.at(rotm(20,0,0));s.cone((0,-.9,0),(0,.8,0),.72,.86,1,0,.05);s.cone((0,.4,0),(0,1.2,0),.76,.78,2,0,0,1);
    for i in range(10):a,b=[(1.35+.52*math.cos(q),-.02+.55*math.sin(q),0) for q in((i/10*3.6-1.8),((i+1)/10*3.6-1.8))];s.cone((a[0]-.45,a[1],0),(b[0]-.45,b[1],0),.13,.13,1,1)
    s.cone((0,.3,0),(0,.42,0),.75,.77,3,2);o=s.render(120,120,.3,0,38,4,.4);P=o['P']@rotm(20,0,0);m=o['m'].copy();y=P[...,1];a=np.arctan2(P[...,0],P[...,2]);m[(m==1)&(np.abs(y+.1)<.30)&(np.abs(np.sin(a*4+y*6))>.6)&(P[...,0]<.84)]=4;o['m']=m
    return crop(rgba(*shade(o,{1:(CER,.5,1.),2:(CER,.1,.8),3:(hx('3a1604 6a2c0c 9c4a16 c46a24 e0924a'),.6,1.),4:(hx('5a1410 942418 c8402a ec6e48 fcae84'),.4,1.)},dz=.6,edge=.25,ol=(24,20,40))))
def dish():
    s=S();s.at(TL);s.box((0,0,0),(1.7,.16,1.0),.14,1,0);s.box((0,.42,0),(1.05,.36,.52),.08,2,1);o=s.render(190,110,0,.1,46,4,.4);return crop(rgba(*shade(o,{1:(CER,.4,1.),2:(BUT,.35,.98)},dz=.6,edge=.25,ol=(24,20,40))))
def tap():
    s=S();s.cone((0,-1.2,0),(0,1.6,0),.24,.20,1,0);p=[(0+1.0-1.0*math.cos(a),1.6+1.0*math.sin(a),0) for a in np.linspace(0,math.pi,12)];s.chain(p,[.19]*12,1,0,.05);s.cone((2.0,1.6,0),(2.0,1.15,0),.19,.24,1,0,.05);s.cone((0,-.5,0),(-.9,-.1,.2),.13,.10,1,0,.05);s.ell((-1.0,-.05,.2),(.2,.2,.2),2,0);s.cone((0,-1.2,0),(0,-1.4,0),.42,.46,1,0,.05);o=s.render(170,210,.7,.6,40,3,.4);return crop(rgba(*shade(o,{1:(hx('1e0e06 46260c 744412 a46a1e cc9630 eac45a fae69a fffbe0'),.7,1.05),2:(CER,.5,1.)},dz=.6,edge=.2)))
def phone():
    RP=hx('2c0408 5c0a14 921822 c42c30 e85444 ff8a6c ffc4a8 fff0e4');a=S();a.at(rotm(24,0,0));a.box((0,0,0),(1.75,1.25,.45),.25,1,0);a.box((0,1.05,.35),(1.75,.36,.3),.16,1,0,.2)
    for j in range(4):
        for i in range(3):a.box((-.55+.55*i,.45-.38*j,.45),(.20,.13,.10),.05,2,1)
    b=a.render(200,170,0,0,44,4,.4);s=S();s.chain([(-1.5,-.1,0),(-.8,.32,0),(.8,.32,0),(1.5,-.1,0)],[.30,.26,.26,.30],1,0,.2);s.cone((-1.5,-.05,0),(-1.6,-.45,0),.42,.50,1,0,.12);s.cone((1.5,-.05,0),(1.6,-.45,0),.42,.50,1,0,.12);h=s.render(210,90,0,-.05,44,3,.4)
    return crop(rgba(*shade(b,{1:(RP,.6,1.),2:(CER,.3,1.)},dz=.6,edge=.15))),crop(rgba(*shade(h,{1:(RP,.8,1.05)},dz=.6,edge=.2)))
# ------------------------------------------------------------------ the kitchen: patterned tiles, morning sun
def tilewall(sc=26):
    u=(xx%sc)/sc-.5;v=(yy%sc)/sc-.5;r=np.hypot(u,v);a=np.arctan2(v,u);st=r<.24+.10*np.cos(a*8);ring=(np.abs(r-.40)<.045);cor=np.hypot(np.abs(u)-.5,np.abs(v)-.5);n=noise(H_,W_,1.6,3);n2=noise(H_,W_,26,5)
    li=.74+.05*n2+.03*n-.10*(u+v);im=ramp(np.clip(li,0,.99),hx('6c7894 94a2b8 bccad4 dce6e6 f4f6ee fffef6'),.8);k=ramp(np.clip(li-.12,0,.99),BLU,.8);y=ramp(np.clip(li-.05,0,.99),hx('8a4a10 c07a1c e8a834 fccc60 ffe89c'),.8);q=(st&(r>.10))|ring|((cor<.22)&(cor>.11));im[q]=k[q];q=(cor<=.11)|(r<=.10);im[q]=y[q];g=(xx%sc<1)|(yy%sc<1);im[g]=(118,128,150);return im
def kitchen():
    n=noise(H_,W_,2.4,3);n2=noise(H_,W_,30,5);sun=.26*np.exp(-((xx-70)**2/9000+(yy-120)**2/20000));im=ramp(np.clip(.52+.08*n2+.03*n+sun,0,.99),hx('7a4a2c a8703a d29a50 ecc074 fadc9c fff0c4 fffae4'),.9);T=tilewall();k=yy>196;im[k]=T[k];im[192:197]=(40,70,130);im[192:193]=(150,190,236)
    # window with the garden outside
    x0,x1,y0,y1=24,122,52,184;im[y0-8:y1+10,x0-8:x1+8]=(236,240,236);im[y0-9:y0-8,x0-8:x1+8]=(120,70,40);im[y0-8:y1+10,x1+7:x1+9]=(120,70,40);im[y1+6:y1+12,x0-12:x1+12]=(250,250,244);im[y1+12:y1+14,x0-12:x1+12]=(120,70,40);w=(xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1);d=np.hypot(xx-60,yy-84);sk=ramp(np.clip(.98-.0040*d+.05*n2,0,.99),hx('5cb4dc 8cd0e8 bce6ec e8f6e0 fff4bc fffce8'),.9);im[w]=sk[w];im[w&(d<15)]=(255,255,236)
    h=150+7*np.sin(xx/11)+4*np.sin(xx/4.3);k=w&(yy>h);g=ramp(np.clip(.5+.16*n+.12*noise(H_,W_,4,9),0,.99),hx('1c4a2a 2e6e34 4c9440 7cb856 b8dc80 eaf6b8'),.9);im[k]=g[k];im[y0:y1,71:75]=(244,246,240);im[116:120,x0:x1]=(244,246,240)
    for a,b,s in((x0-8,x0+22,1),(x1-22,x1+8,-1)):
        q=(xx-a)/(b-a);e=(yy<y1+2)&(yy>y0-10)&(((xx>=a)&(xx<b-6*np.sin(yy/40))) if s>0 else ((xx<b)&(xx>=a+6*np.sin(yy/40))));ch=((xx//5+yy//5)%2==0);v=.62+.22*np.sin(xx/2.6)+.03*n;c1=ramp(np.clip(v,0,.99),hx('7a1a1c b03030 dc5444 f08a70 fcc0a4'),.8);c2=ramp(np.clip(v+.1,0,.99),hx('b0a090 d6c8b4 f0e6d4 fffaf0'),.8);im[e]=np.where(ch[...,None],c1,c2)[e]
    # shelf with jars
    im[150:157,196:300]=(150,92,48);im[150:152,196:300]=(222,160,96);im[157:159,196:300]=(80,40,22)
    for x,ww,hh,c,l in((206,20,34,'5a2410 984420 cc6c34 f0a060 ffd8a0',1),(232,16,26,'2c4a1a 4c7a28 80a840 b8d070 eaf2b4',0),(254,22,40,'5a3a0c 9a6a18 d29e34 f2cc6a fff0b4',1),(282,16,28,'4a1414 842424 bc4238 e47c60 fcc4a0',0)):
        y=150-hh;q=ramp(np.clip(.78-.55*np.abs((xx-x-ww*.32)/ww)+.03*n,0,.99),hx(c),.8);R=(xx>=x)&(xx<x+ww)&(yy>=y)&(yy<150);im[R]=q[R];cv2.rectangle(im,(x-1,y-1),(x+ww,150),(50,26,24),1);im[y-6:y,x+1:x+ww-1]=(196,204,212);im[y-6:y-4,x+1:x+ww-1]=(250,252,255);im[y+3:hh+y-6,x+3:x+5]=(255,255,250);
        
        if l:im[y+13:y+25,x+4:x+ww-4]=(250,244,226);im[y+18:y+20,x+7:x+ww-7]=(120,100,90)
    # sun beams on the wall
    b=((xx*.55-yy*.35+30)%64<26)&(xx>130)&(yy>170)&(yy<370)&(BB<.35);im[b]=np.clip(im[b]*1.0+np.array([46,34,6]),0,255).astype(np.uint8);return im
def counter(im):
    k=yy>356;n=noise(H_,W_,1.6,8);v=.66+.05*n-.10*np.abs(((xx-20)%92)-46)/46;q=ramp(np.clip(v,0,.99),hx('123a4a 1c5a6a 2e7e8c 52a4aa 86c8c4 c4ece0'),.8);im[k]=q[k]
    for x in range(20,300,92):im[372:,x:x+2]=(12,40,54);im[380:510,x+8:x+9]=(24,76,90);im[386:392,x+40:x+58]=(214,164,74)
    im[338:358]=ramp(np.clip(.72+.08*noise(H_,W_,5,4)+.05*n,0,.99),hx('8a8478 b4aea0 d4d0c2 ece8dc fffdf4'),.9)[338:358];im[336:338]=(255,255,250);im[358:362]=(60,60,64);return im
def table():
    """table top seen from a little above, with a checked runner"""
    im=np.zeros((H_,W_,4),np.uint8);k=yy>=386;d=np.maximum(yy-386,0);p=1+d/150.;X=(xx-150)/p;n=noise(H_,W_,1.4,6,6.);n2=noise(H_,W_,20,2);v=.58+.07*n+.06*np.sin(X*.9+n2)+.05*n2+.0010*d+.16*np.exp(-((xx-90)**2/9000+(yy-420)**2/2400));im[...,:3]=ramp(np.clip(v,0,.99),WD,.9);im[...,3]=k*255
    pl=k&(np.abs((X+400)%44)<1);im[pl,:3]=(74,34,20);Yp=150*np.log(p)*1.6;ch=((X+500)//11).astype(int)%2+((Yp)//11).astype(int)%2;run=k&(np.abs(X)<92)&(d>6);vv=.70+.05*n2+.04*noise(H_,W_,1.2,9);c1=ramp(np.clip(vv,0,.99),hx('a8a08c d2ccb8 f0ecdc fffdf4 ffffff'),.8);c2=ramp(np.clip(vv-.08,0,.99),hx('20509c 3a76c4 6aa4e4 a8d0f8'),.8);c3=ramp(np.clip(vv-.05,0,.99),hx('103070 1c4a98 2e68be 5890dc'),.8)
    q=np.where((ch==0)[...,None],c1,np.where((ch==1)[...,None],c2,c3));im[run,:3]=q[run];e=k&(np.abs(np.abs(X)-92)<1.6)&(d>6);im[e,:3]=(20,40,86);im[386:389,:,:3]=(250,210,150);im[384:386]=(50,22,16,255);return im
def corridor():
    n=noise(H_,W_,2.4,3);n2=noise(H_,W_,30,5);im=ramp(np.clip(.60+.08*n2+.03*n+.2*np.exp(-((xx-150)**2/12000+(yy-160)**2/16000)),0,.99),hx('5a6a5c 86987c b0c09c d2dcba ecf0d8 fcfcf0'),.9);k=yy>300;q=ramp(np.clip(.5+.06*n2+.03*n,0,.99),hx('2a4a3c 3e6a54 5a8c70 84b094 b4d4b8'),.9);im[k]=q[k];im[296:302]=(238,236,214);im[302:304]=(40,60,50)
    im[60:150,196:286]=(60,70,66);im[62:148,198:284]=(250,250,240);im[66:80,202:280]=(206,50,50)
    for i in range(5):im[90+i*11:93+i*11,206:206+[66,50,60,44,56][i]]=(168,176,170)
    t=yy>392;v=.60+.05*noise(H_,W_,1.4,6,6.)-.0008*(yy-392);q=ramp(np.clip(v,0,.99),hx('4a4238 7a6c58 a8967a ccbc9c e8dcc0 faf4e0'),.8);im[t]=q[t];im[390:393]=(50,44,38);im[393:396]=(255,250,232);return im
def scan(seed):
    """ultrasound: a big ovary with a black cyst, hanging under its twisted stalk"""
    r=np.random.default_rng(seed);sp=gaussian_filter(r.standard_normal((H_,W_)),(.7,1.3));sp/=sp.std();cx,cy=150,64;d=np.hypot(xx-cx,yy-cy);a=np.arctan2(xx-cx,yy-cy);fan=(np.abs(a)<.80)&(d>30)&(d<352);n=noise(H_,W_,14,4);b=.27+.09*n-.0003*(d-150);n5=noise(H_,W_,5,7)
    e=((xx-150)/92)**2+((yy-272)/78)**2+.03*n5;b=np.where(e<1,.36+.03*n5,b);b=np.where((e>=1)&(e<1.10),.70,b)
    c=((xx-164)/54)**2+((yy-286)/48)**2;b=np.where(c<1,.045,b);b=np.where((c>=1)&(c<1.12),.74,b);b=np.where((np.abs(xx-164)<40)&(yy>334)&(yy<400),b+.16,b)
    for x,y,q in((86,262,8),(98,232,7),(84,292,7),(120,214,6),(108,318,7),(150,211,6)):f=np.hypot(xx-x,yy-y);b=np.where(f<q,.07,b);b=np.where((f>=q)&(f<q+2),.60,b)
    s=np.abs(xx-150-9*np.sin(yy/8.))<4;s2=np.abs(xx-150+9*np.sin(yy/8.))<4;tw=(yy>112)&(yy<196);b=np.where(tw&(np.abs(xx-150)<17),.30,b);b=np.where(tw&(s|s2),.72,b);b=b+.2*np.exp(-((d-36)/9)**2);b=b*(1+.42*sp);im=ramp(np.clip(b,0,.99),hx('04060a 0e141c 202a34 465058 6c767e 98a2a8 c6cecf f2f6f4'),.8);im[~fan]=(4,6,10);return im
if __name__=='__main__':
    import time;t=time.time();K=kitchen();C_=counter(K.copy());O=dict(plate=plate(),toast=toast(.72),knife=knife(),mug=mug(),dish=dish(),tap=tap(),phone=phone(),kit=K,cnt=C_,table=table(),corr=corridor(),scan=[scan(i) for i in range(6)]);pickle.dump(O,open(AD+'props.pkl','wb'));print(time.time()-t)
    k=K.copy();m=O['table'][...,3]>0;k[m]=O['table'][m][:,:3];show([k,C_,O['corr'],O['scan'][0]],'t/v1.png' if 0 else '/home/claude/px/vid/lampcord/t/v1.png',k=1.3);show([O['plate'],O['toast'],O['knife'],O['mug'],O['dish'],O['tap'],*O['phone']],'/home/claude/px/vid/lampcord/t/v2.png',k=1.4)
