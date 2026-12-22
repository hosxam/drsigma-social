from pr3 import *
import film3 as F3
ramp=F3.ramp;W_,H_=300,520
yy,xx=np.mgrid[0:H_,0:W_].astype(float)
WHT=hx('2a3040 4c566a 76839a a0adc0 c4cfdc dde5ec f0f4f6 ffffff ffffff');TEAL=hx('02201e 06403c 0c605a 169088 34baae 7ae0d0 ccfff4 ffffff');RED=hx('2c0408 5c0a14 921822 c42c30 e85444 ff8a6c ffc4a8 fff0e4')
def stick():
    s=S();s.box((0,0,0),(2.55,.44,.16),.22,1,0);s.box((-2.95,0,0),(.75,.33,.12),.14,2,0,.02);s.box((.55,0,.30),(.92,.25,.16),.12,1,0,0,1);s.box((-1.15,0,.30),(.34,.22,.14),.12,1,0,0,1);s.box((1.98,0,.17),(.03,.34,.03),.02,1,0,0,1);s.box((2.12,0,.17),(.03,.34,.03),.02,1,0,0,1)
    o=s.render(300,96,-.5,0,42,3,.4);P=o['P'];m=o['m'];w=(m==1)&(np.abs(P[...,0]-.55)<.93)&(np.abs(P[...,1])<.26)&(P[...,2]<.16);w2=(m==1)&(np.abs(P[...,0]+1.15)<.35)&(np.abs(P[...,1])<.24)&(P[...,2]<.16);m2=m.copy();m2[w|w2]=3;o['m']=m2
    im,M=shade(o,{1:(WHT,.45,1.05),2:(TEAL,.5,1.0),3:(hx('6a7484 98a2ae c4ccd2 e4e8ea f4f6f4 ffffff'),0,1.1)},dz=.6,edge=.2,ol=(14,16,30));a=rgba(im,M);x0=int((.55-.93+.5)*42+150);x1=int((.55+.93+.5)*42+150);return a,(x0,x1,48-10,48+11)
def btube(fr,lab=(236,240,244)):
    s=S();s.cone((0,2.0,0),(0,-2.1,0),.52,.50,1,0);s.cone((0,1.95,0),(0,2.75,0),.64,.60,2,0,.04);s.cone((0,2.0,0),(0,2.1,0),.70,.70,2,0,.02)
    o=s.render(90,250,0,.28,42,3,.4);P=o['P'];m=o['m'].copy();y=P[...,1];lv=lp(-2.4,1.5,fr);k=o['m']==1;m[k&(y<lv)]=3;b=k&(np.abs(y-.1)<.62)&(P[...,0]<.40);m[b]=4;o['m']=m
    im,M=shade(o,{1:(hx('1a2c44 30506e 4e7694 7a9fb8 aac8d8 d6eaf0 ffffff'),.6,1.0),2:(hx('3a1c04 6a3a08 9c5e10 cc8a1c f0b438 ffd874 fff0c0 ffffff'),.5,1.0),3:(RED,.55,.82),4:(WHT,.1,1.0)},dz=.7,edge=.2)
    for i in range(3):
        q=b&(np.abs(y-.38+.28*i)<.035)&(P[...,0]>-.36)&(P[...,0]<.2-.16*(i==1));im[q]=(90,104,130)
    q=(np.abs(P[...,0]+.27)<.045)&k&~b;im[q]=np.clip(im[q].astype(int)+80,0,255);return rgba(im,M)
lp=lambda a,b,k:a+(b-a)*k
def pin():
    s=S();s.ell((0,.55,0),(.95,.95,.55),1,0);s.cone((0,.25,0),(0,-1.45,0),.72,.05,1,0,.35);s.ell((0,.55,.75),(.42,.42,.5),1,0,.02,1);s.ell((0,.55,.05),(.40,.40,.20),2,0)
    o=s.render(90,120,0,0,38,3,.4);return rgba(*shade(o,{1:(hx('03204a 064080 0c68b8 1c96e4 58c4ff a8e8ff e8fbff ffffff'),.6,1.08),2:(WHT,.2,1.1)},dz=.6,edge=.2,ol=(4,10,30)))
def scan(k,preg=None,seed=0):
    """transvaginal scan: womb lying across, thin bright lining, nothing inside"""
    r=np.random.default_rng(seed);sp=gaussian_filter(r.standard_normal((H_,W_)),(.7,1.3));sp/=sp.std();cx,cy=150,70;d=np.hypot(xx-cx,yy-cy);a=np.arctan2(xx-cx,yy-cy);fan=(np.abs(a)<.80)&(d>34)&(d<330)
    u=((xx-150)*math.cos(.30)+(yy-218)*math.sin(.30));v=-(xx-150)*math.sin(.30)+(yy-218)*math.cos(.30);v=v+.0016*u*u
    e=(u/118)**2+(v/(52-10*np.tanh(u/60)))**2;ut=e<1;b=.30+.10*noise(H_,W_,14,4)-.0004*(d-150);b=np.where(ut,.40-.05*e,b);b=np.where((e>=1)&(e<1.13),.68,b);b=np.where((e>=.86)&(e<1),.25,b)
    ln=(np.abs(u)<88)&(np.abs(v)<5.5*np.sqrt(np.clip(1-(u/90)**2,0,1))+1);b=np.where(ln,.80,b);b=np.where((np.abs(v)<.9)&(np.abs(u)<84),.96,b)
    ov=((xx-226)/22)**2+((yy-306)/15)**2;b=np.where(ov<1,.22,b);b=np.where((ov>=1)&(ov<1.2),.5,b)
    for i,(x,y,q) in enumerate(((222,304,4),(232,309,3),(219,311,2.4))):b=np.where(np.hypot(xx-x,yy-y)<q,.04,b)
    b=b*(1-.25*np.exp(-((a-.42)/.05)**2)*(d>150))+.20*np.exp(-((d-40)/9)**2);b=b*(1+.42*sp);im=ramp(np.clip(b,0,.99),hx('03060a 0c141c 1c2832 32424e 506470 768c98 a2b6be ccdade f2f8f8'),.8);im[~fan]=(3,6,10);return im
def room(kind):
    n=noise(H_,W_,2.4,3);n2=noise(H_,W_,30,5)
    if kind=='desk':
        v=.30+.10*n2-.10*(yy/520)+.03*n+.30*np.exp(-((xx-60)**2/9000+(yy-60)**2/26000));im=ramp(np.clip(v,0,.99),hx('0a1018 101e2c 183244 224a5e 32687c 4a8a9a'),.9)
        for x in range(-10,300,46):im[:330,max(0,x):max(0,x)+1]=(12,26,38)
        t=yy>318;v=.44+.10*np.sin(yy*1.1+3*np.sin(xx/46)+n2*3)+.05*n-.0012*(yy-318);q=ramp(np.clip(v,0,.99),hx('2a120c 4a2216 6e3822 94542e b87642 d89c62'),.9);im[t]=q[t];im[316:320]=(24,10,10);im[320:323]=(226,170,112)
        # monitor
        im[18:276,18:282]=(8,10,18);im[21:273,21:279]=(52,60,78);im[21:24,21:279]=(120,134,156);im[30:264,30:270]=(3,6,10);im[276:318,126:174]=(30,36,52);im[276:318,130:140]=(66,76,98);im[310:319,96:204]=(40,46,64);im[310:312,96:204]=(120,134,156);return im
    if kind=='home':
        v=.52+.10*n2+.03*n+.22*np.exp(-((xx-215)**2/12000+(yy-150)**2/26000));im=ramp(np.clip(v,0,.99),hx('4a2a4a 74405a a05e68 c88474 e6ac86 f8d2a4 fff0cc'),.9)
        x0,x1,y0,y1=178,286,60,270;im[y0-6:y1+8,x0-6:x1+6]=(250,240,220);im[y0-7:y0-6,x0-6:x1+6]=(60,30,40);w=(xx>=x0)&(xx<x1)&(yy>=y0)&(yy<y1);s=ramp(np.clip(.95-.0022*(yy-60)*1.6+.06*n2,0,.99),hx('3a78b0 5c9ccc 8cc0e0 bcdcec e8f2ee fff4d8'),.9);im[w]=s[w]
        sk=230+8*np.sin(xx/9.)//1*1-26*((xx//13)%3==1)-14*((xx//13)%4==2);k=w&(yy>sk);im[k]=(120,146,176);k=w&(yy>sk+3)&((xx//4)%3==1)&((yy//5)%2==0);im[k]=(214,220,214)
        im[y0:y1,230:234]=(250,240,220);im[164:168,x0:x1]=(250,240,220);im[y1+8:y1+11,x0-10:x1+10]=(110,60,60)
        # shelf and plant
        im[238:244,14:112]=(120,70,56);im[244:246,14:112]=(60,30,34);cv2.rectangle(im,(36,206),(66,237),(206,96,64),-1);cv2.rectangle(im,(33,202),(69,209),(232,128,88),-1);im[210:237,36:40]=(240,150,110)
        r=np.random.default_rng(3)
        for i in range(16):
            a=r.uniform(-1.3,1.3);L=r.uniform(26,58);p=bez([(51,203),(51+L*.4*math.sin(a),203-L*.6),(51+L*math.sin(a),203-L*math.cos(a)*.8)],10).astype(np.int32);cv2.polylines(im,[p],False,(16,54,40),6);cv2.polylines(im,[p],False,(40+int(40*r.random()),130+int(50*r.random()),84),4);cv2.polylines(im,[p[3:]-1],False,(150,214,130),1)
        return im
    if kind=='ward':
        v=.42+.10*n2+.03*n+.24*np.exp(-((xx-70)**2/9000+(yy-90)**2/30000));im=ramp(np.clip(v,0,.99),hx('123040 1c485a 2a6676 408694 62a8b0 94cac8 c8e8de'),.9);cu=xx>196;v=.45+.26*np.sin(xx/6.3+.6*np.sin(yy/60))+.04*n;q=ramp(np.clip(v,0,.99),hx('2c1c4a 442c6a 60448c 8062ac a284c8 c8b0e2'),.9);im[cu]=q[cu];im[20:27,190:]=(190,204,214);im[27:28,190:]=(30,40,60)
        im[60:150,24:120]=(232,240,240);im[62:148,26:118]=(250,252,248);im[60:62,24:120]=(80,110,120);im[72:78,34:90]=(60,150,150)
        for i in range(5):im[88+i*11:91+i*11,34:34+[70,58,74,46,62][i]]=(170,186,190)
        return im
    if kind=='corr':
        v=.40+.08*n2+.03*n-.10*np.abs(xx-150)/150+.18*np.exp(-((xx-150)**2/8000+(yy-120)**2/12000));im=ramp(np.clip(v,0,.99),hx('0e1c26 183040 244a5a 366a78 528e98 80b6b8 bcdcd6'),.9);f=yy>392;d=(yy-392)+1;q=ramp(np.clip(.5-.10*np.abs(xx-150)/150+.10*np.sin(d*.9)*(d<40)+.04*n+.25*np.exp(-((xx-150)/(20+d*.9))**2),0,.99),hx('10202a 1c3642 2c525e 447480 6a9ca4 a4ccca'),.9);im[f]=q[f];im[388:393]=(20,40,52);im[300:308]=(214,196,120);im[308:310]=(90,76,40);return im
def leaf():
    """one theatre door, 104 x 300"""
    h,w=300,104;y,x=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,2,6);v=.56-.0012*y+.05*n-.10*(x>w-8)+.10*(x<5);im=ramp(np.clip(v,0,.99),hx('0e3a34 14584e 1e7a6a 34a08a 62c4a8 a4e4cc e4fff0'),.8);im[:2]=im[-2:]=(8,20,24);im[:,:2]=im[:,-2:]=(8,20,24)
    im[212:252,2:-2]=ramp(np.clip(.6-.012*(y-212)+.05*n,0,.99),hx('4a5464 78849a a8b4c4 d6dee6 ffffff'),.8)[212:252,2:-2];im[211:212,2:-2]=(16,30,36);d=np.hypot(x-58,y-86);im[d<30]=(20,30,40);im[d<28]=(196,208,216);im[d<24]=(16,28,38);g=ramp(np.clip(.90-.011*(x+y-90),0,.99),hx('6ab8c8 a0dce4 d8f6f4 ffffff'),.8);im[d<22]=g[d<22];im[(d<22)&(np.abs(x-y+20)<3)]=(255,255,255);im[150:196,10:15]=(230,236,240);im[150:196,15:17]=(60,80,90);return im
def lamp():
    s=S();s.cone((0,2.2,0),(0,.9,0),.10,.10,1,0)
    for x,r in((0,1.0),(-1.7,.75),(1.7,.75)):s.ell((x,.35 if x==0 else .1,0),(r,.36,r*.8),1,0,.05);s.ell((x,.12 if x==0 else -.10,.1),(r*.82,.22,r*.62),2,0)
    s.cone((-1.7,.4,0),(1.7,.4,0),.09,.09,1,0,.05);o=s.render(220,120,0,.7,42,3,.4);return rgba(*shade(o,{1:(WHT,.5,1.0),2:(hx('d8b860 f4dc90 fff4c8 fffce8 ffffff ffffff'),.4,1.5)},dz=.6,edge=.2))
def trolley():
    im=np.zeros((130,300,4),np.uint8)
    def R(x0,y0,x1,y1,c):im[y0:y1,x0:x1]=(*c,255)
    R(16,18,284,40,(20,26,40));R(18,20,282,38,(226,232,238));R(18,20,282,24,(255,255,255));R(18,32,282,38,(168,182,200))
    R(12,40,288,50,(16,22,34));R(14,42,286,48,(126,142,164));R(14,42,286,44,(206,216,228))
    for a,b in(((50,48),(230,98)),((230,48),(50,98))):cv2.line(im,a,b,(16,22,34,255),9);cv2.line(im,a,b,(112,128,150,255),6);cv2.line(im,(a[0],a[1]-1),(b[0],b[1]-1),(190,204,218,255),1)
    R(30,96,266,106,(16,22,34));R(32,98,264,104,(140,156,176))
    for x in(46,250):cv2.circle(im,(x,116),12,(14,16,26,255),-1);cv2.circle(im,(x,116),9,(60,66,84,255),-1);cv2.circle(im,(x,116),4,(196,206,218,255),-1)
    for x in(20,210):R(x,2,x+70,5,(16,22,34));R(x,3,x+70,4,(180,196,212));R(x+4,4,x+6,20,(150,166,186));R(x+62,4,x+64,20,(150,166,186))
    return im
if __name__=='__main__':
    st,win=stick();O=dict(stick=st,win=win,tube=[btube(f) for f in np.linspace(0,1,8)],pin=pin(),scan=[scan(0,None,i) for i in range(6)],desk=room('desk'),home=room('home'),ward=room('ward'),corr=room('corr'),leaf=leaf(),lamp=lamp(),trol=trolley());pickle.dump(O,open(AD+'props.pkl','wb'))
    A=lambda a:np.dstack([a,np.full(a.shape[:2],255,np.uint8)]);show([O['desk'],O['scan'][0],O['home'],O['ward'],O['corr'],O['leaf']],'/tmp/st/p1.png',k=1.2);show([O['stick'],O['tube'][5],O['pin'],O['lamp'],O['trol']],'/tmp/st/p2.png',k=2)
