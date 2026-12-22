from kit import *
import kit
from functools import lru_cache
D_='/home/claude/px/vid/appendix/';LD=lambda n:pickle.load(open(D_+n+'.pkl','rb'))
C,DUR=cues('appendix',dict(but=('but his',0,-.06),down=('down here',0,-.05),why=('so why',0,-.08),look=('look inside',0,-.08),tube=('a small',0,-.05),way=('with one',0,-.08),block=('block it',0,-.08),swell=('it swells',0,-.05),stretch=('it stretches',0,-.08),shout=('and its',0,-.05),dont=('but they',0,-.06),plug=('they plug',0,-.08),ten=('t10',0,-.02),same=('the same',0,-.08),brain=('so the',0,-.08),here=('it hurts',0,-.08),hours=('hours later',0,-.08),touch=('touches the',0,-.02),wall=('and that',0,-.05),sharp=('sharp ones',0,-.03),know=('they know',0,-.06),now=('now he',0,-.08),right=('right here',0,-.08),cough=('and it',1,-.05),coughs=('he coughs',0,.0),so=('so did',0,-.08),no=('no it',0,-.03),never=('it never',0,-.06),nerve=('a different',0,-.08),took=('took over',0,-.04),wait=('and dont',0,-.08),day=('after a',0,-.08),burst=('bursting climbs',0,-.05),vague=('vague',0,-.08),then=('then sharp',0,-.08),samea=('same appendix',0,-.06)),tail=1.35)
DM=np.tile(B8+.5,(66,38))[:H,:W]
# ------------------------------------------------ baked parts
TO,BE,CL,CB,SP,CO_,HS,HB_,HC,CD,HD=[LD(n) for n in('torso','belly','close','close_bg','spine','column','hskin','hbrain','hcol','cord','hands')]
NV=(148,307);PR=(93,343);AP=(107,378)
lum=lambda a:(a.astype(float)@np.array([.3,.59,.11]))/255
def tint(im,k,c,a):im[k]=np.clip(im[k]*(1-a)+np.array(c)*a,0,255).astype(np.uint8)
def glow(im,x,y,r,c,a,mask=None,pw=1.):
    """dithered light pool"""
    x0,x1,y0,y1=int(max(0,x-r)),int(min(W,x+r+1)),int(max(0,y-r)),int(min(H,y+r+1))
    if x1<=x0 or y1<=y0:return
    d=np.hypot(X_[y0:y1,x0:x1]-x,Y_[y0:y1,x0:x1]-y)/r;k=(np.clip(1-d,0,1)**pw*a>DM[y0:y1,x0:x1]*.9)
    if mask is not None:k&=mask[y0:y1,x0:x1]
    s=im[y0:y1,x0:x1];s[k]=np.clip(s[k]*.45+np.array(c)*.62,0,255).astype(np.uint8)
# shorts: calm the middle
_s=TO['shorts'];_l=cv2.GaussianBlur(np.where(_s,lum(TO['im']),.28).astype(np.float32),(0,0),13);_k=_s&(Y_>424);_v=np.clip(.06+1.15*_l+.05*np.sin((X_-150)*.16+np.abs(X_-150)*.02*np.sin(Y_*.06)*3)-.10*np.exp(-((X_-150)/3.)**2)+.02*noise(H,W,2,8),0,.99)
TO['im'][_k]=ramp(_v,hx('06222a 0c3a42 12555c 1a7474 28938e 48b2a6 7accbc'),.8)[_k]
ROOMB=bgd('0a0f1a 101a2a 16263a 1e344c 28455f',3,(150,230,150))
def _breath():
    o=[]
    for i in range(12):
        b=.5-.5*math.cos(2*math.pi*i/12);w=np.exp(-((Y_-190)/150)**2);mx=(150+(X_-150)/(1+.016*b*w)).astype(np.float32);my=(Y_+2.0*b*w).astype(np.float32)
        a=cv2.remap(TO['im'],mx,my,0,borderMode=cv2.BORDER_REPLICATE);m=cv2.remap(TO['m'].astype(np.uint8),mx,my,0,borderMode=cv2.BORDER_REPLICATE)>0;im=ROOMB.copy()
        s=np.roll(np.roll(m,7,1),5,0)&~m;im[s]=(im[s]*.45).astype(np.uint8);im[m]=a[m];o.append((im,m))
    return o
BR=_breath()
# cavity behind the bowel
_n=noise(H,W,9,4);_n2=noise(H,W,3,6);CAV=ramp(np.clip(.34+.12*_n+.07*_n2-.25*np.hypot((X_-150)/190,(Y_-290)/230),0,.99),hx('16040a 280810 3c0f18 541a20 70282a 8c3c34'),.9)
_f=(_n+.5*_n2)>1.05;CAV[_f]=ramp(np.clip(.5+.15*_n2,0,.99),hx('5a2c14 7e4820 a86c34 c89454'),.9)[_f]
r_=np.random.default_rng(12)
for i in range(16):
    a=r_.uniform(0,6.28);p=np.array([150+30*math.cos(a),300+30*math.sin(a)]);q=[p.copy()]
    for j in range(12):a+=r_.normal(0,.22);p=p+9*np.array([math.cos(a),math.sin(a)]);q.append(p.copy())
    q=[np.round(q).astype(np.int32)];cv2.polylines(CAV,q,False,(40,6,14),3);cv2.polylines(CAV,q,False,(150,40,44) if i%2 else (70,70,130),1)
BC=CAV.copy();_m=BE['m'];_o=np.roll(np.roll(_m,5,1),7,0)&~_m;BC[_o]=(BC[_o]*.4).astype(np.uint8);BC[_m]=BE['im'][_m];APM=(BE['pid']==0)
_e=(np.abs((X_-146)/113)**2.4+np.abs((Y_-288)/112)**2.4)**(1/2.4);_e=_e+.012*np.sin(np.arctan2(Y_-288,X_-146)*7+1)+.008*np.sin(np.arctan2(Y_-288,X_-146)*13)
def _win():
    im=np.zeros((H,W,3),np.uint8);d=(_e-1)*112;ins=d<0;im[ins]=BC[ins];sh=ins&(d>-13)&((X_-146)*.6+(Y_-288)<0)&(DM<1+d/13);im[sh]=(im[sh]*.35).astype(np.uint8);lit=((X_-146)*.55+(Y_-288))/130
    for a,b,p in((0,2.2,'5a0c14 8c1e22 c04438 e07a5c'),(2.2,6.2,'8a5418 b8842c dcb455 f4dc94'),(6.2,8.2,'a4553a cc7c58 eeb088 fddcbc')):
        k=(d>=a)&(d<b);im[k]=hx(p)[np.clip(np.floor((.5+.42*lit[k]+(DM[k]-.5)*.35)*4),0,3).astype(int)]
    k=((d>=-1)&(d<0))|((d>=8.2)&(d<9.2));im[k]=(28,6,12);return im,d<9.2
WIN,WM=_win();WO=np.hypot(X_-107,Y_-372)/230
def window(im,w,app=0.,t=0.):
    """the skin dissolves away from over the appendix outwards ; w 0..1"""
    if w<=0:return
    k=WM if w>=1 else WM&(DM*.55+WO*.95<w*1.62);im[k]=WIN[k]
    if app>0:k=k&APM;p=.5+.5*math.sin(t*7);im[k]=np.clip(im[k]*(1.05+.35*p*app)+np.array([34,8,0])*app*p,0,255).astype(np.uint8)
def torso(t,win=0.,app=0.,jerk=0.):
    ph=(t*.30)%1;a,m=BR[int(ph*12)%12];im=a.copy();window(im,win,app,t);return im,m
def ring(im,x,y,t,kind,a=1.,m=None):
    if kind=='vague':       # wide, wandering, soft
        x+=5*math.sin(t*1.3);y+=4*math.cos(t*1.7);glow(im,x,y,84+6*math.sin(t*4),(236,44,40),.85*a,m,.8)
        for j in range(3):
            q=(t*.75+j/3)%1;R=16+78*q;d=np.hypot(X_-x+3*np.sin(Y_*.13+t*2),(Y_-y)*1.1);k=(np.abs(d-R)<4.4-2.4*q)&(DM<(1-q*.8)*a)
            if m is not None:k&=m
            im[k]=(226,40,44)
    else:                   # tight, exact
        p=(t*2.6)%1;glow(im,x,y,24,(250,40,40),1.0*a,m,.7)
        for R,c in((5,(255,250,236)),(6,(196,20,36)),(int(8+13*p),(255,70,66)),(int(9+13*p),(120,10,26))):cv2.circle(im,(int(x),int(y)),R,c,1)
        for j in range(4):
            an=j*math.pi/2+.785;r0,r1=11+3*p,18+5*p;A=(int(x+r0*math.cos(an)),int(y+r0*math.sin(an)));B=(int(x+r1*math.cos(an)),int(y+r1*math.sin(an)));cv2.line(im,A,B,(70,6,18),4);cv2.line(im,A,B,(255,236,220),2)
        im[int(y)-1:int(y)+2,int(x)-1:int(x)+2]=(255,60,50)
def hand(im,kind,tx,ty,lift=0.,sc=.80,rot=0.):
    """tip of the index finger (point) or the palm (flat) at tx,ty"""
    d=HD[kind];h,w=d['m'].shape;a=(d['tip'] if kind=='point' else np.array([92.,140.]))-np.array([w/2,h/2]);c,s=math.cos(math.radians(-rot)),math.sin(math.radians(-rot));sc*=1+.10*lift;ax=(a[0]*c-a[1]*s)*sc;ay=(a[0]*s+a[1]*c)*sc;x,y=tx-ax,ty-ay
    A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);A[0,2]+=x-w/2+3+20*lift;A[1,2]+=y-h/2+5+26*lift;m=cv2.warpAffine(d['m'].astype(np.uint8),A,(W,H),flags=0)>0;im[m]=(im[m]*(.50+.15*lift)).astype(np.uint8);put(im,d['im'],d['m'],x,y,sc,rot)
def tag(v,x,y,s,col=(246,241,226),bg=(18,16,24)):
    f=VT(32);w=int(ImageDraw.Draw(Image.new('1',(1,1))).textlength(s,font=f))+10;x=int(cl(x-w/2,4,VW-w-4));y=int(y);v[y-1:y+29,x-1:x+w+1]=(230,224,206);v[y:y+28,x:x+w]=bg;txt(v,(x+w//2+1,y+13),s,f,col,'mm')
def clock(v,x,y,h,q=1.,col=(214,40,52)):
    r=27;y=int(lp(-40,y,ss(q,0,.18)));I=Image.fromarray(v);d=ImageDraw.Draw(I);d.ellipse((x-r-2,y-r+1,x+r+4,y+r+7),fill=(8,8,14));d.ellipse((x-r-3,y-r-3,x+r+3,y+r+3),fill=(18,16,24));d.ellipse((x-r-1,y-r-1,x+r+1,y+r+1),fill=(150,164,172));d.ellipse((x-r+2,y-r+2,x+r-2,y+r-2),fill=(246,241,226))
    a0=-90;d.pieslice((x-r+5,y-r+5,x+r-5,y+r-5),a0,a0+(359.9 if h>35.9 else (h%12)*30+.1),fill=(248,196,176))
    for i in range(12):
        a=math.radians(i*30);R=r-5;px,py=x+R*math.cos(a),y+R*math.sin(a);d.rectangle((px-(i%3==0),py-(i%3==0),px+(i%3==0),py+(i%3==0)),fill=(40,34,48))
    a=math.radians(h*30-90);d.line((x,y,x+13*math.cos(a),y+13*math.sin(a)),fill=(18,16,24),width=4);a=math.radians((h*360)%360-90);d.line((x,y,x+20*math.cos(a),y+20*math.sin(a)),fill=col,width=2);d.ellipse((x-3,y-3,x+3,y+3),fill=(18,16,24));v[:]=np.array(I)
# ------------------------------------------------ close 3D view of the appendix
_k=[f['m'] for f in CL][0]
CBG=ramp(np.clip(.30+.13*_n+.08*_n2+.10*(Y_/H)-.18*np.hypot((X_-150)/170,(Y_-330)/260),0,.99),hx('16040a 280810 3c0f18 541a20 70282a 8c3c34 a85848'),.9)
VP=[]
for i in range(13):
    a=r_.uniform(2.4,4.);p=np.array([330.,r_.uniform(300,560)]);q=[p.copy()]
    for j in range(26):a+=r_.normal(0,.16);p=p+9*np.array([math.cos(a),math.sin(a)*.8]);q.append(p.copy())
    VP.append((np.array(q),i%2));q=[np.round(q).astype(np.int32)];wd=2 if i%3 else 3;cv2.polylines(CBG,q,False,(30,4,12),wd+2);cv2.polylines(CBG,q,False,(146,38,44) if i%2 else (74,72,132),wd);cv2.polylines(CBG,[q[0]-1],False,(214,96,84) if i%2 else (130,136,186),1)
def _clo():
    o=[]
    for f in CL:
        im=CBG.copy();s=np.roll(np.roll(f['m'],8,1),12,0)&~f['m'];im[s]=(im[s]*.42).astype(np.uint8);im[f['m']]=f['im'][f['m']];o.append((im,f['k']))
    return o
CLO=_clo()
_v=CL[0]['view'];_px=lambda q:(lambda z:np.stack([z[:,0]*_v['s']+150,260-z[:,1]*_v['s']],-1))((np.asarray(q)-_v['c'])@_v['R'].T)
APC=_px([(-.052,.158,.070),(-.043,.143,.088),(-.034,.124,.100),(-.037,.106,.108),(-.053,.097,.110),(-.072,.100,.108),(-.082,.110,.104)])
from scipy.interpolate import CubicSpline
_dd=np.r_[0,np.cumsum(np.hypot(*np.diff(APC,axis=0).T))];APS=CubicSpline(_dd/_dd[-1],APC)(np.linspace(0,1,60));TAN=np.gradient(APS,axis=0);TAN/=np.linalg.norm(TAN,axis=1,keepdims=True)
NRV=[]                       # thin nerves lying on the wall
for i in range(9):
    u0=12+i*5;sg=1 if i%2 else -1;q=[];
    for j in range(9):
        ix=min(59,u0+int(j*1.3));nn=np.array([-TAN[ix][1],TAN[ix][0]]);q.append(APS[ix]+nn*sg*(-9+j*2.6+2*math.sin(j*1.7+i)))
    NRV.append(np.array(q))
TRK=bez([(196,196),(236,150),(238,90),(300,24)],30);NR2=[]
_ct=APS.mean(0)+np.array([-8,-10])
for i in range(9):
    ix=57-i*5;w=APS[ix]+(APS[ix]-_ct)*.10*(1 if i%2 else -.4);NR2.append(np.concatenate([bez([w,lp(APS[ix],_ct,.45),(166+i*2,226-i),TRK[0]],20) if i<7 else bez([w,(APS[ix]+TRK[0])/2+np.array([-6,0]),TRK[0]],20)]));_z=np.linspace(0,1,20)[:,None];NR2[-1]=NR2[-1]+np.sin(_z*13+i)*np.sin(_z*math.pi)*2.6*np.array([[.8,.5]])
def closeup(t,s,nerves=0.,shout=0.):
    s=cl(s+.05*math.sin(t*7)*(.3+s));i=int(round(s*11));im,k=CLO[i];im=im.copy();fr=CL[i]['m']
    for j,(q,ar) in enumerate(VP):          # blood running in the vessels behind
        for z in range(3):
            p=(t*.32+z/3+j*.13)%1;p=p if ar else 1-p;x,y=q[int(p*(len(q)-1))];x,y=int(x),int(y)
            if 3<x<W-4 and 3<y<H-4 and not fr[y-2:y+3,x-2:x+3].any():im[y-1:y+2,x-1:x+2]=(255,120,100) if ar else (150,170,236);im[y,x]=(255,226,210)
    if nerves>0:
        g=np.round(TRK).astype(np.int32);
        for wd,c in((7,(40,20,6)),(5,(146,100,30)),(3,(226,184,80)),(1,(255,240,176))):cv2.polylines(im,[g],False,c,wd)
        for j,q in enumerate(NRV):
            q2=NR2[j]
            n=max(2,int(len(q2)*nerves));g=[np.round(q2[-n:]).astype(np.int32)];cv2.polylines(im,g,False,(74,30,6),3);cv2.polylines(im,g,False,(250,206,90),1)
            if shout>0:
                p=(t*2.1+j*.37)%1;a=q2[int(p*(len(q2)-1))];cv2.circle(im,(int(a[0]),int(a[1])),4,(255,150,40),-1);cv2.circle(im,(int(a[0]),int(a[1])),2,(255,250,210),-1)
        if shout>0:
            for j in range(3):
                p=(t*1.5+j/3)%1;a=TRK[int(p*29)];cv2.circle(im,(int(a[0]),int(a[1])),5,(255,170,50),-1);cv2.circle(im,(int(a[0]),int(a[1])),3,(255,252,220),-1)
            for j in range(7):
                p=(t*1.7+j*.29)%1;a=NRV[(j*4+int(t*1.7+j*.29))%9][2];R=int(4+22*p)
                if p<.7:cv2.circle(im,(int(a[0]),int(a[1])),R,(255,226,120) if p<.35 else (240,120,50),1)
    return im
# ------------------------------------------------ cut-open tube
TP=bez([(60,150),(150,150),(236,190),(262,300),(214,404),(96,398)],40);TD,TU=polyd(X_,Y_,TP)
CDc=np.hypot((X_-20)/1.05,(Y_-96)/1.0)-104+5*np.sin(np.arctan2(Y_-96,X_-20)*9+1);TG=noise(H,W,2.2,21);TG2=noise(H,W,7,22);CRY=np.sin(TU*230);CRC=np.sin(np.arctan2(Y_-96,X_-20)*66)
OUTB=ramp(np.clip(.33+.12*TG2+.07*TG+.15*(1-Y_/H),0,.99),hx('16040a 280810 3c0f18 541a20 70282a 8c3c34'),.9)
_ft,_,_g=cells(H,W,17,15,hx('6a3c14 92601e b8862e d8ac50 eccb7c f8e6b0'),(70,34,12),5,warp=5*TG2)
_mk=(TG2+.004*(Y_-250)+.4*np.sin(X_*.02+1))>.35;OUTB[_mk]=(_ft[_mk]*.72).astype(np.uint8)
@lru_cache(40)
def cut_base(i,thin=0):
    s=i/24;rl=(7.5+(1-S_(TU,.80,1.))*0+s*21*np.exp(-((TU-.66)/.42)**2)*S_(TU,.17,.38));Dt=TD-rl;h=np.clip(.5+.5*(Dt-CDc)/22,0,1);D=Dt*(1-h)+CDc*h-22*h*(1-h)
    wall=lp(22,15,s)-thin*.9;isT=h<.5;im=OUTB.copy();w=D/wall
    sh=(np.roll(np.roll(D,9,0),6,1)<wall)&(D>=wall);im[sh]=(im[sh]*.45).astype(np.uint8)
    gy,gx=np.gradient(D);L=-(gx*-.62+gy*-.78)                     # light from the upper left on the cut face
    inf=s if thin==0 else 1.;mus=hx('4e0c16 7c1a22 a83030 cc4e40 e67a5c f6aa84') if inf<.4 else hx('5a0810 8e1218 bc2420 de4430 f4744c ffa878')
    muc=hx('6e1a2a 9c3440 c45a5c e08480 f4b0a4 ffdcd0') if inf<.4 else hx('6e0c18 a01c24 cc3a34 ea6450 fc9a78 ffd2b4')
    k=(w<1)&(w>=.93);im[k]=ramp(np.clip(.62-.3*L+.1*TG,0,.99),hx('8a3a34 c06a58 e89c80 ffd0b0'),.7)[k]
    k=(w<.93)&(w>=.56);im[k]=ramp(np.clip(.5-.22*L+.12*np.sin(D*2.1+TG)+.08*TG,0,.99),mus,.7)[k]
    k=(w<.56)&(w>=.40);im[k]=ramp(np.clip(.66-.15*L+.10*TG,0,.99),hx('b46a5c d8948000'[:6]+' d89480 f0bca4 ffe0cc'),.7)[k]
    c=np.where(isT,CRY,CRC);cr=.40+.10*c;k=(w<cr)&(D>=0);im[k]=ramp(np.clip(.60-.22*L+.20*c-.1*(D<2)+.06*TG,0,.99),muc,.6)[k]
    k=(np.abs(w-cr)<.045)&(D>=0);im[k]=(96,18,34)
    k=(w<1.06)&(w>=1);im[k]=(28,5,12)
    f=np.clip(-D/np.maximum(np.where(isT,rl,44),1),0,1);nx=np.where(isT,(gx*.62+gy*.78),(gx*.62+gy*.78))
    v=.50-.26*f+.24*nx*(1-f)+.05*TG+.05*np.where(isT,np.sin(TU*120+D*.25),np.sin(D*.25+TG2*2));k=D<0;im[k]=ramp(np.clip(v,0,.99),hx('2a060e 460e1a 681a28 8c2e38 b04a4c d07468'),.8)[k];k=(D<0)&(D>-1.4);im[k]=(50,8,18)
    if thin:
        q=(TG2+.6*TG+thin*.13*np.exp(-((TU-.62)/.2)**2)>1.35)&(w<1)&(D>0)&isT;im[q]=ramp(np.clip(.45+.2*TG-.15*L,0,.99),hx('14060e 2a0e1c 44203040'[:6]+' 2a0e1c 442030 604050'),.7)[q]
    return im,D,rl
S_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
TPL=lambda u:(lambda f:TP[int(f)]*(1-f%1)+TP[min(39,int(f)+1)]*(f%1))(cl(u)*39)
PEL=hx('24140a 402612 5e3c1c 80562c a4763e c89a5c');MUC=hx('b4a040 dcca70 f6eeb0');ROD=hx('1c5a4a 3aa07c 9ce8bc')
def pellet(im,x,y,r,rot=0.):
    M.blob(im,x,y,r,r*.86,PEL,(18,8,6),7,None) if False else M.blob(im,x,y,r,r*.86,PEL,(18,8,6))
    rr=np.random.default_rng(17)
    for i in range(20):
        a=rr.uniform(0,6.28)+rot;q=rr.uniform(.1,.85)*r;yy,xx=int(y+q*.8*math.sin(a)),int(x+q*math.cos(a));im[yy:yy+1+i%2,xx:xx+1+i%3]=(74,44,20) if i%4 else (214,176,110)
def cutaway(t,s,pk=None,blocked=False,fill=0.,thin=0):
    """s swelling 0..1 ; pk 0..1 pellet travel into the mouth"""
    i=int(round(cl(s+.025*math.sin(t*6)*(s>.1))*24));im,D,rl=cut_base(i,thin);im=im.copy()
    if fill>0:       # trapped fluid with a moving surface
        k=(D<-1)&(TU>.19)&(TD<rl)&(DM<fill*1.3)&(CDc>8);v=np.clip(.46+.16*np.sin(X_*.11+t*1.8+np.sin(Y_*.09+t))+.10*TG-.2*(np.clip(-D/np.maximum(rl,1),0,1)),0,.99);im[k]=ramp(v,hx('6e4a14 9c7424 c49c3c e0c260 f4e298'),.9)[k]
    rr=np.random.default_rng(6)
    if not blocked:  # mucus drops drain out of the mouth
        for j in range(15):
            q=(t*.34+j/15)%1;a=TPL(.99-q*.99);o=rr.uniform(-4,4);x,y=a[0]+o,a[1]+o*.6-(30*max(0,q-.9)*2);M.blob(im,x,y,2.6,2.6,MUC,(74,60,16))
    else:
        for j in range(int(6+44*fill)):
            u=.22+.76*rr.uniform();a=TPL(u);ix,iy=int(cl(a[0],0,W-1)),int(cl(a[1],0,H-1));R=max(0,rl[iy,ix]-6);an=rr.uniform(0,6.28)+t*rr.uniform(-.7,.7);ra=R*math.sqrt(rr.uniform(0,.9));x,y=a[0]+ra*math.cos(an),a[1]+ra*math.sin(an);b=rr.uniform(0,3.1)+math.sin(t*3+j)*.5
            if j%3==0:M.blob(im,x,y,2.6,2.6,MUC,(74,60,16));continue
            p0,p1=(int(x-3*math.cos(b)),int(y-3*math.sin(b))),(int(x+3*math.cos(b)),int(y+3*math.sin(b)));cv2.line(im,p0,p1,(10,36,34),4);cv2.line(im,p0,p1,(58,160,124),2);im[p0[1]:p0[1]+1,p0[0]:p0[0]+1]=(190,250,214)
    if pk is not None:
        a=np.array([44,20.])*(1-pk)+TPL(.245)*pk if pk<.0 else bez([(30,24),(50,110),(96,140),TPL(.21)],24)[int(cl(pk)*23)];pellet(im,a[0],a[1],12.5,pk*4)
    return im
MOUTH=TPL(.17)
# ------------------------------------------------ spine
SPB=bgd('0a0a16 121428 1c1e3c 2a2c52 3c3c66',9,(150,250,150));_m=SP['m']
_mt,_,_g2=cells(H,W,44,12,hx('2c0a14 48121e 681e28 883034 a8483e'),(24,4,12),8,warp=8*TG2,rot=1.05);_mb=(X_>150);SPB[_mb]=(_mt[_mb]*.62).astype(np.uint8);_mb=X_<=150;_c2,_,_=cells(H,W,30,26,hx('1c0a16 2c1020 40182c 5a263a'),(12,4,10),9,warp=6*TG2);SPB[_mb]=(_c2[_mb]*.8).astype(np.uint8)
_o=np.roll(np.roll(_m,7,1),9,0)&~_m;SPB[_o]=(SPB[_o]*.45).astype(np.uint8);SPB[_m]=SP['im'][_m];COP=np.array([n=='cordt' for n in SP['names']]+[False])[SP['pid']]
RT=SP['roots'];CP=SP['cord'];_y10=RT[0][0][1];SEG=COP&(np.abs(Y_-(_y10+8+(X_-RT[0][0][0])*.1))<36)
INC=np.concatenate([bez([(330,470),(250,430),(214,360),RT[0][-1]],30),RT[0][::-1]])
def spine(t,q):
    im=SPB.copy();g=[np.round(INC).astype(np.int32)]
    for wd,c in((9,(34,16,6)),(7,(138,94,28)),(5,(214,170,66)),(2,(255,236,160))):cv2.polylines(im,[g[0][:31]],False,c,wd)
    if q>0:                 # segment lights
        a=min(1,q*5)*(.62+.25*math.sin(t*9));k=SEG&(DM<a);im[k]=np.clip(im[k]*.55+np.array([255,226,120])*.62,0,255).astype(np.uint8);x,y=RT[0][0];glow(im,x-8,y+8,64,(255,190,70),.55*min(1,q*4),None,1.2)
        for e in(-36,36):
            z=COP&(np.abs(Y_-(_y10+8+e+(X_-RT[0][0][0])*.1))<1);im[z]=(120,60,10)
    for j in range(6):
        p=(t*.95+j/6)%1;n=p*len(INC);a=INC[min(len(INC)-1,int(n))];cv2.circle(im,(int(a[0]),int(a[1])),6,(255,140,30),-1);cv2.circle(im,(int(a[0]),int(a[1])),4,(255,226,120),-1);cv2.circle(im,(int(a[0])-1,int(a[1])-1),2,(255,255,240),-1)
    if q>.25:               # runs up the cord
        for j in range(5):
            p=(t*.9+j/5)%1;y=_y10*(1-p)-8*p;xs=np.nonzero(COP[int(cl(y,0,H-1))])[0]
            if len(xs):x=int(xs.mean());cv2.circle(im,(x,int(y)),5,(255,150,40),-1);cv2.circle(im,(x,int(y)),3,(255,250,210),-1)
    return im
# ------------------------------------------------ see-through body with the T10 belt
XR=hx('060a16 0a1426 10203a 183050 24466c 346088 4c80a6 74a6c4');XB=BGX=bgd('05070e 090d18 0e1524 152034',4);_m=TO['m'];_l=lum(TO['im']);_rim=_m&(cv2.erode(_m.astype(np.uint8),np.ones((7,7)))==0)
XB=XB.copy();XB[_m]=ramp(np.clip(_l*.78-.05+.25*_rim,0,.99),XR,.8)[_m]
_c=CO_['m']&_m;XB[_c]=np.clip(XB[_c]*.30+CO_['im'][_c]*np.array([.62,.68,.80])*.72,0,255).astype(np.uint8)
_c=CD['m'];XB[cv2.dilate(_c.astype(np.uint8),np.ones((3,3)))>0]=(30,18,20);XB[_c]=CD['im'][_c]
P=TO['P'];_z0=P[306,170,2];BY=.190+(_z0-P[...,2])*.62;BND=_m&(np.abs(P[...,1]-BY)<.0135)&(Y_>150)&(Y_<340)&(np.abs(X_-150)<140);BNE=_m&(np.abs(np.abs(P[...,1]-BY)-.0135)<.0016)&(Y_>150)&(Y_<340)&(np.abs(X_-150)<140)
T10=(146,114);T10K=CD['m']&(np.abs(Y_-T10[1])<12);FL=int(np.nonzero(BND.any(0))[0].min());FY=int(np.nonzero(BND[:,FL+3])[0].mean())
def belt(t,q,r):
    """q: nerve to the flanks 0..1, r: belt closes to the navel 0..1"""
    im=XB.copy();k=T10K;im[k]=(255,244,190) if int(t*10)%2 else (255,214,110);glow(im,*T10,30,(255,190,70),.7)
    for s in(-1,1):
        p=bez([T10,(T10[0]+s*40,T10[1]+4),(150+s*(150-FL+6),T10[1]+40),(150+s*(150-FL-2),FY)],30);n=max(2,int(30*q));g=[np.round(p[:n]).astype(np.int32)];cv2.polylines(im,g,False,(60,30,8),5);cv2.polylines(im,g,False,(214,150,50),3);cv2.polylines(im,g,False,(255,226,130),1)
    if r>0:
        k=BND&(np.abs(X_-150)>140*(1-r));im[k]=np.clip(im[k]*.35+np.array([255,196,84])*(.62+.12*math.sin(t*8)),0,255).astype(np.uint8);h=k&(((X_-t*70*np.sign(150-X_))%26)<7);im[h]=(255,244,196);k=BNE&(np.abs(X_-150)>140*(1-r));im[k]=(120,56,14)
    x,y=NV;cv2.ellipse(im,(x,y),(5,6),0,0,360,(10,16,30),-1);cv2.ellipse(im,(x,y),(6,7),0,0,360,(150,200,224),1)
    return im
# ------------------------------------------------ head
HI=bgd('05070e 090d18 0e1524 152034',5);_m=HS['m'];_l=lum(HS['im']);_rim=_m&(cv2.erode(_m.astype(np.uint8),np.ones((5,5)))==0);HI[_m]=ramp(np.clip(_l*.72-.04+.28*_rim,0,.99),XR,.8)[_m]
_c=HC['m']&_m;HI[_c]=np.clip(HI[_c]*.4+HC['im'][_c]*np.array([.62,.68,.80])*.6,0,255).astype(np.uint8);HBM=np.array(['Allen' in n for n in HB_['names']]+[False])[HB_['pid']];_c=HB_['m']&~HBM;_ys=np.nonzero(_c.any(1))[0];HP=np.array([(np.nonzero(_c[y])[0].mean(),y) for y in _ys[::-1] if y<519]);_stem=np.nonzero(HBM[232:246].any(0))[0];_bt=np.nonzero(HBM.any(1))[0].max()
_t0=(float(np.nonzero(HBM[_bt-3])[0].mean()),_bt-6);_g=[np.round([_t0,(( _t0[0]+HP[-1][0])/2,(_t0[1]+HP[-1][1])/2),HP[-1]+np.array([0,4])]).astype(np.int32)];cv2.polylines(HI,_g,False,(40,20,10),13);cv2.polylines(HI,_g,False,(206,164,80),10);cv2.polylines(HI,[_g[0]-np.array([2,0])],False,(244,220,150),3)
_o=cv2.dilate(HB_['m'].astype(np.uint8),np.ones((3,3)))>0;HI[_o&~HB_['m']&_m]=(14,8,18);HI[HB_['m']]=HB_['im'][HB_['m']];HPA=np.concatenate([HP,np.array([_t0])]);BCN=(np.nonzero(HBM.any(0))[0].mean(),np.nonzero(HBM.any(1))[0].mean()-14)
def head(t,q):
    im=HI.copy();n=len(HPA)
    for j in range(7):
        p=(t*.9+j/7)%1;a=HPA[int(p*(n-1))];cv2.circle(im,(int(a[0]),int(a[1])),6,(255,140,30),-1);cv2.circle(im,(int(a[0]),int(a[1])),4,(255,226,120),-1);cv2.circle(im,(int(a[0])-1,int(a[1])-1),2,(255,255,240),-1)
    if q>0:
        d=np.hypot(X_-BCN[0]-8,(Y_-BCN[1])*1.15)
        for j in range(3):
            p=(t*.9+j/3)%1;k=HBM&(np.abs(d-p*95)<8)&(DM<(1-p)*q*1.1);im[k]=np.clip(im[k]*.5+np.array([255,196,90])*.62,0,255).astype(np.uint8)
        glow(im,BCN[0]+8,BCN[1],34+4*math.sin(t*9),(255,220,120),.9*q,HBM)
        rr=np.random.default_rng(int(t*12))
        for j in range(int(10*q)):x,y=int(BCN[0]+rr.normal(8,34)),int(BCN[1]+rr.normal(0,24));(HBM[y,x] and cv2.circle(im,(x,y),2,(255,252,220),-1))
    return im
# ------------------------------------------------ belly wall seen from inside the cut
PY=236.
_sk=ramp(np.clip(.72-.28*(Y_-20)/46+.05*TG,0,.99),hx('8c4334 b9694c dc926c f3bd96 ffdfc0'),.8);_fa,_,_=cells(H,W,26,21,hx('7a4a16 a8721f cf9c3a e8c060 f6dc92 fff2c8'),(96,50,14),15,nuc=None)
_mu,_,_=cells(H,W,64,11,hx('3e0a14 641420 8c222a b03a36 cf5c4a ea8c6c'),(40,6,14),19,warp=3*np.sin(X_*.05)+3*TG2)
WL=np.zeros((H,W,3),np.uint8);WL[:]=_mu;_b1=62+4*np.sin(X_*.04)+2*np.sin(X_*.11);_b2=142+5*np.sin(X_*.035+2);k=Y_<_b2;WL[k]=_fa[k];k=Y_<_b1;WL[k]=_sk[k];k=np.abs(Y_-_b1)<1.2;WL[k]=(96,30,30);k=(Y_>=_b2)&(Y_<_b2+5);WL[k]=ramp(np.clip(.7+.1*TG,0,.99),hx('b48e88 dcc0b4 f6e6da'),.8)[k];k=np.abs(Y_-_b2)<1;WL[k]=(70,16,24)
_y=_b1-Y_;k=(_y>-9+3*np.sin(X_*.5))&(_y<0);WL[k]=(178,70,60)
for x0 in(40,118,205,262):           # little vessels in the fat
    cv2.ellipse(WL,(x0,int(104+10*math.sin(x0))),(6,5),0,0,360,(60,8,16),-1);cv2.ellipse(WL,(x0,int(104+10*math.sin(x0))),(4,3),0,0,360,(200,50,46) if x0%2 else (90,96,160),-1)
SN=[bez([(300,96),(240,120),(196,150),(150,178)],22)]+[bez([(150,178),(150+d*.4,196),(150+d*.9,208),(150+d,PY-9)],14) for d in(-62,-36,-12,12,36,62)]
CVB=ramp(np.clip(.32+.12*TG2+.07*TG-.10*(Y_-250)/270,0,.99),hx('12030a 22070f 340c16 4a141e 641f26 80302e'),.9)
def loop_(im,cx,cy,r,seed,rot=0.):
    d=np.hypot(X_-cx,Y_-cy);k=d<r;th=np.arctan2(Y_-cy,X_-cx);L=((X_-cx)*-.5+(Y_-cy)*-.62)/r;nn=np.sqrt(np.clip(1-(d/r)**2,0,1));v=.18+.50*nn+.32*L+.05*np.sin(th*22+seed)*(d>r*.4)+.05*TG+.5*np.clip(1-np.hypot(X_-cx+r*.38,Y_-cy+r*.45)/(r*.24),0,1);im[(d<r+2)&~k]=(18,3,10);im[k]=ramp(np.clip(v,0,.99),hx('2a0810 4e1220 7a2230 a23a42 c25a56 d87a6c e89a86 f4baa2 fcd6c0'),.75)[k]
for a in((18,470,70,1),(292,455,78,2),(-8,350,56,3),(306,330,48,4),(150,560,74,5)):loop_(CVB,*a)
@lru_cache(64)
def xsec(ri,inf):
    """round cut through the appendix, radius ri, on a 2r canvas"""
    n=ri+6;y,x=np.mgrid[-n:n+1,-n:n+1].astype(float);th=np.arctan2(y,x);d=np.hypot(x,y)*(1+.018*np.sin(th*3+1)+.012*np.sin(th*5));w=d/ri;L=(x*-.62+y*-.78)/(d+1e-6);im=np.zeros(x.shape+(3,),np.uint8);h,wd=x.shape;tg=TG[100:100+h,60:60+wd];b=lambda v,p,q=.75:ramp(np.clip(v,0,.99),hx(p),q)
    k=w<1.;im[k]=b(.62+.30*L+.08*tg,'5a0c14 8c1a1e bc3028 e0583e f88c62 ffc89c')[k];k=w<.93;im[k]=b(.5+.22*L+.12*np.sin(d*2.2)+.08*tg,'5a0810 8e1218 bc2420 de4430 f4744c ffa878')[k];k=w<.76;im[k]=b(.62+.15*L+.1*tg,'a45048 cc7c6c ecaa92 ffd6bc')[k]
    c=np.sin(th*26);k=w<.68+.03*c;im[k]=b(.56+.2*L+.2*c+.06*tg,'6e0c18 a01c24 cc3a34 ea6450 fc9a78 ffd2b4',.6)[k];k=np.abs(w-(.68+.03*c))<.018;im[k]=(96,18,34);k=w<.50+.04*np.sin(th*13+1);im[k]=b(.46+.14*np.sin(x*.13)*np.cos(y*.11)-.12*L+.12*tg,'6e4a14 9c7424 c49c3c e0c260 f4e298')[k];k=np.abs(w-(.50+.04*np.sin(th*13+1)))<.022;im[k]=(80,14,24);im[np.abs(w-1)<.03]=(28,4,10)
    k=(np.hypot(x+ri*.42,y+ri*.72)<ri*.10);im[k&(w<.97)]=(255,240,220);return im,w<1.03
def wallsec(t,up,hot=0.,nerve=0.):
    """up 0..1 : the swollen tube rises to the wall"""
    im=CVB.copy();ri=int(round(lp(50,64,up)+1.2*math.sin(t*6)));cy=lp(420,PY+58,up)+(1.5*math.sin(t*2) if up<.95 else 0);cx=150;top=cy-ri;dent=max(0,PY+1-top)*1.0+0;yp=PY-dent*np.exp(-((X_[0]-cx)/46)**2)-1.5*np.sin(X_[0]*.05)
    k=Y_<yp[None]-0;im[k]=WL[k]
    a=min(1,nerve*3)
    for j,q in enumerate(SN):
        q=q.copy();q[:,1]-=dent*np.exp(-((q[:,0]-cx)/46)**2)*np.clip((q[:,1]-170)/60,0,1);g=[np.round(q).astype(np.int32)];wd=7 if j==0 else 3
        for w_,c in((wd+2,(44,20,10)),(wd,(200,176,120) if a>.3 else (120,92,64)),(max(1,wd-4),(255,250,226) if a>.3 else (170,140,100))):cv2.polylines(im,g,False,c,w_)
        if j==0:
            for z in range(3,22,4):p=q[z];cv2.line(im,(int(p[0]-1),int(p[1]-4)),(int(p[0]+2),int(p[1]+4)),(90,50,24),2)
        if hot>.3:
            for z in range(3 if j==0 else 1):
                p=(t*2.6+z/3+j*.17)%1;p=(1-p);e=q[int(p*(len(q)-1))];cv2.circle(im,(int(e[0]),int(e[1])),4 if j==0 else 3,(255,60,50),-1);cv2.circle(im,(int(e[0]),int(e[1])),2,(255,255,250),-1)
    pts=np.stack([X_[0],yp],1);g=[np.round(pts).astype(np.int32)];off=lambda z:[g[0]+np.array([0,z])]
    cv2.polylines(im,off(4),False,(26,4,12),2);cv2.polylines(im,off(1),False,(206,150,166),5);cv2.polylines(im,off(0),False,(250,222,224),2);sx=int((t*46)%360)-30;kk=(np.abs(X_[0]-sx)<13);
    for x in np.nonzero(kk)[0]:im[int(yp[x]):int(yp[x])+2,x]=(255,255,255)
    if hot>0:
        k=(np.abs(Y_-yp[None]-1)<5)&(np.abs(X_-cx)<66*hot)&(DM<1.15-np.abs(X_-cx)/72);im[k]=np.clip(im[k]*.35+np.array([255,54,44])*.72,0,255).astype(np.uint8);glow(im,cx,PY-dent,74,(255,50,36),.55*hot*(.8+.2*math.sin(t*10)),Y_<yp[None])
    a_,m_=xsec(ri,1);put(im,a_,m_,cx,cy)
    rr=np.random.default_rng(int(t*15))
    if hot>.2:
        for j in range(9):
            x=cx+rr.uniform(-38,38);y=float(yp[int(x)])+rr.uniform(-3,4);an=-math.pi/2+rr.uniform(-1.2,1.2);L_=rr.uniform(8,24)*hot;p1=(int(x+L_*math.cos(an)),int(y+L_*math.sin(an)));mid=(int((x+p1[0])/2+rr.integers(-4,5)),int((y+p1[1])/2));g=[np.array([(int(x),int(y)),mid,p1],np.int32)];cv2.polylines(im,g,False,(230,30,40),3);cv2.polylines(im,g,False,(255,250,230),1)
    for j in range(16):             # drifting fluid specks
        q=(t*.05*(1+j%3)+j*.137)%1;x=int((j*53+18*math.sin(t*.7+j))%W);y=int(lp(505,262,q));
        if np.hypot(x-cx,y-cy)>ri+4:im[y:y+2,x:x+2]=(206,120,96)
    return im
# ------------------------------------------------ two nerves, one organ
def nerve_img(pts,r,pal,node,seed,fib):
    d,u=polyd(X_,Y_,pts);k=d<r;tx=np.gradient(pts,axis=0);tx/=np.linalg.norm(tx,axis=1,keepdims=True);i=np.clip((u*(len(pts)-1)).astype(int),0,len(pts)-1);n=np.stack([-tx[i][...,1],tx[i][...,0]],-1);o=((X_-pts[i][...,0])*n[...,0]+(Y_-pts[i][...,1])*n[...,1])/r
    L=o*(n[...,0]*-.6+n[...,1]*-.75);bump=1.;
    if node:q=(u*node)%1;rr=r*(1-.34*np.exp(-((q-.5)/.05)**2));k=d<rr;o=o*r/rr
    v=.20+.52*np.sqrt(np.clip(1-o**2,0,1))+.34*L+fib*np.sin(o*13+3*np.sin(u*20+seed))+.04*TG+.35*np.exp(-((o*np.sign(n[...,0]*-.6+n[...,1]*-.75)-.45)/.13)**2)*(np.sin(u*60)>-.6)
    im=ramp(np.clip(v,0,.99),pal,.7);
    if node:q=(u*node)%1;z=np.abs(q-.5)<.05;im[z&k]=(150,84,40)
    im[k&(d>(rr if node else r)-1.3)]=(30,8,10);return im,k,u
N1=bez([(104,300),(96,262),(40,226),(98,150),(56,84),(70,-10)],50);N2=bez([(214,300),(230,262),(262,214),(212,140),(246,70),(232,-10)],50)
NG,NGk,NGu=nerve_img(N1,11,hx('3a2608 64460f 94701f c09a3c e0c05e f6e092 fff6cc'),0,1,.14);NW,NWk,NWu=nerve_img(N2,13,hx('4a3a44 7c6c74 aa9c9e cfc6c2 e8e2da f8f4ec ffffff'),9,2,.05)
NB=ramp(np.clip(.30+.10*TG2+.05*TG+.2*np.exp(-((Y_-330)/120)**2),0,.99),hx('0c0814 160c1e 24122a 381a34 54263e'),.9);APX=CL[11]['im'];APK=CL[11]['k']
_yy,_xx=np.nonzero(APK);AX0,AX1,AY0,AY1=_xx.min()-1,_xx.max()+2,_yy.min()-1,_yy.max()+2;APX=APX[AY0:AY1,AX0:AX1];APK=APK[AY0:AY1,AX0:AX1]
_wx=190+9*np.sin(Y_*.012+.4)-10*np.exp(-((Y_-306)/60)**2)*-1;_mv,_,_=cells(H,W,13,58,hx('2e0a14 501220 741c28 962e30 b44a40 d07058'),(30,4,12),23,warp=3*np.sin(Y_*.05)+3*TG2);_kw=X_>_wx;_sh=(X_>_wx-12)&~_kw;NB[_sh]=(NB[_sh]*.5).astype(np.uint8);NB[_kw]=_mv[_kw]
for a,b,c in((0,2,(28,4,12)),(2,4,(250,222,224)),(4,8,(206,150,166)),(8,10,(110,40,56))):NB[(X_>_wx+a-1)&(X_<=_wx+b-1)]=c
N1B=[bez([(104,298),(104+a*.4,312),(104+a,322+b)],10) for a,b in((-42,6),(-20,18),(4,20),(30,8),(44,-18))];N2B=[bez([(214,298),(206,304+b*.4),(198,306+b)],10) for b in(-44,-20,2,24,46)]
def nerves(t,q):
    """q 0 = gut nerve carries it, 1 = wall nerve"""
    im=NB.copy();th=math.sin(t*7);put(im,APX,APK,121,322,.72+.02*th);glow(im,121,330,60,(255,80,40),.12+.06*th)
    for a,k,u,on,c in((NG,NGk,NGu,1-q,(255,180,60)),(NW,NWk,NWu,q,(255,70,60))):
        s=np.roll(np.roll(k,6,1),8,0);im[s]=(im[s]*.4).astype(np.uint8);z=a[k].astype(float);g=(z@np.array([.3,.59,.11]))[:,None];im[k]=np.clip((z*on+g*np.array([.42,.40,.52])*(1-on)),0,255).astype(np.uint8)
        for z in(N1B if c[1]>100 else N2B):gg=[np.round(z).astype(np.int32)];cv2.polylines(im,gg,False,(30,10,10),5);cv2.polylines(im,gg,False,((226,180,84) if c[1]>100 else (244,236,226)) if on>.4 else (92,86,110),3)
        if on>.2:
            if c[1]>100:         # slow, blurred waves
                b=k&(np.sin(u*16-t*5)>.25)&(DM<.62*on);im[b]=np.clip(im[b]*.5+np.array([255,150,50])*.6,0,255).astype(np.uint8)
            else:                # fast, sharp shots
                ph=(u*9+.5)-t*13;b=k&((ph%2.2)<.42);im[b]=(255,52,48);b=k&((ph%2.2)<.2);im[b]=(255,255,250)
    if q>.2:
        kk=(np.abs(X_-_wx-3)<5)&(np.abs(Y_-306)<62)&(DM<q*(1.1-np.abs(Y_-306)/70));im[kk]=(255,64,54);glow(im,196,306,60,(255,50,36),.6*q*(.8+.2*math.sin(t*10)));rr=np.random.default_rng(int(t*15))
        for j in range(7):
            y=306+rr.uniform(-34,34);x=190;g=[np.array([(x,int(y)),(int(x+rr.uniform(6,12)),int(y+rr.uniform(-7,7))),(int(x+rr.uniform(14,26)),int(y+rr.uniform(-12,12)))],np.int32)];cv2.polylines(im,g,False,(230,30,40),3);cv2.polylines(im,g,False,(255,250,230),1)
    # strip of belly lining on the right, touched by the swelling
    return im
# ------------------------------------------------ frames
SC=['look','way','stretch','plug','same','brain','here','hours','now','so','nerve','wait','day','vague']
def dots(im,a,b,t,k):
    p=bez([a,((a[0]+b[0])/2-34,(a[1]+b[1])/2-14),b],16)
    for i in range(int(16*k)):
        x,y=p[i];
        if (i+int(t*8))%3:cv2.circle(im,(int(x),int(y)),3,(40,6,14),-1);cv2.circle(im,(int(x),int(y)),2,(255,236,210),-1)
def frame(t):
    c=C
    if t<c['look']:          # hook
        hit=.20;q=t-hit;dx,dy=shake(q,6);b=c['but'];w=ss(t,b+.05,b+.55);im,m=torso(t,w*1.0,ss(t,c['down']-.3,c['down']));y=c['why']
        if q>0:
            f=1-.0*w;ring(im,*NV,t,'vague',(1 if t<b else lp(1,.0,w)) if t<y else ss(t,y,y+.2),None)
            if q<.35:cv2.circle(im,NV,int(12+q*330),(255,236,200),3 if q<.15 else 1)
        if t>=y:dots(im,AP,(NV[0]-4,NV[1]+8),t,ss(t,y+.1,y+.7))
        h=1-ss(t,0,hit) if t<b-.1 else 0
        o=ss(t,b-.12,b+.25)
        if o<1:hand(im,'flat',NV[0]+4+o*190,NV[1]+2+o*60+1.5*math.sin(t*5),h if t<b else o)
        v,p=view(im,*[a+d for a,d in zip(keys(t,[(0,(150,276,1.18)),(hit,(150,284,1.26)),(b,(150,284,1.22)),(c['down']-.05,(122,322,1.62)),(c['down']+.7,(118,336,1.80)),(y-.05,(118,336,1.82)),(y+.45,(146,304,1.30)),(c['look'],(140,312,1.38))]),(dx,dy,0))])
        LB(v,t,.30,b-.05,'HIS PAIN STARTS','HERE',None,RED);LB(v,t,c['down']-.45,y-.05,'HIS APPENDIX IS','DOWN HERE',p(*AP),GOLD);LB(v,t,y,c['look']-.05,'WHY DOES IT HURT','IN THE WRONG SPOT',None,RED)
    elif t<c['way']:
        a=c['look'];im=closeup(t,.02);v,p=view(im,*keys(t,[(a,(136,250,1.12)),(a+.25,(136,256,1.14)),(c['tube'],(150,250,1.22)),(c['way'],(164,254,1.36))]));LB(v,t,a+.12,c['way']-.05,'THE APPENDIX','A SMALL TUBE',p(*APS[26]),GOLD)
    elif t<c['stretch']:
        a=c['way'];b=c['block'];s=c['swell'];pk=None if t<b-.05 else ss(t,b-.05,b+.38)**.8;bl=t>b+.3;sw=ss(t,s-.05,c['stretch']+.5);im=cutaway(t,sw*.8,pk,bl,ss(t,b+.4,s+.5));q=t-(b+.36);dx,dy=shake(q,4)
        v,p=view(im,*[u+d for u,d in zip(keys(t,[(a,(140,226,1.12)),(b-.2,(120,210,1.40)),(b+.4,(124,206,1.55)),(s,(124,210,1.5)),(s+.6,(156,268,1.12)),(c['stretch'],(158,272,1.14))]),(dx,dy,0))]);LB(v,t,a+.05,b-.06,'ONE WAY OUT','',p(*MOUTH),GOLD);LB(v,t,b,s-.04,'BLOCK IT','',p(*TPL(.21)),RED);LB(v,t,s,c['stretch']-.05,'IT SWELLS','',p(*TPL(.66)),RED)
    elif t<c['plug']:
        a=c['stretch'];n=c['shout'];d=c['dont'];im=closeup(t,lp(.60,1.,ss(t,a,n+.1)),ss(t,n-.1,n+.4),1. if t>n+.15 else 0)
        if t>=d:
            for j in range(3):ring(im,APS[34][0]+26*math.sin(t*1.7+j*2.1),APS[34][1]-6+22*math.cos(t*1.3+j*2.1),t+j*.3,'vague',.55) if j==0 else None
        v,p=view(im,*keys(t,[(a,(168,250,1.34)),(n-.1,(172,250,1.42)),(n+.5,(172,232,1.22)),(d,(172,232,1.2)),(c['plug'],(168,240,1.12))]));LB(v,t,a+.05,n-.05,'IT STRETCHES','',p(*APS[27]),RED);LB(v,t,n,d-.05,'ITS NERVES','START SHOUTING',None,GOLD);LB(v,t,d,c['plug']-.05,'BUT THEY MISS','THE EXACT SPOT',None,RED)
    elif t<c['same']:
        a=c['plug'];e=c['ten'];im=spine(t,cl(t-e+.1) if t>e-.1 else 0);x,y=RT[0][0];v,p=view(im,*keys(t,[(a,(190,330,1.55)),(e-.2,(168,290,1.45)),(e+.35,(150,262,1.14)),(c['same'],(150,258,1.12))]))
        if t>e:z=p(x-44,y);z2=p(x-12,y+6);cv2.line(v,(z[0]-10,z[1]+3),z2,(18,16,24),4);cv2.line(v,(z[0]-10,z[1]+3),z2,(255,226,120),2);tag(v,z[0]-30,z[1]-12,'T10',(255,226,120))
        LB(v,t,a+.08,c['same']-.05,'THEY PLUG INTO','THE SPINE AT T10',None,GOLD)
    elif t<c['brain']:
        a=c['same'];im=belt(t,ss(t,a+.02,a+.35),ss(t,a+.25,a+.75));
        if t>a+.7:ring(im,*NV,t,'vague',.8*ss(t,a+.7,a+.95))
        v,p=view(im,*keys(t,[(a,(148,180,1.4)),(a+.35,(150,214,1.14)),(c['brain'],(150,240,1.12))]));z=p(*T10);tag(v,z[0]+44,z[1]-14,'T10',(255,226,120));LB(v,t,a+.1,c['brain']-.05,'SAME LEVEL AS','THE BELLY BUTTON',p(*NV),GOLD)
    elif t<c['here']:
        a=c['brain'];im=head(t,ss(t,a+.15,a+.4));v,p=view(im,*keys(t,[(a,(150,310,1.2)),(a+.4,(158,216,1.22)),(c['here'],(160,200,1.40))]));LB(v,t,a+.1,c['here']-.05,'SO THE BRAIN','SAYS...',None,GOLD)
    elif t<c['hours']:
        a=c['here'];q=t-a-.22;dx,dy=shake(q,5);im,m=torso(t);ring(im,*NV,t,'vague',1);hand(im,'flat',NV[0]+4,NV[1]+2+1.5*math.sin(t*5),1-ss(t,a,a+.2));v,p=view(im,150+dx,286+dy,lp(1.24,1.32,ss(t,a,c['hours'])));LB(v,t,a+.1,c['hours']-.05,'"IT HURTS HERE"','',None,RED)
    elif t<c['now']:
        a=c['hours'];h=c['touch'];w=c['wall'];sh=c['sharp'];kn=c['know'];up=ss(t,a+.1,h+.25);im=wallsec(t,up,ss(t,h+.1,h+.4),ss(t,w,w+.5));q=t-h-.2;dx,dy=shake(q,4);v,p=view(im,*[u+d for u,d in zip(keys(t,[(a,(150,300,1.12)),(h-.1,(150,292,1.15)),(h+.4,(150,262,1.45)),(w,(150,258,1.42)),(w+.5,(158,206,1.16)),(sh,(160,200,1.18)),(kn-.05,(156,206,1.2)),(kn+.4,(150,226,1.72)),(c['now'],(150,226,1.8))]),(dx,dy,0))])
        if t>kn:                 # exact fix on the spot
            z=p(150,PY-6);R=int(lp(96,26,ss(t,kn,kn+.35)));
            for wd,cc in((5,(40,6,14)),(2,(255,246,230))):
                for sx,sy in((1,1),(1,-1),(-1,1),(-1,-1)):cv2.line(v,(z[0]+sx*R,z[1]+sy*R),(z[0]+sx*(R-12),z[1]+sy*R),cc,wd);cv2.line(v,(z[0]+sx*R,z[1]+sy*R),(z[0]+sx*R,z[1]+sy*(R-12)),cc,wd)
        if t<w:clock(v,226,62,lp(0,7,ss(t,a,h+.3)),t-a)
        LB(v,t,a+.1,h-.06,'HOURS LATER','',None,GOLD);LB(v,t,h,w-.05,'IT TOUCHES','THE BELLY WALL',p(150,PY),RED);LB(v,t,w,sh-.05,'THE WALL HAS','ITS OWN NERVES',p(*SN[0][10]),GOLD);LB(v,t,sh,c['now']-.05,'SHARP NERVES','KNOW THE SPOT',None,RED)
    elif t<c['so']:
        a=c['now'];r=c['right'];g=c['cough'];k=c['coughs'];q=t-r-.05;dx,dy=shake(q,5);im,m=torso(t);jk=0
        for t0 in(k,k+.34):
            if t>=t0:e=shake(t-t0,9);dx+=e[0];dy+=e[1];jk=max(jk,math.exp(-(t-t0)*6))
        u=ss(t,a+.05,r)
        if u<1:ring(im,*NV,t,'vague',1-u)
        if t>r:ring(im,*PR,t,'sharp',1.,None);glow(im,*PR,46,(255,40,30),.8*jk) if jk>.05 else 0
        o=0 if t<k-.1 else ss(t,k-.1,k+.1)
        hand(im,'point',lp(NV[0]+44,PR[0]+11+5*o,u),lp(NV[1]-10,PR[1]-1+2*o,u)+math.sin(t*6),(1-u)*.6+.25*jk,.80,-6)
        v,p=view(im,*[z+d for z,d in zip(keys(t,[(a,(150,286,1.22)),(r,(116,322,1.55)),(g,(114,326,1.6)),(k-.05,(128,310,1.36)),(c['so'],(132,306,1.3))]),(dx,dy,0))]);LB(v,t,a+.1,g-.05,'NOW HE POINTS','RIGHT HERE',None,RED);LB(v,t,g,c['so']-.05,'IT HURTS','WHEN HE COUGHS',None,RED)
        if jk>.25 and int(t*14)%2==0:edge(v,(224,30,50))
    elif t<c['nerve']:
        a=c['so'];n=c['no'];e=c['never'];w=ss(t,a,a+.4);im,m=torso(t,1.,1.)
        if t>n+.1:
            x,y=AP;R=int(lp(70,24,ss(t,e,e+.3)))
            if t>e:
                for wd,cc in((4,(30,6,12)),(2,(120,255,196))):cv2.circle(im,(x,y+2),R,cc,wd)
        v,p=view(im,*keys(t,[(a,(140,300,1.2)),(n+.1,(140,300,1.24)),(e+.5,(112,340,1.75)),(c['nerve'],(112,342,1.82))]))
        dk=1-ss(t,n+.25,n+.55)
        if dk>0:v=(v*(1-.52*dk)).astype(np.uint8);z=card(v,(t-a-.12) if t<n+.3 else .13*(1-ss(t,n+.35,n+.55)),'THE APPENDIX','MOVED?',150);(cross(v,t-n,*z) if t<n+.42 else 0)
        LB(v,t,e+.12,c['nerve']-.05,'IT NEVER MOVED','',p(*AP),GRN)
    elif t<c['wait']:
        a=c['nerve'];k=c['took'];q=ss(t,k-.05,k+.3);im=nerves(t,q);v,p=view(im,*keys(t,[(a,(146,256,1.12)),(k-.1,(142,256,1.15)),(k+.4,(158,250,1.17)),(c['wait'],(160,250,1.22))]))
        z=p(74,232);tag(v,z[0]+4,40,'VAGUE',(255,206,110) if q<.5 else (120,112,130))
        if t>k:z=p(228,200);tag(v,z[0]+2,40,'SHARP',(255,110,100))
        LB(v,t,a+.1,c['wait']-.05,'A DIFFERENT NERVE','TOOK THE CALL',None,GOLD if q<.5 else RED)
    elif t<c['day']:
        a=c['wait'];im=closeup(t,1.);u=APS[36];glow(im,u[0],u[1],70,(255,70,40),.30+.16*math.sin(t*7));v,p=view(im,*keys(t,[(a,(160,264,1.14)),(c['day'],(142,292,1.62))]));clock(v,226,62,lp(7,20,ss(t,a+.2,c['day']+.3)),t-a);LB(v,t,a+.1,c['day']-.05,'DON\'T WAIT FOR IT','TO GET OBVIOUS',None,RED)
    elif t<c['vague']:
        a=c['day'];b=c['burst'];k=ss(t,a+.3,b+1.);im=cutaway(t,lp(.8,1.,k),1.,True,1.,int(round(8*k)));u=TPL(.62);th=.5+.5*math.sin(t*9);glow(im,u[0],u[1],72,(255,90,30),(.25+.35*k)*(.6+.4*th));dx,dy=(1.3*k*math.sin(t*50),1.1*k*math.cos(t*43))
        v,p=view(im,*[z+d for z,d in zip(keys(t,[(a,(156,268,1.12)),(b,(170,286,1.3)),(c['vague'],(186,300,1.5))]),(dx,dy,0))]);hr=lp(20,36,ss(t,a,b-.3));clock(v,48,62,hr,1.)
        if t>a+.2:                       # risk bar
            x0,y0,w=92,46,160;v[y0-3:y0+33,x0-3:x0+w+3]=(150,164,172);v[y0-2:y0+32,x0-2:x0+w+2]=(8,18,24);txt(v,(x0+5,y0+2),f'{int(hr)} H',VT(32),(255,226,170));f=int((w-70)*lp(.06,.92,ss(t,b-.4,c['vague'])));v[y0+10:y0+20,x0+64:x0+w-4]=(40,30,36);v[y0+10:y0+20,x0+64:x0+64+f]=(255,64,60) if int(t*7)%2 or f<30 else (255,150,120)
        LB(v,t,a+.15,c['vague']-.05,'AFTER 36 HOURS','BURST RISK CLIMBS',None,RED);edge(v,(224,30,50)) if t>b and int(t*6)%2==0 else 0
    else:
        a=c['vague'];b=c['then'];e=c['samea'];w=ss(t,e,e+.4)*(1-ss(t,DUR-.62,DUR-.25));im,m=torso(t if t<DUR-.8 else t+(math.ceil(DUR*.3)/.3-DUR),w,ss(t,e,e+.3));u=ss(t,b-.05,b+.2)
        if t<b+.2:ring(im,*NV,t,'vague',1-u)
        if t>b:ring(im,*PR,t,'sharp') if t<e+.05 else 0
        if b-.1<t<e+.5:z=ss(t,b-.1,b+.12)*(1-ss(t,e,e+.4));hand(im,'point',PR[0]+11+150*(1-z),PR[1]-1+40*(1-z)+math.sin(t*6),(1-z)*.7,.80,-6)
        o=1-ss(t,DUR-.55,DUR)
        if o<1:hand(im,'flat',NV[0]+4+o*190,NV[1]+2+o*60,max(o,1.))
        v,p=view(im,*keys(t,[(a,(150,284,1.2)),(b-.05,(150,284,1.24)),(b+.3,(126,308,1.45)),(e,(126,310,1.48)),(e+.45,(128,312,1.40)),(DUR-.6,(130,310,1.38)),(DUR,(150,276,1.18))]));LB(v,t,a+.05,b-.05,'FIRST: VAGUE','IN THE MIDDLE',None,GOLD);LB(v,t,b,e-.05,'THEN: SHARP','ON THE RIGHT',None,RED);LB(v,t,e,DUR-.35,'SAME APPENDIX','',p(*AP),GRN)
    return cuts(v,t,C,SC)
if __name__=='__main__':main('appendix',frame,DUR,sys.argv)
