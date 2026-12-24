"""220, and why bringing it down fast can blind him. A brain artery that cannot open in an hour, told as a landing."""
import sys;sys.path[:0]=['/home/claude/px/vid/toofastdown','/home/claude/px']
from kit import *
import cues as K_
ME='/home/claude/px/vid/toofastdown/';X,Y=X_,Y_
def mycues(spec,tail):
    """same as kit.cues, but on my own cut of the narration"""
    Wd=K_.words(ME+'vo.json');c={k:round(K_.find(Wd,p,n)+o,3) for k,(p,n,o) in spec.items()};d=round(Wd[-1][2]+tail,3);json.dump(dict(c=c,dur=d),open('/home/claude/px/q_toofastdown.json','w'));return c,d
C,DUR=mycues(dict(num=('220',0,0),dam=('its damaging',0,-.10),eyes=('eyes',0,0),why=('so why',0,-.08),blind=('make him',0,-.10),look=('look at',0,-.10),brain=('brain',0,0),years=('for years',0,-.10),high=('been high',0,0),grew=('so they',0,-.04),thick=('thick',0,-.05),learn=('and they',0,-.02),tight=('tight',0,-.05),kept=('that kept',0,-.10),right=('just right',0,0),now=('now somebody',0,-.10),normal=('normal',0,-.05),hour=('hour',0,0),drops=('the pressure drops',0,-.09),stone=('like a stone',0,0),but=('but those',0,-.09),cant=('cant relax',0,-.04),so=('so the',0,-.09),falls=('falls with',0,0),far=('and the far',0,-.06),dry=('run dry',0,0),one=('one of',0,-.08),where=('where he',0,-.05),number=('the number',0,-.10),beaut=('beautiful',0,0),says=('and he',0,-.05),who=('who turned',0,-.06),lights=('lights',0,-.10),steps=('so go',0,-.08),icu=('intensive',0,-.09),drip=('and a drip',0,-.06),turn=('turn up',0,0),down2=('down',1,0),take=('take off',0,-.10),fifth=('fifth',0,-.10),first=('in the first',0,-.03),then=('then slowly',0,-.07),torn=('a torn',0,-.09),faster=('goes faster',0,0),stroke=('a stroke',0,-.08),own=('its own',0,0),nott=('youre not',0,-.10),norm2=('normal',1,-.05),ton=('tonight',0,.12),land=('youre landing',0,-.10),plane=('plane',0,0)),1.15)
c=C;LOOP=DUR-.40
CUTS=['dam','why','look','years','kept','now','drops','but','so','far','number','who','steps','icu','drip','take','torn','stroke','nott','land',LOOP]
pk=lambda n:pickle.load(open(ME+'a/%s.pkl'%n,'rb'))
BED,NUR,BRN,PMP,PL,ART=[pk(n) for n in('bed','nur','brain','pump','plane','art')]
from man import Man
HEAD=Man('head');HND=pickle.load(open('/home/claude/px/vid/thirstycells/a/hand.pkl','rb'));HND=HND['hand'] if isinstance(HND,dict) else HND
TB=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W];TV=TB[:VH,:VW];u8=lambda a:np.clip(a,0,255).astype(np.uint8)
MINT=(96,238,186);AMB=(255,196,84);HOT=(255,84,92);ICE=(150,214,255);WHT=(246,241,226)
VXX,VYY=np.meshgrid(np.arange(VW),np.arange(VH))
# ------------------------------------------------------------ small tools
def dim(v,k,cy=215,r0=250,soft=130):
    """the picture darkens softly from its edges inwards"""
    if k<=0:return v
    d=np.hypot((VXX-VW/2)*1.15,VYY-cy);a=np.clip((d-(r0*(1-k)-soft*k*.35))/soft,0,1)*min(1,k*1.5);a=np.floor(a*7+TV)/7;return u8(v*(1-.94*np.clip(a,0,1))[...,None]+np.array([4,3,12])*np.clip(a,0,1)[...,None])
def ringp(v,x,y,t,col=AMB,r0=12,r1=36,asp=1.):
    for j in range(2):p=(t*1.1+j*.5)%1;cv2.ellipse(v,(int(x),int(y)),(int(lp(r0,r1,p)),int(lp(r0,r1,p)*asp)),0,0,360,(24,14,30),4 if p<.5 else 3);cv2.ellipse(v,(int(x),int(y)),(int(lp(r0,r1,p)),int(lp(r0,r1,p)*asp)),0,0,360,col,2 if p<.5 else 1)
def arrow(v,x,y,dx,dy,col=AMB,s=1.):
    u=np.array([dx,dy],float);u/=np.hypot(*u);w=np.array([-u[1],u[0]]);p=np.array([x,y],float);q=np.array([p+u*11*s,p+w*9*s-u*1*s,p+w*3.5*s-u*1*s,p+w*3.5*s-u*13*s,p-w*3.5*s-u*13*s,p-w*3.5*s-u*1*s,p-w*9*s-u*1*s]).round().astype(np.int32);cv2.fillPoly(v,[q],col);cv2.polylines(v,[q],True,(30,12,20),1)
def big(s,k=2,col=WHT):
    f=VT(48);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+2;a=np.zeros((44,w,3),np.uint8);txt(a,(1,22),s,f,(255,255,255),'lm');m=a[...,0]>100;ys=np.nonzero(m.any(1))[0];m=m[ys[0]:ys[-1]+1];return np.repeat(np.repeat(m,k,0),k,1)
def stamp(im,m,x,y,col,sh=2):
    h,w=m.shape;x,y=int(x),int(y);q=im[y+sh:y+sh+h,x+sh:x+sh+w];q[m[:q.shape[0],:q.shape[1]]]=(6,8,16);q=im[y:y+h,x:x+w];q[m[:q.shape[0],:q.shape[1]]]=col
# ------------------------------------------------------------ the two instruments
def dial(v,cx,cy,R,val,zones,t):
    cv2.circle(v,(cx,cy),R+4,(8,8,16),-1);cv2.circle(v,(cx,cy),R+3,(120,132,156),-1);cv2.circle(v,(cx-1,cy-1),R+2,(196,206,222),1);cv2.circle(v,(cx,cy),R,(10,16,34),-1)
    A=lambda u:math.radians(-225+270*u)
    for a,b,col in zones:cv2.ellipse(v,(cx,cy),(R-3,R-3),0,-225+270*a,-225+270*b,col,3)
    for i in range(10):a=A(i/9);cv2.line(v,(int(cx+(R-8)*math.cos(a)),int(cy+(R-8)*math.sin(a))),(int(cx+(R-5)*math.cos(a)),int(cy+(R-5)*math.sin(a))),(214,222,236),1)
    a=A(cl(val+.008*math.sin(t*9)));e=(int(round(cx+(R-5)*math.cos(a))),int(round(cy+(R-5)*math.sin(a))));cv2.line(v,(cx,cy),e,(4,4,10),4);cv2.line(v,(cx,cy),e,(255,240,200),2);cv2.circle(v,(cx,cy),3,(240,170,60),-1)
def gauges(v,t,t0,p,f,num=None,y=24):
    """p, f 0..1. flow is right in the middle"""
    y=int(lp(-70,y,ss(t,t0,t0+.18)))
    if y<0:return
    x,w,h=11,248,62;v[y+3:y+h+3,x+3:x+w+3]=(5,5,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,16);v[y:y+h,x:x+w]=(30,36,62);v[y:y+2,x:x+w]=(92,104,146);v[y+h-2:y+h,x:x+w]=(16,20,38)
    for q in(x+4,x+w-6):
        for z in(y+5,y+h-7):v[z:z+2,q:q+2]=(150,160,186)
    pc=HOT if p>.72 else AMB if p>.45 else MINT;fc=MINT if .38<f<.68 else AMB if f>.27 else HOT
    dial(v,x+31,y+31,23,p,((.0,.45,(40,170,130)),(.45,.72,(222,160,50)),(.72,1.,(214,56,70))),t);dial(v,x+155,y+31,23,f,((.0,.28,(214,56,70)),(.28,.38,(222,160,50)),(.38,.68,(40,170,130)),(.68,1.,(222,160,50))),t+3)
    txt(v,(x+61,y+13),'PRESSURE',SK,(176,192,226));txt(v,(x+185,y+13),'BRAIN FLOW',SK,(176,192,226));txt(v,(x+61,y+39),num or('HIGH' if p>.72 else '120'),VT(32),pc,'lm');txt(v,(x+185,y+39),'OK' if .38<f<.68 else 'LOW' if f<=.38 else 'HIGH',VT(32),fc,'lm')
# ------------------------------------------------------------ his room
def tex(t,num,col,w=190,h=128,amp=1.,rw=0,glow=0.):
    a=np.zeros((h,w,3),np.uint8);a[:]=(6,16,30);a[::12]=(10,28,44);a[:,::12]=(10,28,44);txt(a,(8,5),'PRESSURE',VT(32),(150,196,214));m=big(str(num),2);stamp(a,m,w-10-m.shape[1],36,col);x=np.arange(w);q=(t*1.15-(w-x)/w*2.6)%1;pw=np.exp(-((q-.20)/.075)**2)+.42*np.exp(-((q-.47)/.09)**2);yy=(h-9-26*amp*pw).round().astype(int);P=[np.stack([x,yy],1).astype(np.int32)];cv2.polylines(a,P,False,tuple(int(i*.4) for i in col),3);cv2.polylines(a,P,False,col,1)
    if rw:
        for i in range(3):
            o=12+i*17-int(t*50)%6;cv2.fillPoly(a,[np.array([(o,62),(o+13,52),(o+13,72)],np.int32)],AMB)
    return a
def room(o,t,num,col,amp=1.,rw=0,run=.6,wf=1.):
    """one painted room, lit by the ceiling, by the screen's own colour, by the airfield outside"""
    s=(np.array(col)/255.)*(1.0+.05*math.sin(t*7));im=o['f'].astype(np.float32)*wf+o['s'].astype(np.float32).mean(-1,keepdims=True)*s.astype(np.float32)*.80+o['r'].astype(np.float32)*run;im=u8(im);T=tex(t,num,col,amp=amp,rw=rw);h,w=T.shape[:2]
    A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(o['lcd']));q=cv2.warpPerspective(T,A,(W,H),flags=0);im[o['mlcd']]=q[o['mlcd']]
    if o['mplcd'].any():
        k=o['mplcd'];im[k]=(10,30,40);l=o['plcd'];x0,x1,y0,y1=int(l[:,0].min())+3,int(l[:,0].max())-2,int(l[:,1].min())+3,int(l[:,1].max())-2
        for i,x in enumerate(range(x0,x1,4)):
            if i<2+int(t*2)%4:im[y0:y1,x:x+2][k[y0:y1,x:x+2]]=MINT
    return im
def bedim(t,num,col,**k):
    i=[0,1,2,1][int(t*2.2)%4];return room(BED['bl' if (t+.6)%2.7<.12 else 'b%d'%i],t,num,col,**k)
def hook(t):
    """0: 220. the number falls and the picture closes in, then winds back"""
    f=ss(t,.18,.68)*(1-ss(t,.86,1.16));n=int(round(lp(220,120,f)));col=HOT if n>180 else AMB if n>150 else MINT;im=bedim(t+3,n,col,amp=.55+.45*n/220,rw=.80<t<1.18);z=lp(1.13,1.24,ss(t,0,c['dam']));v,p=view(im,158,lp(212,218,t/2),z);return dim(v,.62*f,cy=190),p
# ------------------------------------------------------------ his face
_nb=u8(room(NUR['n0'],0,220,HOT));_nb=cv2.GaussianBlur(_nb,(0,0),5)[60:380];_nb=cv2.resize(_nb,(W,H),interpolation=cv2.INTER_LINEAR);FBG=u8(np.floor(_nb/255.*13+TB[...,None])/13*255*.80)
_lx=np.clip((np.arange(HEAD.w)-HEAD.w*.30)/(HEAD.w*.45),0,1)[None,:,None];FT=np.array([.80,.86,1.10])*(1-_lx)+np.array([1.08,.86,.74])*_lx
def face(t,cx,cy,z,bg=None,**k):
    """z zoom, looked at point in head millimetres"""
    im=(FBG if bg is None else bg).copy();a=u8(HEAD.draw(**k)*FT);m=HEAD.m;br=1.2*math.sin(t*2.2);x0,y0=(HEAD.w-W)//2,16
    q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);sy=y0-int(round(br));n=min(HEAD.h-sy,H);q[:n]=m[sy:sy+n,x0:x0+W];p[:n]=a[sy:sy+n,x0:x0+W];s=np.roll(np.roll(q,10,1),8,0)&~q;im[s]=(im[s]*.5).astype(np.uint8);e=cv2.dilate(q.astype(np.uint8),np.ones((3,3)))>0;im[e]=(14,8,20);im[q]=p[q]
    f=lambda x,y:(HEAD.px(x,y)[0]-x0,HEAD.px(x,y)[1]-sy);X0,Y0=f(cx,cy);w_,h_=VW/z,VH/z;A=np.float32([[1/z,0,X0-w_/2],[0,1/z,Y0-h_/2]]);v=cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE);return v,(lambda x,y:tuple(int(i) for i in ((f(x,y)[0]-X0)*z+VW/2,(f(x,y)[1]-Y0)*z+VH/2)))
blk=lambda t:.06 if (t+.3)%2.4<.12 else 1.
# ------------------------------------------------------------ the back of his eye
FR=np.hypot(X-150,Y-216);VSF=[(f[...,0]<205)&(f[...,1]<75) for f in ART['fund']]
def fundus(t,k):
    i=int(round(cl(k)*6));im=ART['fund'][i].copy();p=(t*1.2)%1;d=np.hypot(X-150,Y-232);q=(np.abs(d-34-p*150)<8)&VSF[i];im[q]=(240,60,48);sx,sy=150+24*math.sin(t*1.7),222+18*math.cos(t*1.3);g=np.hypot(X-sx,Y-sy);q=TB<.5*np.exp(-(g/75)**2);im[q]=u8(im[q].astype(int)+[24,26,22]);q=(g>100)&(TB<.4);im[q]=(im[q]*.7).astype(np.uint8)
    R=116;o=FR>R;im[o]=(8,8,20);q=(FR>R)&(FR<R+10);im[q]=ramp(np.clip(.5-.36*np.cos(np.arctan2(Y-216,X-150)-.9),0,.99),hx('10142a 2a3254 5a6690 98a6c8 e4ecfa'),.7)[q];im[(np.abs(FR-R)<1.2)|(np.abs(FR-R-10)<1.2)]=(4,4,10);return im
# ------------------------------------------------------------ brain
BY0=58
def _glass():
    S=BRN['skin'];h,w=S['m'].shape;m=np.zeros((H,W),bool);m[BY0:BY0+h]=S['m'];m[BY0+h:]=S['m'][-1];z=np.zeros((H,W),np.float32);z[BY0:BY0+h]=np.where(S['m'],S['z'],S['z'][S['m']].min());z[BY0+h:]=z[BY0+h-1]
    from scipy.ndimage import gaussian_filter as gf
    z=gf(z,1.4);gy,gx=np.gradient(z);nz_=1/np.sqrt(1+(gx**2+gy**2)*1500**2);bg=ramp(np.clip(.24+.11*noise(H,W,26,4)+.34*np.exp(-(((X-150)/120)**2+((Y-220)/150)**2)),0,.99),hx('04121a 08202a 0c303c 14444e 205c62'),.9).astype(np.uint8);im=bg.copy();v=np.clip((1-nz_)**1.3*.62+.12+.10*np.clip((-gx*.6-gy*.7)*1500*nz_,-1,1)+.03*noise(H,W,3,8),0,.99);g=ramp(v,hx('0c2430 143844 24525a 4a7468 8c9468 d4b468 fce0a0'),.9);im[m]=g[m];e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);im[e]=(255,214,130);return bg,im
BBG,GLASS=_glass()
_rr=np.random.default_rng(3);BC_=[(k,_rr.uniform(),_rr.uniform(-1,1)) for k,n in(('ica',26),('mca',22),('m1',9),('m2',9),('m3',9),('m4',9),('m5',9),('m6',10),('m7',6),('m8',5),('p1',9),('p2',6),('p3',6),('a0',4),('a1',4),('a2',4),('a3',4)) for _ in range(n)]
def beads(im,px,trav,flow,stop=None):
    for i,(k,u,o) in enumerate(BC_):
        if (i*.618)%1>flow+.06:continue
        if stop and k in stop:continue
        P=px[k];L=np.hypot(*np.diff(P[:,:2],axis=0).T).sum()+1e-6;q=((u*L+trav)%L)/L*(len(P)-1);j=min(len(P)-2,int(q));f=q-j;x,y,vis=P[j]*(1-f)+P[j+1]*f
        if vis<.6:continue
        x,y=int(x),int(y+BY0)
        if 1<=y<H-2 and 1<=x<W-2:im[y-1:y+2,x-1:x+2]=(120,14,24);im[y-1:y+1,x-1:x+1]=(255,196,150)
def trav(t):return TRV[min(len(TRV)-1,max(0,int(t*30)))]
def flowk(t):
    """1 = right. falls with the pressure, stays right on the slow way down"""
    return float(np.interp(t,[0,c['drops'],c['so']+.10,c['falls']+.35,c['far']+1.2,c['number'],c['steps']-.05,c['steps'],99],[1,1,.95,.30,.18,.16,.16,1,1]))
TRV=np.cumsum([46*(.12+.88*flowk(i/30))/30 for i in range(int(DUR*30)+3)])
def brain(t,i,q=0.,see=0.,glass=False,flow=1.,infarct=0.):
    B=BRN['rot'][i];im=(GLASS if glass else BBG).copy();h=B['m'].shape[0];s=im[BY0:BY0+h];m=B['m'];a=B['im'].copy()
    if not glass:sh=np.roll(np.roll(m,12,0),10,1)&~m;sh[:14]=False;sh[:,:12]=False;s[sh]=(s[sh]*.55).astype(np.uint8)
    tb=TB[:h]
    if q>0 or see>0:
        z=np.maximum(B['zone']/255.*min(1,q*1.15),B['occ']/255.*see*1.1);d=np.floor(np.clip(z*1.25,0,1)*5+tb*.98)/5;d=np.clip(d,0,1)[...,None];g=(a@np.array([.3,.59,.11]))[...,None];a=u8(a*(1-d)+(g*np.array([.40,.46,.74])*.62+np.array([6,8,30]))*d)
    if infarct>0:
        r=np.zeros(m.shape,bool);YY,XX=np.mgrid[0:h,0:W];d=np.clip(1.15-np.hypot((XX-150)/86.,(YY-136)/58.),0,1)*infarct*2.2;k=m&~B['cbl']&(tb<d);g=(a@np.array([.3,.59,.11]))[...,None];b=g*np.array([.62,.60,.84])*.75+np.array([10,8,30]);a[k]=u8(b)[k]
    if glass:
        E=BRN['eye'];s[E['m']]=E['im'][E['m']]
        k=E['c'];ex,ey=int(k[0]),int(k[1]);YY,XX=np.mgrid[0:h,0:W];z=E['m']&(XX>ex+13)&(np.abs(YY-ey)<9);s[z]=(96,58,30);z=E['m']&(XX>ex+15)&(np.abs(YY-ey)<4);s[z]=(12,8,12)
        a=u8(a*.90+np.array([4,10,14]));s[m]=a[m]
    else:s[m]=a[m]
    beads(im,B['px'],trav(t),flow,('mca','m1','m2','m3','m4','m5','m6','m7','m8') if infarct else None);return im
def occ(i):o=BRN['rot'][i]['occ'];k=o>150;ys,xs=np.nonzero(k);return xs.mean(),ys.mean()+BY0
# ------------------------------------------------------------ the artery
def rs(a,f):return cv2.resize(a,(max(3,int(round(a.shape[1]*f))),max(3,int(round(a.shape[0]*f)))),interpolation=0)
RB9=[rs(a,.95) for a in RB[0]];RB7=[rs(a,.72) for a in RB[0]];_r=np.random.default_rng(5);PC=[(_r.uniform(),_r.uniform(-1,1),int(_r.integers(8)),_r.uniform(0,6.28)) for _ in range(44)]
def ringim(t,k,flow=1.,push=0.):
    i=int(round(cl(k)*12));im=ART['ring'][i].copy();kk=i/12;ri=64-30*kk;n=int(15-9*kk)
    for j,(u,o,s,p) in enumerate(PC[:n]):
        if j/n>flow+.1:continue
        z=((u+trav(t)*.0052)%1);r=(ri-9)*math.sqrt((j+.5)/n)*(.72+.28*z);a=j*2.4+p*.1+t*.25;M.spr(im,(RB7 if z<.55 else RB9)[int(s+t*3)%8],150+r*math.cos(a),232+r*math.sin(a))
    if push>0:                                                     # the wall strains outwards, and springs back
        d=np.hypot(X-150,Y-232);b=push*2.6*np.exp(-((d-ri-30)/46)**2);f=np.clip((d-b)/np.maximum(d,1),0,2);im=cv2.remap(im,(150+(X-150)*f).astype(np.float32),(232+(Y-232)*f).astype(np.float32),0,borderMode=cv2.BORDER_REPLICATE)
    return im
def pipeim(t,flow,o=0):
    im=ART['pipe'][o].copy();h=34+5*o
    if flow<.8:q=(np.abs(X-150-3*np.sin(Y/43.)-1.3*np.sin(Y/17.+1))<h-1)&(TB<(1-flow)*.8);im[q]=(im[q]*np.array([.42,.42,.62])).astype(np.uint8)
    n=int(4+30*flow)
    for j,(u,w,s,p) in enumerate(PC[:n]):
        y=H+20-((u*580+trav(t)*3.4*(1-.35*w*w))%580);x=150+3*math.sin(y/43.)+1.3*math.sin(y/17.+1)+w*(h-10)+1.2*math.sin(t*4+p);M.spr(im,RB9[int(s+t*(1+4*flow)+p)%8],x,y)
    return im
# ------------------------------------------------------------ dusk over the airfield
def _sky():
    w=900;y,x=np.mgrid[0:VH,0:w].astype(float);v=np.clip(y/330.,0,1.05);n=noise(VH,w,(26) ,5)+.5*noise(VH,w,11,6);b=np.tile(B8+.5,(VH//8+1,w//8+1))[:VH,:w];p=hx('0a0c2c 12143e 1e1c56 34266e 562f80 803a86 b04c80 dc6a6c f48e58 fcb85a ffde8a');i=np.clip((v*10.2+(b-.5)*.9).astype(int),0,10);im=p[i]
    c_=np.clip(n*.32-.10+.30*np.exp(-((y-215)/50)**2),0,1);k=(c_>b*.55+.02)&(y<300)&(y>90);im[k]=(im[k]*.72+np.array([255,150,120])*.20)[k] if 0 else im[k]*.76+np.array([120,56,84])*.24
    r=np.random.default_rng(4)
    for _ in range(90):X0,Y0=int(r.integers(w)),int(r.integers(150));im[Y0,X0]=(200,206,240) if r.random()<.7 else (255,240,214)
    return u8(im)
SKY=_sky()
def _city():
    w=900;h=90;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);r=np.random.default_rng(12);x=0
    while x<w:
        b=int(r.integers(12,30));t=int(r.integers(18,66));m[h-t:,x:x+b]=True;a[h-t:,x:x+b]=(30,22,60);a[h-t:,x:x+2]=(70,46,96)
        for yy in range(h-t+4,h-3,5):
            for xx in range(x+3,min(w-2,x+b-2),4):
                if r.random()<.42:a[yy:yy+2,xx:xx+2]=(255,206,120) if r.random()<.8 else (150,220,240)
        x+=b+int(r.integers(0,9))
    return a,m
CITY=_city()
def dusk(t,off=0.,y0=306,ground=True):
    o=int(off*.18)%(900-VW);v=SKY[:,o:o+VW].copy();a,m=CITY;o=int(off*.42)%(900-VW);q=v[y0-90:y0];k=m[:,o:o+VW];q[k]=a[:,o:o+VW][k]
    if ground:
        g=v[y0:];yy=np.arange(VH-y0)[:,None]*np.ones((1,VW));g[:]=ramp(np.clip(.30+.0016*yy+.05*noise(VH-y0,VW,(1.2),3),0,.99),hx('0c1022 141a32 1e2644 2c3658 3e4a70'),.9)
    return v
def jet(v,k,x,y,sc=1.,flip=True,rot=0.,t=0.):
    q=PL[k];a,m=(q['im'][:,::-1],q['m'][:,::-1]) if flip else (q['im'],q['m']);h,w=m.shape;A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2;A[1,2]+=y-h/2;aa=cv2.warpAffine(a,A,(VW,VH),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(VW,VH),flags=0)>0;v[mm]=u8(aa[mm]*np.array([1.0,.88,.96]))
    def P(n):px,py=q['pts'][n];px=w-px if flip else px;return A@np.array([px,py,1])
    x,y=P('nose');glowc(v,x+(5 if flip else -5),y,22,(255,240,190),.8)
    for n,cc,ph in(('wl',(255,80,80),0),('tail',(255,255,255),.5)):
        x,y=P(n);x,y=int(x),int(y)
        if 2<x<VW-2 and 2<y<VH-2:v[y-1:y+2,x-1:x+2]=cc if (t*1.1+ph)%1<.5 else tuple(int(i*.55) for i in cc)
    return P
def glowc(v,x,y,R,col,al=.7):
    x,y,R=int(x),int(y),int(R);y0,y1,x0,x1=max(0,y-R),min(VH,y+R),max(0,x-R),min(VW,x+R)
    if y0>=y1 or x0>=x1:return
    d=np.hypot(VXX[y0:y1,x0:x1]-x,VYY[y0:y1,x0:x1]-y)/R;l=np.floor(np.clip(1-d,0,1)**1.6*al*6+TV[y0:y1,x0:x1])/6;q=v[y0:y1,x0:x1];q[:]=u8(q*(1-.3*l[...,None])+l[...,None]*np.array(col)*.8)
STP=[(0,0),(70,0),(84,30),(150,30),(164,60),(230,60),(244,90),(330,90)]
def steps(t):
    q=t-c['steps'];off=60*q+40;v=dusk(t,off*2);s=lambda x:float(np.interp(x,[70,84,150,164,230,244],[0,30,30,60,60,90]))
    w=18+ q*150;sx=lambda x:int(x-w*.55+60);yb=150                       # stair of light the plane rides down
    for i,(x0,x1,y) in enumerate(((-60,77,0),(77,157,30),(157,237,60),(237,420,90))):
        a,b=sx(x0*1.0),sx(x1*1.0);yy=yb+int(y*1.15)+44
        cv2.rectangle(v,(a,yy),(b,yy+9),(14,12,40),-1);v[max(0,yy):yy+7,max(0,a+1):max(0,b)]=(214,140,60);v[yy:yy+2,max(0,a+1):max(0,b)]=(255,226,150);v[yy+10:yy+13,max(0,a+3):max(0,b+3)]=(v[yy+10:yy+13,max(0,a+3):max(0,b+3)]*.5).astype(np.uint8)
        for xx in range(a+6,b,12):
            if 0<=xx<VW-2:v[yy+3:yy+5,xx:xx+2]=(255,250,226)
    y=yb+s(w)*1.15;jet(v,'app',sx(w),y-2+1.2*math.sin(t*3),.80,rot=-4 if 0 else -2,t=t);return v
def chart(t):
    """first a fifth to a quarter, then a long easy slope"""
    v=dusk(t,300+t*26,y0=344);a=c['take'];X0,X1=34,150;y0,y1=136,222;k1=ss(t,a+.35,c['first']+.75);k2=ss(t,c['then'],c['torn']+.3);f=lambda x:float(np.interp(x,[0,X0,X0+34,X0+44,X0+76,X0+86,X1,X1+140],[y0,y0,y0+6,y0+42,y0+48,y1-4,y1,y1+26]))
    k=ss(t,a+.05,a+.3)
    if k>0:                                                              # the zone of the first hours
        yy=int(lp(330,112,k));z=v[yy:330,X0:X1];z[TV[yy:330,X0:X1]<.42]=(66,206,172);v[yy:330,X0-1:X0+1]=(150,250,214);v[yy:330,X1-1:X1+1]=(150,250,214)
    for x in range(8,VW-6,8):v[y0-1:y0+1,x:x+4]=(240,196,210)
    P=np.array([(x,f(x)) for x in range(-4,VW+4,2)]).round().astype(np.int32);cv2.polylines(v,[P+np.array([0,2])],False,(12,10,34),7);cv2.polylines(v,[P],False,(206,120,60),5);cv2.polylines(v,[P+np.array([0,-1])],False,(255,226,150),2)
    x=lp(6,X1,k1)+46*k2;y=f(x);jet(v,'app',x,y-20+1.0*math.sin(t*3),.56,rot=-3,t=t)
    if t>c['fifth']:
        q=ss(t,c['fifth'],c['fifth']+.3);xb=X1+13;cv2.line(v,(xb,y0),(xb,int(lp(y0,y1,q))),(20,14,34),5);cv2.line(v,(xb,y0),(xb,int(lp(y0,y1,q))),MINT,2);cv2.line(v,(xb-4,y0),(xb+4,y0),MINT,2)
        if q>.9:arrow(v,xb,y1-9,0,1,MINT,.7);boxt(v,xb+9,y0-45,'-20 TO','25%',MINT)
    if t>c['first']+.2:boxt(v,X0+6,300,'1 TO 2 HOURS',None,AMB,small=True)
    return v
def boxt(v,x,y,a,b,col,small=False):
    f=VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(a,font=f))+12;h=58 if b else 32;x=min(x,VW-w-4);v[y+3:y+h+3,x+3:x+w+3]=(6,6,16);v[y-1:y+h+1,x-1:x+w+1]=(8,8,18);v[y:y+h,x:x+w]=(18,24,52);v[y:y+2,x:x+w]=col;txt(v,(x+6,y+16),a,f,col,'lm')
    if b:txt(v,(x+6,y+42),b,f,col,'lm')
def runway(t,q):
    """what the pilot sees: the strip of lights, and four lamps that say you are on the right slope"""
    v=dusk(t,600,y0=196);g=v[196:];hy=196+2.0*math.sin(t*1.3);cx=VW/2+3*math.sin(t*.9);z=1.;w0=8+3*q;w1=150+40*q;P=np.array([(cx-w0,hy+4),(cx+w0,hy+4),(cx+w1,VH),(cx-w1,VH)]).round().astype(np.int32);cv2.fillPoly(v,[P],(26,28,50));e=lambda s,d:(cx+s*(w0+(w1-w0)*d),hy+4+(VH-hy-4)*d)
    for i in range(15):
        d=(((i+(t*2.2)%1)/15)**2.1)
        for s in(-1.,1.):
            x,y=e(s,d);r=max(1,int(1+4*d));glowc(v,x,y,4+18*d,(255,190,90),.55);cv2.circle(v,(int(x),int(y)),r,(255,236,180),-1)
        x,y=e(0,d);h=max(1,int(16*d));cv2.rectangle(v,(int(x-1-3*d),int(y)),(int(x+1+3*d),int(y+h)),(214,216,232),-1)
    for i in range(4):x,y=cx-92+i*17,252;cc=(255,255,244) if i<2 else (255,60,60);cv2.rectangle(v,(x.__int__()-1,y+4),(int(x)+1,y+12),(30,34,60),-1);glowc(v,x,y,13,cc,.8);cv2.circle(v,(int(x),y),4,(16,14,30),-1);cv2.circle(v,(int(x),y),3,cc,-1)
    # window posts
    for s in(0,1):q_=np.array([(-1,-1),(20,-1),(5,VH),(-1,VH)]) if s==0 else np.array([(VW,-1),(VW-20,-1),(VW-6,VH),(VW,VH)]);cv2.fillPoly(v,[q_.astype(np.int32)],(20,22,44));cv2.polylines(v,[q_.astype(np.int32)],True,(92,96,140),1)
    return v
def landing(t):
    q=t-c['land'];td=c['plane']-c['land']-.12;off=900+q*330-60*max(0,q-td)**2;v=dusk(t,off*.7,y0=268);v[268:272]=(214,140,90);g=v[290:];yy,xx=np.mgrid[290:VH,0:VW];b=ramp(np.clip(.42+.0007*(yy-290)+.05*np.sin(((xx+off)//3)*2.1+yy)*.6,0,.99),hx('14162c 1e2240 2a3054 3a426a 525c86'),.8);g[:]=b;v[288:291]=(120,126,170)
    for i in range(12):
        x=int((i*60-off*1.0)%720)-40
        if -40<x<VW+10:cv2.rectangle(v,(x,356),(x+34,362),(206,210,232),-1)
        x=int((i*45-off*.9)%540)-20
        if -5<x<VW+5:glowc(v,x,294,14,(255,190,90),.6);cv2.circle(v,(x,293),2,(255,244,200),-1)
    k=cl(q/td);y=lp(206,299,1-(1-k)**2);rot=lp(3,0,ss(q,td+.05,td+.5));w=VW/2+6+8*q
    sh=(((VXX-w-4)/96.)**2+((VYY-330)/(5+3*k))**2<1)&(TV<.30+.45*k);v[sh]=(v[sh]*.42).astype(np.uint8)
    P=jet(v,'flare' if q<td+.10 else 'app2' if q<td+.32 else 'roll',w,y+4*math.exp(-9*max(0,q-td))*(q>td),1.02,t=t)
    if q>td:
        p=(q-td);r=np.random.default_rng(3);x0,y0=P('main')
        for i in range(26):
            a=p*r.uniform(.8,1.5);x=x0-a*170*r.uniform(.5,1.1);yy=y0+3-22*a*r.uniform(.2,1.2);R=int((3+15*a)*r.uniform(.6,1.1));
            if a<1.1 and R>0:m=((VXX-x)**2+(VYY-yy)**2<R*R)&(TV<.85-.75*a);v[m]=(206,204,226) if i%3 else (244,238,246)
    return v
# ------------------------------------------------------------ the pump
for _i in range(9):
    _a=PMP[_i]['im'].astype(float);_k=(_a[...,1]>_a[...,0]+14)&(_a[...,2]>_a[...,0]+8);_g=_a@np.array([.3,.59,.11]);_a[_k]=(_g[...,None]*np.array([1.30,1.22,1.30])+np.array([6,4,14]))[_k];PMP[_i]['pale']=u8(_a*np.array([.92,.92,1.02]))
def pumpim(t,k,t0,hand=True):
    i=int(round(cl(k)*8));o=PMP[i];im=u8(FBG*.62);m=o['m'];s=np.roll(np.roll(m,14,1),12,0)&~m;im[s]=(im[s]*.5).astype(np.uint8);a=o['pale'];im[m]=a[m]
    k_=PMP['mch'];ys,xs=np.nonzero(k_);cx=xs.mean();y0,y1=ys.min(),ys.max();g=k_&(np.abs(X-cx)<14)&(Y>y0+4)&(Y<y1-4);im[g]=u8(np.array([40,92,130])+(X[g]<cx-6)[:,None]*np.array([60,60,50]));g2=g&(Y>y1-24);im[g2]=u8(np.array([110,190,226])+(X[g2]<cx-6)[:,None]*np.array([50,40,26]))
    per=lp(.75,.16,k);p=((t-t0)/per)%1;yy=lp(y0+6,y1-24,p**1.7);cv2.circle(im,(int(cx),int(yy)),3,(190,236,255),-1);cv2.circle(im,(int(cx)-1,int(yy)-1),1,(255,255,255),-1)
    q=PMP['lcd'];w,h=150,60;T=np.zeros((h,w,3),np.uint8);T[:]=(8,26,40);col=HOT if k>.85 else AMB if k>.6 else MINT;txt(T,(8,4),'DRIP RATE',SK,(150,200,214))
    for j in range(9):T[52-(8+4*j):52,9+j*15:9+j*15+11]=(24,50,66) if j>k*8.01 else col
    A=cv2.getPerspectiveTransform(np.float32([(0,0),(w,0),(w,h),(0,h)]),np.float32(q));z=cv2.warpPerspective(T,A,(W,H),flags=0);im[PMP['mlcd']]=z[PMP['mlcd']]
    if hand:
        d=HND[3];a,m=d['im'],d['m'];h,w=m.shape;kx,ky=PMP['knob'];enter=ss(t,t0,t0+.28);A=cv2.getRotationMatrix2D((198,86),lp(16,-14,k),1.12);A[0,2]+=kx+4-198+(1-enter)*190;A[1,2]+=ky+4-86+(1-enter)*70;a=cv2.warpAffine(a,A,(W,H),flags=0);mm=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;s=np.roll(np.roll(mm,8,1),9,0)&~mm;im[s]=(im[s]*.55).astype(np.uint8);im[cv2.dilate(mm.astype(np.uint8),np.ones((3,3)))>0]=(10,12,30);im[mm]=u8(a[mm]*np.array([.94,.96,1.03]))
    return im
def calpage(v,t,t0,t1,x=196,y=106):
    """years tear away, without a number"""
    if not t0<=t<=t1:return
    yy=int(lp(-70,y,ss(t,t0,t0+.16)));p=((t-t0)*3.1)%1;w,h=58,60
    def page(a,ox,oy,sk):
        q=np.zeros((h,w,3),np.uint8);q[:]=(244,238,222);q[:15]=(214,58,66);txt(q,(w//2,8),'YEAR',SK,(255,240,230),'mm')
        for i in range(4):
            for j in range(3):q[21+j*13:29+j*13,6+i*12:15+i*12]=(196,188,186) if (i+j+a)%5 else (120,140,180)
        A=np.float32([[1,sk,ox],[0,1-abs(sk)*.5,oy]]);return cv2.warpAffine(q,A,(VW,VH),flags=0),cv2.warpAffine(np.ones((h,w),np.uint8),A,(VW,VH),flags=0)>0
    if yy>0:v[yy+4:yy+h+4,x+4:x+w+4]=(8,6,16);v[max(0,yy-2):yy+h+2,x-2:x+w+2]=(20,14,30)
    n=int((t-t0)*3.1);a,m=page(n+1,x,yy,0);v[m]=a[m];a,m=page(n,x+p*60,yy+p*p*50-p*14,.7*p)
    if p<.85:e=cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0;v[e]=(20,14,30);v[m]=a[m]
def rock(v,x,y,a):
    r=np.random.default_rng(9);n=9;an=np.arange(n)/n*6.283+r.uniform(-.2,.2,n)+a;R=26*r.uniform(.78,1.08,n);P=np.stack([x+R*np.cos(an)*1.1,y+R*np.sin(an)],1);c_=np.array([x+3*math.cos(a+1),y+3*math.sin(a+1)]);p=hx('24243a 3a3c56 565a76 787e98 a0a6bc ccd2e0');cv2.fillPoly(v,[(c_+(P-c_)*1.10).round().astype(np.int32)],(10,8,20))
    for i in range(n):
        A,B=P[i],P[(i+1)%n];m=(A+B)/2-c_;m=m/(np.hypot(*m)+1e-6);l=.5+.5*(-m[0]*.6-m[1]*.8);cv2.fillPoly(v,[np.array([c_,A,B]).round().astype(np.int32)],tuple(int(q) for q in p[int(cl(l)*4.9)]))
    k=(np.hypot(VXX-x,VYY-y)<22)&(TV<.16);v[k]=(v[k]*.7).astype(np.uint8)
def stone(v,t,t0):
    q=t-t0
    if q<0:return
    y=70+620*q*q+60*q
    if y>VH+30:return
    for i in range(5):cv2.line(v,(218+i*9,int(y-34-13*(i%3))),(218+i*9,int(y-70-22*(i%2)-90*q)),(150,166,210),1)
    rock(v,236,y,q*2.4)
# ============================================================ the film
CP={'r':MINT}
def frame(t):
    t=float(t)
    if t<c['dam']:
        v,p=hook(t);LB(v,t,.05,c['dam']-.03,'HIS PRESSURE','IS 220',None,RED)
    elif t<c['why']:
        a=c['dam'];q=t-a
        if q<.42:v,p=face(t,lp(-8,-36.5,ss(q,0,.40)),lp(785,808,ss(q,0,.40)),lp(1.35,4.6,ss(q,.0,.42)**1.4),open=(1.1,1.1),worry=.6,brow=(.3,.3))
        else:im=fundus(t,ss(q,.62,1.15));v,p=view(im,150,226+2*math.sin(q*2),lp(1.10,1.17,ss(q,.42,1.6)))
        LB(v,t,a+.10,c['why']-.03,"IT'S DAMAGING",'HIS EYES',None,RED)
        if q<.42:v=mosaic(v,ss(q,.30,.42)) if q>.30 else v
    elif t<c['look']:
        a=c['why'];q=t-a;v,p=face(t,2,770,lp(1.13,1.30,ss(q,0,2.4)),open=(1.1*blk(t),)*2,gaze=(1.6*math.sin(q*1.3),0.),worry=.9,brow=(.45,.45));v=dim(v,.60*ss(t,c['blind'],c['look']-.05),cy=200);LB(v,t,a+.06,c['look']-.03,'WHY CAN FIXING IT','FAST BLIND HIM?',None,RED)
    elif t<c['years']:
        a=c['look'];E=BRN['eye']['c'];q=t-a;im=brain(t,0,glass=True);cx,cy,z=keys(t,[(a,(E[0]-8,E[1]+BY0,3.3)),(a+.22,(E[0]-14,E[1]+BY0,3.2)),(a+.95,(166,215,1.85)),(c['years'],(150,226,1.20))]);v,p=view(im,cx,cy,z);LB(v,t,a+.30,c['years']-.03,'THE ARTERIES','IN HIS BRAIN',tuple(int(i) for i in p(168,238)) if t>a+1.0 else None,RED)
    elif t<c['kept']:
        a=c['years'];k=.42*ss(t,c['grew']+.1,c['thick']+.05)+.33*ss(t,c['thick']+.05,c['learn']-.0)+.25*ss(t,c['tight']-.15,c['tight']+.25);im=ringim(t,k);v,p=view(im,150,lp(236,232,ss(t,a,a+1)),lp(1.72,1.14,ss(t,a,a+.45)) if t<a+.5 else lp(1.14,1.26,ss(t,c['grew'],c['kept'])))
        gauges(v,t,a+.12,lp(.74,.93,ss(t,a+.3,c['high']+.1)),.53);calpage(v,t,a+.35,c['tight']-.35)
        if t>c['tight']-.12:
            s=ss(t,c['tight']-.12,c['tight']+.2)
            for i in range(4):an=math.pi/4+i*math.pi/2;x,y=p(150+math.cos(an)*lp(112,86,s),232+math.sin(an)*lp(112,86,s));arrow(v,x,y,-math.cos(an),-math.sin(an))
        LB(v,t,a+.12,c['grew']-.03,'FOR YEARS','PRESSURE IS HIGH',None,RED);LB(v,t,c['grew']+.02,c['learn']-.03,'SO THEY GREW','THICK',None,RED);LB(v,t,c['learn']+.05,c['kept']-.03,'AND LEARNED','TO STAY TIGHT',None,RED)
    elif t<c['now']:
        a=c['kept'];v,p=view(pipeim(t,1.),150,lp(290,236,ss(t,a,c['now'])),1.14);gauges(v,t,a-9,.93,.53);LB(v,t,a+.10,c['now']-.03,'THAT KEPT THE','FLOW JUST RIGHT',None,(20,150,138))
        if t>c['right']:q=ss(t,c['right'],c['right']+.2);cv2.rectangle(v,(134,23),(259,87),(18,60,50),4);cv2.rectangle(v,(134,23),(259,87),MINT,2)
    elif t<c['drops']:
        a=c['now'];k=lp(.12,1,ss(t,a+.40,c['hour']+.05));v,p=view(pumpim(t,k,a),150,lp(290,300,ss(t,a,a+2)),lp(1.12,1.22,ss(t,a,c['drops'])));q=t-c['normal']-.02
        if q>0:b=card(v,q,'NORMAL','IN AN HOUR',34);cross(v,t-c['hour']-.02,*b)
    elif t<c['but']:
        a=c['drops'];f=ss(t,a+.30,c['stone']+.32);n=int(round(lp(220,120,f)));col=HOT if n>180 else AMB if n>150 else MINT;im=bedim(t,n,col,amp=lp(1,.55,f));sh=shake(t-c['stone']-.36,4);v,p=view(im,158+sh[0],lp(206,216,f)+sh[1],1.18);stone(v,t,c['stone']-.18);LB(v,t,a+.10,c['but']-.03,'DOWN','LIKE A STONE',None,RED)
    elif t<c['so']:
        a=c['but'];s=max(0,math.sin((t-c['cant'])*9.5))*ss(t,c['cant']-.05,c['cant']+.1);im=ringim(t,1.,flow=lp(1,.6,ss(t,a,c['so'])),push=s);v,p=view(im,150,232,lp(1.18,1.32,ss(t,a,c['so'])));gauges(v,t,a-9,.34,lp(.53,.44,ss(t,a+.6,c['so'])))
        if t>c['cant']-.05:
            for i in range(4):an=math.pi/4+i*math.pi/2;r=62+9*s;x,y=p(150+math.cos(an)*r,232+math.sin(an)*r);arrow(v,x,y,math.cos(an),math.sin(an),ICE)
        LB(v,t,a+.10,c['so']-.03,'THOSE ARTERIES',"CAN'T RELAX FAST",None,RED)
    elif t<c['far']:
        a=c['so'];f=flowk(t);v,p=view(pipeim(t,f),150,240,1.14);gauges(v,t,a-9,.34,.03+.50*f);LB(v,t,a+.10,c['far']-.02,'SO THE FLOW','FALLS WITH IT',None,RED)
    elif t<c['number']:
        a=c['far'];r=ss(t,c['one']-.05,c['where']+.15);i=int(round(r*15));q=ss(t,a+.45,c['dry']+.45);s=ss(t,c['where']-.1,c['where']+.55);im=brain(t,i,q=q,see=s,flow=.22);sh=.3*math.sin(t*2);v,p=view(im,150+sh,lp(232,226,r),lp(1.14,1.30,r));gauges(v,t,a-9,.34,.13)
        o=occ(i);
        if s>0 and t>c['where']+.1:ringp(v,*p(*o),t,AMB,30,46,.8)
        LB(v,t,a+.10,c['one']-.03,'THE FAR EDGES','RUN DRY FIRST',tuple(int(j) for j in p(74,150)) if t>c['dry']-.3 else None,RED);LB(v,t,c['one']+.10,c['number']-.03,'THIS EDGE IS','WHERE HE SEES',tuple(int(j) for j in p(*o)) if t>c['where'] else None,(214,150,30))
    elif t<c['who']:
        a=c['number'];col=MINT;im=bedim(t,120,col,amp=.6) if t<c['says']-.06 else room(BED['g%d'%(int((t-c['says'])*3.4)%2)],t,120,col,amp=.6);v,p=view(im,lp(160,150,ss(t,c['says']-.2,c['says']+.1)),lp(204,232,ss(t,c['says']-.2,c['says']+.1)),lp(1.26,1.15,ss(t,c['says']-.2,c['says']+.1)))
        if t<c['says']-.1:
            for i,(x,y) in enumerate(((52,96),(218,82),(230,196),(42,206),(140,60))):
                h=2+5*abs(math.sin(t*5+i*1.7));x,y=int(x),int(y);cv2.line(v,(int(x-h),y),(int(x+h),y),(255,255,230),1);cv2.line(v,(x,int(y-h)),(x,int(y+h)),(255,255,230),1);v[y-1:y+2,x-1:x+2]=(255,255,255)
        LB(v,t,a+.08,c['says']-.08,'THE NUMBER','LOOKS BEAUTIFUL',None,(20,150,138))
    elif t<c['steps']:
        a=c['who'];q=t-a;g=(6*math.sin(q*2.6),1.5+math.sin(q*3.1));v,p=face(t,0,797,1.13,open=(1.16*blk(t+.9),)*2,gaze=g,worry=1.,brow=(.6,.6),mouth=.35 if (q*4)%1<.5 and t<c['steps']-.5 else .05);k=ss(q,-.15,1.15)
        w,h=118,96;x,y=(VW-w)//2,28;s=cv2.resize(ROOMV,(w,h),interpolation=cv2.INTER_AREA);d=np.hypot((np.arange(w)-w/2)[None]/w*1.7,(np.arange(h)-h/2)[:,None]/h*1.7);b=np.clip((d-(1.15-1.5*k))/.5,0,1);b=np.floor(b*7+TV[:h,:w])/7;s=u8(s*(1-.95*np.clip(b,0,1))[...,None]+np.array([4,3,12])*np.clip(b,0,1)[...,None]);v[y+4:y+h+4,x+4:x+w+4]=(6,6,14);v[y-3:y+h+17,x-3:x+w+3]=(16,14,30);v[y+h+1:y+h+3,x:x+w]=AMB;v[y:y+h,x:x+w]=s;txt(v,(VW//2,y+h+10),'WHAT HE SEES',SK,(255,226,160),'mm')
        LB(v,t,a+.05,c['steps']-.03,'WHO TURNED OFF','THE LIGHTS?',None,RED)
    elif t<c['icu']:
        v=steps(t);gauges(v,t,c['steps']+.05,.90-.12*ss(t,c['steps']+.3,c['icu']),.53);LB(v,t,c['steps']+.06,c['icu']-.03,'SO GO DOWN','IN STEPS',None,(20,150,138))
    elif t<c['drip']:
        a=c['icu'];im=room(NUR['n%d'%(int(t*2)%2)],t,220,AMB,amp=.95);v,p=view(im,lp(140,156,ss(t,a,a+1)),lp(240,226,ss(t,a,a+1)),1.115);LB(v,t,a+.06,c['drip']-.03,'INTENSIVE','CARE',None,(20,150,138))
    elif t<c['take']:
        a=c['drip'];k=float(np.interp(t,[a,c['turn']-.05,c['turn']+.22,c['turn']+.40,c['down2']+.30,99],[.38,.38,.68,.68,.30,.30]));v,p=view(pumpim(t,k,a),150,300,lp(1.20,1.12,ss(t,a,a+1.5)));LB(v,t,a+.10,c['take']-.03,'A DRIP YOU CAN','TURN UP AND DOWN',None,(20,150,138),40)
        if t>c['turn']-.05:up=t<c['down2']-.1;arrow(v,232,250 if up else 262,0,-1 if up else 1,MINT if up else AMB,1.7)
    elif t<c['torn']:
        v=chart(t);k=ss(t,c['take']+.35,c['first']+.75);gauges(v,t,c['take']+.02,.90-.22*k-.10*ss(t,c['then'],c['torn']+.3),.53,num='MEAN');LB(v,t,c['take']+.10,c['first']-.03,'OFF COMES A FIFTH','TO A QUARTER',None,(20,150,138));LB(v,t,c['first']+.05,c['then']-.02,'IN THE FIRST HOUR','OR TWO',None,(20,150,138));LB(v,t,c['then']+.03,c['torn']-.03,'THEN SLOWLY','',None,(20,150,138))
    elif t<c['stroke']:
        a=c['torn'];im=HBG.copy();heart(im,t,'beat',dx=-14,dy=-34);v,p=view(im,161,216,lp(1.11,1.16,ss(t,a,a+1.4)));q=ss(t,a+.12,a+.42);k=ss(t,a+.45,a+1.0);T=ART['torn'][int(round(k*6))].copy()
        for j,(u,w,s_,ph) in enumerate(PC[:30]):
            y=H+20-((u*580+t*330)%580);x=150+w*44-(k*20*math.exp(-((y-250)/95)**2) if w>.3 else 0);M.spr(T,RB9[int(s_+t*6)%8],x,y)
        for j in range(int(7*k)):y=316-((j*31+t*90)%150);M.spr(T,RB7[j%8],206+3*math.sin(y),y) if y>170 else None
        ax,ay=[int(i) for i in p(130,120)];R=int(66*q);lx,ly=192,250
        if R>6:
            cv2.line(v,(ax,ay),(lx-20,ly-R+12),(20,14,30),4);cv2.line(v,(ax,ay),(lx-20,ly-R+12),WHT,1);ringp(v,ax,ay,t,AMB,8,18);s=T[ly-R+12:ly+R+12,175-R:175+R];d=np.hypot(*np.mgrid[-R:R,-R:R]);y0,x0=ly-R,lx-R;w_=min(2*R,VW-x0);z=v[y0:y0+2*R,x0:x0+w_];m=(d<R)[:,:w_];m2=(d<R)[:,:w_];z[m]=s[:,:w_][m];cv2.circle(v,(lx,ly),R,(16,12,26),6);cv2.circle(v,(lx,ly),R,(236,228,214),3)
        LB(v,t,a+.08,c['stroke']-.03,'A TORN AORTA','GOES FASTER',None,RED)
    elif t<c['nott']:
        a=c['stroke'];im=brain(t,0,infarct=ss(t,a+.10,a+.8));v,p=view(im,150,228,lp(1.32,1.16,ss(t,a,a+1.5)));x,y=[int(i) for i in p(184,248)];M.blob(v,x,y,8,7,hx('1a0208 3e0812 6a1420 962a30 c4544c'),(12,2,10),4);ringp(v,x,y,t,AMB,11,26);LB(v,t,a+.08,c['nott']-.03,'A STROKE HAS','ITS OWN RULES',None,RED)
    elif t<c['land']:
        a=c['nott'];v=runway(t,ss(t,a,c['land']));q=t-c['norm2']
        if q>0:b=card(v,q,'NORMAL','TONIGHT',70);cross(v,t-c['ton'],*b)
        LB(v,t,a+.08,c['land']-.03,"YOU'RE NOT",'CHASING NORMAL',None,RED)
    elif t<LOOP:
        v=landing(t);LB(v,t,c['land']+.08,LOOP-.02,"YOU'RE LANDING",'A PLANE',None,(20,150,138),70)
    else:v,p=view(bedim(t-DUR+3,220,HOT),158,212,1.13)
    return cuts(v,t,C,CUTS)
ROOMV=u8(room(NUR['n0'],1.,120,MINT)[70:314]);HBG=ramp(np.clip(.26+.10*noise(H,W,26,4)+.40*np.exp(-(((X-120)/110)**2+((Y-200)/130)**2)),0,.99),hx('0c0820 180e32 281848 3c2660 56387a'),.9).astype(np.uint8)
if __name__=='__main__':main('toofastdown',frame,DUR,sys.argv)
