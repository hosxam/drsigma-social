"""other places: see-through body, his chest, scanner, lower back, blood tube, drip, fever, the run"""
from arm import *
from ppl import Man
from arm import _spots
XR=hx('060a16 0a1426 10203a 183050 24466c 346088 4c80a6 74a6c4');lum=lambda a:(a.astype(float)@np.array([.3,.59,.11]))/255
S01=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def glow(im,x,y,r,c,a):
    x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r+1)),int(max(0,y-r)),int(min(H,y+r+1))
    if x1<=x0 or y1<=y0:return
    d=np.hypot(X_[y0:y1,x0:x1]-x,Y_[y0:y1,x0:x1]-y)/r;k=(np.clip(1-d,0,1)*a>DM[y0:y1,x0:x1]*.9);s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.62,0,255).astype(np.uint8)
# ---- see-through body
BS=LD('bskin');BO=LD('borg')
def _body():
    im=bgd('05070e 090d18 0e1524 152034',4,(150,220,120));m=BS['m'];P=BS['P'];l=lum(BS['im']);x,y=P[...,0],P[...,1]
    l2=cv2.GaussianBlur(np.where(m,l,.3).astype(np.float32),(0,0),9);l=np.where(m&(y<.12)&(np.abs(x)<.17),l2,l)
    rim=m&(cv2.erode(m.astype(np.uint8),np.ones((5,5)))==0);im[m]=ramp(np.clip(l*.70-.06+.30*rim,0,.99),XR,.8)[m]
    wl=.075+.55*np.clip(np.abs(x)-.05,0,1)**1.35*2.2;sh=m&(y<wl)&(np.abs(x)<.20);im[sh]=ramp(np.clip(l*.5+.05*np.sin(X_*.25+Y_*.06)+.12*(y>wl-.014),0,.99),hx('0a1c28 10303e 184656 226072 327e8e'),.8)[sh]
    o=BO['m'];d=cv2.dilate(o.astype(np.uint8),np.ones((3,3)))>0;im[d&~o]=(8,8,20);im[o]=np.clip(BO['im'][o]*np.array([.70,.62,.74])+np.array([0,4,14]),0,255);return im,m
BIM,BM_=_body()
bpx=lambda x,y:(float((x-BS['view']['c'][0])*BS['view']['s']+W/2),float(H/2-(y-BS['view']['c'][1])*BS['view']['s']))
TREE=[]
def _sm(p,n=36):
    from scipy.interpolate import CubicSpline
    p=np.array(p,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];u=np.linspace(0,1,n);q=CubicSpline(d/d[-1],p)(u);q[:,0]+=1.6*np.sin(u*17+p[0,0]);return q
for s in(-1,1):
    TREE+=[[(0,.50),(s*.012,.60),(s*.026,.68),(s*.034,.76),(s*.050,.82)],[(0,.555),(s*.06,.60),(s*.14,.592),(s*.185,.50),(s*.205,.40),(s*.232,.30),(s*.272,.20)],[(0,.20),(s*.03,.13),(s*.07,.05),(s*.085,-.09)],[(s*.012,.31),(s*.055,.30),(s*.09,.285)],[(s*.02,.47),(s*.06,.46),(s*.10,.41)],[(s*.02,.47),(s*.055,.50),(s*.075,.55)],[(s*.034,.76),(s*.018,.80),(s*.012,.85)]]
TREE+=[[(0,.56),(.012,.52),(.006,.40),(0,.30),(0,.20)],[(0,.34),(-.05,.35),(-.09,.36)],[(0,.27),(.03,.24),(.05,.19)]]
TPX=[np.round(_sm([bpx(*q) for q in p])).astype(np.int32) for p in TREE]
_g=np.random.default_rng(15);BSP=[];_c=[]
_dt=cv2.distanceTransform(BM_.astype(np.uint8),cv2.DIST_L2,5)
while len(BSP)<120:
    x,y=_g.uniform(6,294),_g.uniform(14,430)
    if _dt[int(y),int(x)]>4 and all(math.hypot(x-a,y-b)>8 for a,b,_ in BSP):BSP.append((x,y,_g.uniform(1.4,4.2)))
_ax=bpx(-.205,.36);BSP.sort(key=lambda q:math.hypot(q[0]-_ax[0],q[1]-_ax[1])+_g.uniform(0,40))
def body(t,k):
    """spots start at one arm and appear everywhere"""
    im=BIM.copy()
    for p in TPX:cv2.polylines(im,[p],False,(40,4,14),5);cv2.polylines(im,[p],False,(188,34,44),3);cv2.polylines(im,[p-1],False,(255,116,96),1)
    for j,p in enumerate(TPX):
        for z in range(3):
            q=(t*.8+z/3+j*.13)%1;x,y=p[int(q*(len(p)-1))];col=(196,240,80) if (z+j)%2 else (255,214,200);cv2.circle(im,(int(x),int(y)),3,(16,30,6),-1);cv2.circle(im,(int(x),int(y)),2,col,-1)
    n=len(BSP)*k
    for i,(x,y,s) in enumerate(BSP):
        g=n-i
        if g<=0:break
        if g<7:cv2.circle(im,(int(x),int(y)),int(4+g*1.6),(255,120,140) if g<4 else (150,30,70),1)
        r=int(round(s*min(1,.5+g*.2)));cv2.circle(im,(int(x),int(y)),r+1,(20,2,14),-1);cv2.circle(im,(int(x),int(y)),r,(178,22,72),-1);im[int(y)-r//2,int(x)-r//2]=(255,150,170)
    return im
# ---- his chest: three spots, then many
TO=pickle.load(open('/home/claude/px/vid/appendix/torso.pkl','rb')) if not os.path.exists(A_+'torso.pkl') else pickle.load(open(A_+'torso.pkl','rb'))
TM=TO['m'];TI_=TO['im'];TL=lum(TI_);TS=TO['shorts']
_v=cv2.GaussianBlur(np.where(TS,TL,.28).astype(np.float32),(0,0),13);_k=TS&(Y_>420);TI_=TI_.copy();TI_[TS]=ramp(np.clip(np.where(_k,.06+1.1*_v,TL*.9)+.05*np.sin((X_-150)*.16),0,.99),hx('0a0f2c 141d4a 22306c 364a92 5068b4 7690d0'),.8)[TS]
TBG=bgd('0a0c20 11163a 1a2456 283674 3c4e96',3,(150,230,150));_s=shift(TM,8,8)&~TM;TBG[_s]=(TBG[_s]*.4).astype(np.uint8)
TSP=_spots(TM&~TS&(Y_>70)&(Y_<405)&(np.abs(X_-150)<112),150,31,[(126,196,4.),(178,250,3.4),(108,268,3.7)],7.5)
_tc={}
def torso(t,n,al=0.):
    key=round(n)
    if key not in _tc:
        im=TBG.copy();im[TM]=TI_[TM];m,c=spotmask(TSP,key);m&=TM;c&=TM;v=np.clip(TL*1.02,0,.99);purp(im,m,v);purp(im,c,v,-.10)
        if len(_tc)>60:_tc.pop(next(iter(_tc)))
        _tc[key]=im
    b=.5-.5*math.cos(t*1.9);b=round(b*4)/4;w=np.exp(-((Y_-190)/150)**2);return cv2.remap(_tc[key],(150+(X_-150)/(1+.014*b*w)).astype(np.float32),(Y_+1.8*b*w).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE)
def ID_(im):I=Image.fromarray(im);return I,ImageDraw.Draw(I)
# ---- scanner
def _scan():
    v=.52-.20*np.abs(X_-150)/150+.02*N1;im=ramp(np.clip(v,0,.99),hx('0c1830 142848 1e3c62 2c547c 406e94'),.8);im[Y_>372]=ramp(np.clip(.55-.3*(Y_-372)/150+.02*N1,0,.99),hx('10162a 1a2440 283658 3a4c70 50648a'),.8)[Y_>372];im[370:374]=(10,16,34)
    for x in range(0,W,60):im[:370,x:x+1]=(16,34,58)
    cx,cy=150,236;d=np.hypot(X_-cx,Y_-cy);q=np.maximum(np.abs(X_-cx)/138,np.abs(Y_-cy+4)/150);rr=(np.abs((X_-cx)/138)**4+np.abs((Y_-cy+4)/152)**4)**.25;s=(np.roll(np.roll(rr,10,1),12,0)<1)&(rr>=1);im[s]=(im[s]*.45).astype(np.uint8);k=rr<1;im[k]=ramp(np.clip(.86-.30*((X_-cx)*.5+(Y_-cy)*.8)/150-.12*(rr>.95)+.01*N1,0,.99),hx('6a7690 8c9ab0 acb8c8 c8d2dc dfe6ea f2f6f6'),.7)[k];im[(rr<1.012)&(rr>=.995)]=(20,24,44)
    k=d<92;im[k]=ramp(np.clip(.6+.3*((X_-cx)+(Y_-cy))/92-0*d,0,.99),hx('5a667e 7886a0 9aa8bc bccad6 e0e8ee'),.7)[k];im[(d<93.5)&(d>91)]=(30,36,58);k=d<74;im[k]=ramp(np.clip(.20+.45*(d/74)**3,0,.99),hx('04060e 080e1c 101c30 1c3048 2c4a66'),.8)[k];im[(d<75.5)&(d>73)]=(12,16,30);return im
SCN=_scan()
LIE=LD('lie2');LM=LIE['m'];LI_=LIE['im']
def scanner(t):
    im=SCN.copy();cx,cy=150,236
    for j in range(20):
        a=j/20*2*math.pi+0*t;on=(j-int(t*22))%20<5;x,y=cx+83*math.cos(a),cy+83*math.sin(a);cv2.circle(im,(int(x),int(y)),4,(20,30,50),-1);cv2.circle(im,(int(x),int(y)),3,(90,240,255) if on else (40,86,110),-1)
        if on:im[int(y)-1,int(x)-1]=(255,255,255)
    I,d=ID_(im);ol=(18,22,42)            # empty table waiting
    d.polygon([(112,262),(188,262),(236,430),(64,430)],fill=(38,56,92),outline=ol);d.polygon([(118,262),(182,262),(224,424),(76,424)],fill=(74,104,150));d.polygon([(122,262),(150,262),(150,424),(84,424)],fill=(98,130,176))
    for q in(.2,.45,.75):y=lp(262,424,q);w=lp(32,74,q);d.line((150-w,y,150+w,y),fill=(52,76,116))
    d.polygon([(64,430),(236,430),(230,446),(70,446)],fill=(176,190,206),outline=ol);d.rectangle((118,446,182,520),fill=(122,138,160),outline=ol);d.rectangle((120,446,140,520),fill=(160,176,194))
    d.rectangle((222,110,262,138),fill=(8,16,26),outline=ol);im=np.array(I);txt(im,(242,119),'WAIT',SK,(255,190,80) if int(t*4)%2 else (120,80,30),'mm');im[130:134,226:226+int(32*((t*.35)%1))]=(255,190,80);return im
# ---- lower back
BK=LD('back');BKM=BK['m'].copy();_l=lum(BK['im']);_P=BK['P'];BKI=BK['im'].copy()
_wl=.052-.10*np.abs(_P[...,0])*0;_sh=BKM&(_P[...,1]<.030+.014*np.cos(_P[...,0]*14));_g2=cv2.GaussianBlur(np.where(BKM,_l,.3).astype(np.float32),(0,0),12);BKI[_sh]=ramp(np.clip(.04+1.0*_g2+.07*np.sin(X_*.21+Y_*.11+N3)+.03*N2,0,.99),hx('0a0f2c 141d4a 22306c 364a92 5068b4 7690d0 a4b8e6'),.8)[_sh];_e=BKM&(np.abs(_P[...,1]-(.030+.014*np.cos(_P[...,0]*14)))<.0022);BKI[_e]=(12,14,36);_e=BKM&(np.abs(_P[...,1]-(.018+.014*np.cos(_P[...,0]*14)))<.0012);BKI[_e]=(150,170,220)
BKB=TBG.copy();BKB[:]=bgd('0a0c20 11163a 1a2456 283674 3c4e96',3,(150,230,150));BKB[BKM]=BKI[BKM]
LP_=(150.,float(H/2-(.128-BK['view']['c'][1])*BK['view']['s']))      # lower lumbar gap
def back(t,q):
    im=BKB.copy();x,y=LP_[0]+lp(46,14,q),LP_[1]+lp(34,10,q);
    for r,c in((13,(210,232,240)),(9,(238,246,248))):pass
    k=np.hypot(X_-LP_[0],(Y_-LP_[1]))<40;im[k&(DM<.34)]=(190,120,60);cv2.circle(im,(int(LP_[0]),int(LP_[1])),40,(140,74,34),1)
    a=(int(x),int(y));b=(int(x+74),int(y+56))
    for w,c in((5,(20,22,36)),(3,(150,164,180)),(1,(250,253,255))):cv2.line(im,a,b,c,w)
    J=np.array([(b[0]-6,b[1]+5),(b[0]+6,b[1]-9),(b[0]+30,b[1]+9),(b[0]+18,b[1]+23)],np.int32);cv2.fillPoly(im,[J],(70,196,224));cv2.polylines(im,[J],True,(16,22,40),2);cv2.line(im,(b[0]+4,b[1]-4),(b[0]+26,b[1]+12),(190,244,252),2);return im
# ---- blood sample
def _tubebg():return bgd('0c1022 141a3a 1e2856 2c3c78 40549a',7,(110,170,130))
TBB=_tubebg()
def tube(t,k):
    """collection tube fills"""
    im=TBB.copy();x0,x1,y0,y1=106,194,120,430;R=(x1-x0)/2;cx=(x0+x1)/2;u=(X_-cx)/R;bot=y1-R*(1-np.sqrt(np.clip(1-u*u,0,1)))*.9;ins=(np.abs(u)<1)&(Y_>y0)&(Y_<bot);sh=shift(ins,12,12)&~ins;im[sh]=(im[sh]*.45).astype(np.uint8)
    im[ins]=ramp(np.clip(.30+.12*np.sqrt(np.clip(1-u*u,0,1))+.10*(u<0),0,.99),hx('16284a 24406a 3a5e8c 5a84ae 8cb4d0'),.8)[ins]
    lev=lp(y1-8,206,k)+1.5*np.sin(X_*.12+t*9)*(k<1);b=ins&(Y_>lev)&(np.abs(u)<.90);v=.30+.42*np.sqrt(np.clip(1-u*u,0,1))-.22*u+.03*N2;im[b]=ramp(np.clip(v,0,.99),hx('2a040c 4e0814 7a101e a81c2a cc3436 e85a4c'),.8)[b];s=ins&(np.abs(u)<.9)&(((X_-cx)/(R*.9))**2+((Y_-lev)/7)**2<1);im[s]=(214,58,56)
    if k<1:                               # stream
        w=5+1.2*math.sin(t*31);q=(np.abs(X_-cx-1.5*np.sin(Y_*.09+t*22))<w)&(Y_>y0+10)&(Y_<lev);im[q]=(196,36,44);q&=(X_<cx-1);im[q]=(240,96,84)
        for i in range(9):
            p=(t*2.3+i/9)%1;a=-math.pi*(.15+.7*((i*.618)%1));x,y=cx+34*p*math.cos(a),float(np.min(lev[0]))+0+34*p*math.sin(a)*(1-p)*2.2;cv2.circle(im,(int(x),int(y)),2,(236,84,76),-1)
    k_=ins&(np.abs(u+.62)<.07)&(Y_<y1-30)&(Y_>y0+8);im[k_]=(236,248,255);k_=ins&(np.abs(u+.48)<.025)&(Y_<y1-60);im[k_]=(190,220,240);k_=ins&(np.abs(u)>.93);im[k_]=(150,190,216);e=(cv2.dilate(ins.astype(np.uint8),np.ones((5,5)))>0)&~ins;im[e]=(10,14,30)
    I,d=ID_(im);d.rectangle((146,246,188,356),fill=(240,238,226),outline=(20,22,40));
    for y in(262,274,286):d.line((151,y,183,y),fill=(150,154,170))
    r=np.random.default_rng(3);x=151
    while x<181:w=int(r.integers(1,4));d.rectangle((x,300,x+w-1,344),fill=(20,22,40));x+=w+int(r.integers(1,4))
    d.rectangle((98,84,202,132),fill=(146,40,120),outline=(20,8,26));d.rectangle((102,88,122,128),fill=(206,92,176));[d.line((q,90,q,130),fill=(104,20,84)) for q in range(130,200,9)];d.rectangle((108,72,192,86),fill=(112,26,92),outline=(20,8,26));d.rectangle((146,-4,154,74),fill=(150,164,180),outline=(20,22,36));d.line((148,-4,148,74),fill=(250,253,255));im=np.array(I);return im
# ---- the drip
def _bag():
    im=bgd('0a1a22 0f2c38 164654 206674 308c96',9,(150,150,130));q=(np.abs((X_-150)/84)**5+np.abs((Y_-168)/118)**5)**.2;s=(np.roll(np.roll(q,10,1),12,0)<1)&(q>=1);im[s]=(im[s]*.45).astype(np.uint8);return im,q
BAGB,BQ=_bag()
def drip(t,k=1.):
    im=BAGB.copy();ins=BQ<1;u=(X_-150)/84;w=(Y_-168)/118;lev=86+2*np.sin(X_*.07+t*3);v=.66-.22*u-.12*w+.05*np.sin(X_*.09+Y_*.03)+.02*N2;im[ins]=ramp(np.clip(v,0,.99),hx('4e7c8e 74a4b2 9cc6ce c2e2e4 e2f6f4 ffffff'),.8)[ins];l=ins&(Y_>lev);im[l]=ramp(np.clip(v-.06,0,.99),hx('3a4a1a 6a7c22 a0ac34 ccd058 e8ec90 fbfcd0'),.8)[l];s=ins&(np.abs(Y_-lev)<1.2);im[s]=(255,255,226)
    im[(BQ<1.03)&(BQ>=.985)]=(12,26,36);k_=ins&(np.abs(u+.80)<.035)&(np.abs(w)<.75);im[k_]=(255,255,255);k_=ins&(np.abs(u-.84)<.03)&(np.abs(w)<.7);im[k_]=(120,150,120)
    r=np.random.default_rng(2)
    for i in range(12):x=80+i*12+3*math.sin(t*2+i);y=266-((t*30*(.6+.1*(i%4))+i*37)%170);cv2.circle(im,(int(x),int(y)),2+i%2,(250,255,220),1) if y>94 else 0
    I,d=ID_(im);ol=(12,26,36);d.rectangle((90,120,210,208),fill=(246,241,226),outline=ol);d.rectangle((90,120,210,130),fill=(20,150,138));d.rectangle((90,198,210,208),fill=(20,150,138));d.ellipse((140,34,160,52),outline=ol,width=4);d.line((150,-4,150,40),fill=(170,186,198),width=4)
    d.rectangle((140,284,160,304),fill=(186,206,214),outline=ol);d.rectangle((132,304,168,392),fill=(178,214,222),outline=ol);d.rectangle((134,306,140,390),fill=(236,250,252));d.rectangle((134,364,166,390),fill=(216,220,116));d.line((134,364,166,364),fill=(255,255,220));d.rectangle((142,304,158,314),fill=(120,150,164),outline=ol);d.polygon([(136,392),(164,392),(154,406),(146,406)],fill=(150,180,190),outline=ol);d.rectangle((147,406,153,520),fill=(220,224,130),outline=ol)
    p=(t*3.1)%1;y=314+50*p*p
    if p<.93:d.ellipse((146,y-2,154,y+8),fill=(236,240,140),outline=(90,100,20));d.point((148,y+1),fill=(255,255,255))
    else:d.ellipse((140,360,160,367),outline=(255,255,230))
    for i in range(4):y=406+((t*120+i*34)%120);d.rectangle((149,y,151,y+8),fill=(255,255,236))
    im=np.array(I);txt(im,(150,153),'ANTI-',VT(32),(22,18,30),'mm');txt(im,(150,180),'BIOTIC',VT(32),(22,18,30),'mm');return im
# ---- fever
BU_=Man('bust')
def _pil():
    v=.60+.08*np.sin(X_/23+1+Y_/60)-.30*np.clip(np.hypot((X_-150)/190,(Y_-190)/250),0,1)**2+.02*N1-.16*np.exp(-(np.hypot((X_-150)/88,(Y_-200)/130)-.9)**2/.06);return ramp(np.clip(v,0,.99),hx('10163c 1c2660 2c3c84 445aa4 6680c0 92aadc c0d2f0'),.85)
PIL=_pil()
def fever(t,k=1.):
    im=PIL.copy();o=.42+.06*math.sin(t*3);f=BU_.face(open=(round(o,1),round(o,1)),pup=(2.,2.),gaze=(0,-1),mouth=0.,brow=.3,pain=.45).copy();m=BU_.m;L=lum(f);X,Y=BU_.X,BU_.Y;b=np.tile(B8+.5,(80,60))[:m.shape[0],:m.shape[1]]
    sk=m&(f[...,0].astype(int)>f[...,2].astype(int)+25);h=np.exp(-((np.abs(X)-44)/22)**2-((Y-770)/22)**2)+.7*np.exp(-(X/40)**2-((Y-850)/18)**2)+.6*np.exp(-(X/12)**2-((Y-778)/14)**2);q=sk&(b<h*.8);f[q]=np.clip(f[q]*.66+np.array([226,44,48])*.36,0,255).astype(np.uint8)
    sh=m&~sk&(Y<700)&(L>.03);f[sh]=ramp(np.clip(L*1.25,0,.99),hx('10143a 1c2458 2c3a80 4458aa 6880cc 9cb2e8 d0dcf8'),.7)[sh] if L.shape==(H,W) else (hx('10143a 1c2458 2c3a80 4458aa 6880cc 9cb2e8 d0dcf8')[np.clip(np.floor(np.clip(L*1.25,0,.99)*7+(b-.5)*.7),0,6).astype(int)])[sh]
    y,x=BU_.px(0,800)[1],BU_.px(0,800)[0];put(im,f,m,150-(x-m.shape[1]/2)*1.0,236-(y-m.shape[0]/2)*1.0,1.0,3+1.2*math.sin(t*2.6))
    r=np.random.default_rng(8)
    for i in range(16):                    # sweat
        sd=-1 if i%2 else 1;b_=r.uniform();p=(t*.34+b_)%1;a=sd*(r.uniform(8,40) if i<8 else r.uniform(50,62));sx=150+a;yy=lp(150,178,p) if i<8 else lp(170,300,p);sx-=0 if i<8 else sd*max(0,yy-230)*.22
        if not(0<yy<H) :continue
        cv2.ellipse(im,(int(sx),int(yy)),(2,3),0,0,360,(150,84,70),-1);cv2.ellipse(im,(int(sx),int(yy)),(1,2),0,0,360,(190,214,232),-1);im[int(yy)-1:int(yy)+1,int(sx)-1:int(sx)+1]=(236,250,255)
    return im
def thermo(v,t,k,x=238,y0=90,y1=330):
    """no number: the column climbs into the red"""
    I,d=ID_(v);ol=(12,14,28);d.rounded_rectangle((x-13,y0-12,x+13,y1+20),12,fill=(236,244,248),outline=ol,width=2);d.ellipse((x-19,y1-2,x+19,y1+36),fill=(236,244,248),outline=ol,width=2);d.rectangle((x-11,y1-6,x+11,y1+10),fill=(236,244,248));d.rectangle((x-5,y0,x+5,y1+8),fill=(40,48,70));y=int(lp(y1-30,y0+22,k));c=(255,70,66) if int(t*7)%2 or k<.8 else (255,150,130);d.rectangle((x-4,y,x+4,y1+10),fill=c);d.ellipse((x-13,y1+4,x+13,y1+30),fill=c);d.ellipse((x-8,y1+8,x-2,y1+14),fill=(255,220,210));d.line((x-3,y+2,x-3,y1+6),fill=(255,190,180))
    for i in range(9):yy=y0+14+i*(y1-y0-24)//8;d.line((x+6,yy,x+(12 if i%2==0 else 9),yy),fill=(200,40,50) if i<4 else ol)
    v[:]=np.array(I)
if __name__=='__main__':
    o=[view(im,150,262,1.12)[0] for im in(body(1.2,.9),torso(1,3),torso(1,150),scanner(1.),back(1,1),tube(1,.6),drip(1.1),fever(1.))];thermo(o[-1],1.,.9)
    cv2.imwrite('/tmp/gr/sets.png',cv2.resize(np.concatenate([np.concatenate(o[:4],1),np.concatenate(o[4:],1)])[...,::-1],None,fx=1.6,fy=1.6,interpolation=0))
