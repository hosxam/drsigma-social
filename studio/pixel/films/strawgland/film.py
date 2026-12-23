"""A plum on a straw: an enlarged prostate, a cold tablet, and the order of two steps."""
import sys;sys.path.insert(0,'/home/claude/px/vid/strawgland')
import sec as SC
from sec import q_,sm_,ball,URI,cxl
from face import Face
from kit import *
import kit
NM='strawgland';HERE='/home/claude/px/vid/strawgland/';pk=lambda n:pickle.load(open(HERE+f'a/{n}.pkl','rb'))
C,DUR=cues(NM,dict(burst=('his bladder',0,-.08),nodrop=('and not',0,-.06),why=('whats holding',0,-.08),follow=('follow the',0,-.10),leaves=('it leaves',0,-.05),runs=('and runs',0,-.03),mid=('middle of',0,-.05),pros=('the prostate',0,-.04),plum=('like a',0,-.08),grew=('as he',0,-.05),sq=('and squeezed',0,.10),small=('he only',0,-.08),weak=('a weak',0,-.07),wait=('a long',0,-.07),three=('three trips',0,-.13),cold=('then he',0,-.08),took=('and took',0,-.02),tight=('that tablet',0,-.10),musc=('tightens the',0,-.05),last=('and the',0,-.03),closed=('closed',0,.10),kid=('but the',0,-.08),stre=('the bladder',2 if 0 else 1,-.06),stre2=('and stretches',0,.0),drink=('drink more',0,.02),fill=('thats filling',0,-.05),let=('let it',0,-.08),tube=('a soft',0,-.08),past=('past the',0,.0),cath=('thats a',0,-.06),br=('listen to',0,-.09),before=('but before',0,-.07),give=('give him',0,-.05),relax=('it relaxes',0,-.05),room=('and gives',0,.0),now=('now hes',0,-.08),hear=('and this',0,-.07),end=('hear it',0,.62)),1.0)
F,N=SC.load('far'),SC.load('near');MAN=pk('man');BOWL=pk('bowl');SINK=pk('sink');HALL=pk('hall');KID=pk('kid');PACK=pk('pack');HN=pickle.load(open('/home/claude/px/vid/psacalendar/a/hand.pkl','rb'))['pinch'];FC=Face('bust')
AMB=(240,170,40)
def viewf(im,cx,cy,z):
    h,w=im.shape[:2];a,b=VW/z,VH/z;cx=cl(cx,a/2,w-a/2);cy=cl(cy,b/2,h-b/2);A=np.array([[1/z,0,cx-a/2],[0,1/z,cy-b/2]],np.float32)
    return cv2.warpAffine(im,A,(VW,VH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP),(lambda x,y:(int((x-cx+a/2)*z),int((y-cy+b/2)*z)))
# ---------------------------------------------------------------- the gauge: a little bladder that fills
def _ico():
    y,x=np.mgrid[0:30,0:30]-14.5;b=np.hypot(x/12.5,(y+2.5)/11.)<1;n=(np.abs(x)<np.clip(5.5-(y-6)*.55,1.6,9))&(y>5)&(y<14.5);m=b|n;return m,cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0
IM,IO=_ico()
def level(t):
    c=C
    return keys(t,[(0,(.50,)),(.22,(.55,)),(.55,(.97,)),(c['follow']-.02,(1.,)),(c['follow'],(.55,)),(c['plum'],(.36,)),(c['grew'],(.36,)),(c['small'],(.46,)),(c['weak'],(.50,)),(c['wait'],(.55,)),(c['three'],(.60,)),(c['cold'],(.60,)),(c['tight'],(.66,)),(c['kid'],(.72,)),(c['stre2'],(.88,)),(c['drink'],(.96,)),(c['fill']+.6,(1.,)),(c['cath'],(1.,)),(c['br'],(.55,)),(c['before'],(.16,)),(c['now'],(.24,)),(c['now']+.02,(.62,)),(c['hear'],(.62,)),(c['end'],(.30,)),(DUR,(.12,))])[0]
def hud(v,t):
    q=cl(level(t));hot=q>.93;x,y,w,h=12,24,138,38
    if t<.5:y=int(lp(-44,24,ss(t,.0,.12)))
    dx=int(round(1.6*math.sin(t*60))) if hot else 0;x+=dx;P=np.zeros((VH+60,VW,3),np.uint8);P[60:]=v;y+=60;P[y+3:y+h+3,x+3:x+w+3]=(6,6,10);P[y-1:y+h+1,x-1:x+w+1]=(10,8,14);P[y:y+h,x:x+w]=(26,20,34);col=(236,64,70) if hot else AMB;P[y:y+2,x:x+w]=col
    X,Y=x+5,y+5;p=P[Y:Y+30,X:X+30];p[IO]=(8,6,12);p[IM]=(74,34,48);yy=np.arange(30)[:,None]*np.ones((1,30));lv=25-q*24+.8*np.sin(np.arange(30)*.7+t*9)[None]*(0 if hot else 1);k=IM&(yy>=lv);p[k]=(236,64,70) if hot and int(t*8)%2 else (246,178,44);kk=k&(yy<lv+2);p[kk]=(255,238,160);p[(IM)&(yy<9)&(yy>6)&(np.abs(np.arange(30)-10)<2)[None]]=(255,240,220)
    txt(P,(x+40,y+h//2+1),'BLADDER',VT(32),(255,214,210) if hot and int(t*8)%2 else (255,234,190),'lm');v[:]=P[60:]
# ---------------------------------------------------------------- him, from behind
def man(t,kind,q0=0.,hands=None):
    if kind=='slap':k=ss(t,.04,.21);im=MAN['slap'][min(5,int(k*5.99))] if t<.26 else MAN['tense'][int(t*9)%6]
    elif kind=='tense':im=MAN['tense'][int(t*7)%6]
    elif kind=='mild':im=MAN['tense'][(0,1,2,1)[int(t*2.4)%4]]
    else:im=MAN['relax'][(0,1,2,3,2,1)[int(t*3)%6]]
    im=im.copy();X=MAN['pix'];cx,cy=X['ck'];sx,sy=np.array(X['ckx'])-X['ck'],np.array(X['cky'])-X['ck'];h=hands if hands is not None else 2.2+t*.002
    for a,l,w in((h/12*2*math.pi,.55,3),(h*2*math.pi,.88,2)):e=np.array([cx,cy])+sx*math.sin(a)*l+sy*math.cos(a)*l;cv2.line(im,(int(cx),int(cy)),(int(e[0]),int(e[1])),(40,20,44),w)
    cv2.circle(im,(int(cx),int(cy)),2,(200,60,60),-1);return im
def moths(im,t):
    for i in range(5):a=t*(1.6+.3*i)+i*2;x,y=30+22*math.cos(a)*(1+.2*i),108+18*math.sin(a*1.3+i);im[int(y):int(y)+2,int(x):int(x)+2]=(255,236,170)
def slapfx(v,p,q):
    if 0<=q<.30:
        x,y=p(*MAN['pix']['hand'])
        for i in range(9):a=i*.7;r0,r1=10+90*q,18+130*q;cv2.line(v,(int(x+r0*math.cos(a)),int(y+r0*math.sin(a))),(int(x+r1*math.cos(a)),int(y+r1*math.sin(a))),(255,240,190),2)
# ---------------------------------------------------------------- toilet water, seen from above
WMK=BOWL['wm'];BX_,BZ_=BOWL['X'],BOWL['Z'];_R=np.hypot(BX_/.098,BZ_/.122);WP=hx('0a2638 124a60 1f7088 3a9ab0 70c4cc b0e4e2 ecfcf8 ffffff');BBB=np.tile(B8,(66,38))[:H,:W];_nw=noise(H,W,9,4)
def bowl(t,run=0.):
    im=BOWL['im'].copy();r=np.hypot(BX_+.012*math.sin(t*3)*run,BZ_-.02)*1000;v=.34+.14*np.sin(BX_*70+t*1.6+_nw)*(1-run)+.05*_nw-.18*np.clip(_R-.75,0,.3)/.3
    if run>0:v=v+run*(.34*np.sin(r*.34-t*17)*np.exp(-r/85)+.10*np.sin(r*.6+BX_*90-t*23))+.12*run
    p=WP.copy()
    if run>0:p[4:]=WP[4:]*(1-.75*run)+np.array([[196,176,84],[244,206,104],[255,238,170],[255,253,226]])*.75*run
    im[WMK]=q_(v,p,BBB)[WMK];k=WMK&(np.hypot(BX_+.045,BZ_+.05)<.022)&(BBB<.25-run*.3);im[k]=(236,240,220)
    if run>0:
        ys,xs=np.nonzero(WMK);cx,cy=xs.mean(),ys.mean()
        k=WMK&(r<16+4*math.sin(t*31))&(BBB<.35);im[k]=(255,250,226)
        for i in range(16):
            u=(t*2.6+i*.137)%1;a=i*2.4;d=lp(4,52,u);x,y=cx+d*math.cos(a),cy+d*math.sin(a)*.8-38*math.sin(math.pi*u)*(.6+.4*(i%3)/2);cv2.circle(im,(int(x),int(y)),2 if u<.6 else 1,(40,40,30),-1);im[int(y)-1:int(y)+1,int(x)-1:int(x)+1]=(255,240,170)
    return im
def bars(v,t,y=112,a=1.):
    """what you hear, drawn"""
    n=23
    if a<.12:return
    for i in range(n):
        h=int((7+26*abs(math.sin(i*1.7+t*13)*math.sin(i*.6-t*7.3))*(1-abs(i-n//2)/n*1.1))*a);x=VW//2+(i-n//2)*10-3;v[y-h-2:y+h+3,x-2:x+8]=(16,12,20);v[y-h:y+h+1,x:x+6]=(255,206,90);v[y-h:y-h+2,x:x+6]=(255,248,214)
# ---------------------------------------------------------------- the plum
PB=ramp(np.clip(.30+.08*noise(H,W,24,3)+.10*noise(H,W,60,7)+.42*np.exp(-(((X_-130)/120)**2+((Y_-200)/170)**2)),0,.99),hx('3a1a06 6a3208 9c520e c87a1c e8a43a f8cc6c'),.9).astype(np.uint8)
_pn1,_pn4,_pn14=noise(H,W,1.2,8),noise(H,W,5,9),noise(H,W,14,10)
def plum(t,g):
    """the same shape as the gland: skin, flesh, a striped straw right through"""
    im=PB.copy();cx,cy=150.,225.+8*g;R=lp(64,102,g)*(1+.006*math.sin(t*6));x,y=X_-cx,Y_-cy;ry=R*1.10;th=np.arctan2(y,x);e=np.hypot(x/R,y/ry)*(1+.05*np.exp(-((np.abs(x)/(R*.18))**2))*(y<0)-.02*np.cos(th*2));m=e<1;s=np.roll(np.roll(m,9,1),12,0);im[s]=(im[s]*.42).astype(np.uint8)
    li=np.clip(-(x/R*.5+y/ry*.75),-1,1);nz=np.sqrt(np.clip(1-e*e,0,1));v=.20+.34*li+.22*nz+.05*_pn4*.5+.04*_pn1+.10*np.exp(-((x/R+.42)**2+(y/ry+.50)**2)/.03)-.16*np.exp(-((x-R*.05*np.cos(y/ry*1.5))/3.)**2);im[m]=q_(v,hx('16041e 2c0a3a 46145a 641e7a 82329a a254b8 c688d4 e8c6ee faf0ff'),BBB)[m]
    bl=m&(np.hypot((x+R*.45)/(R*.34),(y+ry*.42)/(ry*.20))<1)&(BBB<-.22);im[bl]=(206,170,226)      # bloom on the skin
    f=np.hypot(x/(R*.76),y/(ry*.80));fk=f<1;v=.56+.05*_pn4*.6+.05*_pn14+.03*_pn1+.12*li-.34*np.clip((f-.66)/.34,0,1)**1.6;im[fk]=q_(v,hx('6a1024 98202c c23c2c e0682c f29a38 fac25c ffe496 fff8d4'),BBB)[fk];k=(f>=1)&(f<1.035);im[k]=(250,196,150);k=(f>=1.035)&(f<1.06);im[k]=(20,4,26)
    r=np.random.default_rng(4)
    for i in range(26):                                     # juice veins in the flesh
        a=r.uniform(0,6.28);r0,r1=r.uniform(.45,.6),r.uniform(.7,.92);P0=(int(cx+R*.76*r0*math.cos(a)),int(cy+ry*.80*r0*math.sin(a)));P1=(int(cx+R*.76*r1*math.cos(a+.1)),int(cy+ry*.80*r1*math.sin(a+.1)));cv2.line(im,P0,P1,(214,92,44),1)
    o=(e>=1)&(e<1+1.6/R);im[o]=(20,4,26)
    # a leaf and the stalk's dimple
    q=bez([(cx+14,cy-ry+2),(cx+44,cy-ry-34),(cx+78,cy-ry-18)],14).astype(np.int32);q2=bez([(cx+78,cy-ry-18),(cx+52,cy-ry+2),(cx+14,cy-ry+2)],14).astype(np.int32);L_=np.concatenate([q,q2]);cv2.fillPoly(im,[L_],(46,120,58));cv2.fillPoly(im,[np.concatenate([q,q[::-1]+[0,9]])],(104,176,84));cv2.polylines(im,[L_],True,(10,34,20),2);cv2.line(im,tuple(int(a) for a in q[0]),tuple(int(a) for a in q[-1]),(20,70,36),1)
    hw=np.where(np.abs(y)<ry*1.0,lp(15.,15.,0)*(1-g*(.66+.10*np.sin(Y_*.16+1)*1.)*(1-sm_(np.abs(y)/ry,.72,1.02))),15.);c=150+3*g*np.sin((Y_-225)*.045);sx=X_-c;st=np.abs(sx)<hw;ol=np.abs(sx)<hw+2;k=ol&(Y_>58);im[k]=(40,10,24);a=((Y_+sx*.55)/13.)%2<1;u=sx/np.maximum(hw,1);k=st&(Y_>60);im[k]=q_(.72-.26*u-.30*np.abs(u)**4,hx('5a2838 9a5a64 d09a98 f0ccc2 fff0e6 ffffff'),BBB)[k];q=k&a;im[q]=q_(.72-.26*u-.30*np.abs(u)**4,hx('4a0414 80101e b8202e e04444 fa8070 ffc8b4'),BBB)[q]
    q=k&(np.abs(u+.45)<.10);im[q]=(255,250,240)
    # what gets through shows at the lower end
    k=(Y_>418)&(Y_<424)&ol;im[k]=(40,10,24);fl=1-.86*g;w=max(1.5,11*fl)
    for yy in range(424,H):a_=150+math.sin(yy*.12-t*18)*1.4;h_=w*(1+.12*math.sin(yy*.2-t*22));k_=slice(int(a_-h_-1),int(a_+h_+2));im[yy,k_]=(70,24,8);im[yy,int(a_-h_):int(a_+h_)+1]=(238,120,70);im[yy,int(a_-h_):int(a_-h_*.2)+1]=(255,190,130)
    im[424:,:]=np.where((ol|(np.abs(X_-150)<40))[424:,:,None],im[424:,:],im[424:,:]);return im
# ---------------------------------------------------------------- small things
def hall(t):
    """bed to bathroom, three times"""
    q=(t-C['three'])/(C['cold']-C['three']);n=min(2,int(q*3));u=q*3-n;im=HALL['bg'].copy();a,m=HALL['man'][int(t*17)%8]
    for d,al in((-26,.30),(-13,.5),(0,1)):
        x=int(lp(-120,96,u))+d;put(im,a,m,150+x,260,1.,al=al)
    v,p=viewf(im,150,250,1.12)
    for i in range(3):
        x,y=96+i*39,92;on=i<n or (i==n and u>.12);r=15 if on else 12;cv2.circle(v,(x,y),r+2,(12,10,26),-1);cv2.circle(v,(x,y),r,(250,236,190) if on else (44,48,92),-1);cv2.circle(v,(x+6,y-4),r-3,(24,28,70) if on else (30,34,70),-1)
    return v
FB=ramp(np.clip(.36+.09*noise(H,W,26,3)+.30*np.exp(-((X_-70)**2+(Y_-130)**2)/15000),0,.99),hx('1e1230 2c1c44 40305e 5a4478 76609a a08cbc'),.9).astype(np.uint8)
FB2=ramp(np.clip(.36+.09*noise(H,W,26,3)+.30*np.exp(-((X_-70)**2+(Y_-130)**2)/15000),0,.99),hx('4a1428 70243a 94384c b45060 cc6c74 e8a0a0'),.9).astype(np.uint8)
def face(t,bg,dx=0.,dy=0.,**k):
    im=bg.copy();a=FC.pic(**k);m=FC.m;h,w=m.shape;x0=(w-W)//2-int(round(dx));y0=int(round(6+dy));s=slice(0,min(H-y0,h));aa=a[s,x0:x0+W];mm=m[s,x0:x0+W];p=im[y0:y0+aa.shape[0]];sh=np.roll(mm,9,1);p[sh]=(p[sh]*.6).astype(np.uint8);p[mm]=aa[mm];return im
_rs=np.random.default_rng(3);SW=[(_rs.uniform(96,204),_rs.uniform(84,120),_rs.uniform(0,1)) for _ in range(12)]
def sweat(im,t,n=12):
    for x,y,p in SW[:n]:u=(t*.35+p)%1;Y=y+46*u**2;X=x+(x-150)*.12*u;cv2.circle(im,(int(X),int(Y)),3,(90,60,60),-1);cv2.circle(im,(int(X),int(Y)),2,(190,226,240),-1);im[int(Y)-1,int(X)-1]=(255,255,255)
def pack(t):
    q=t-C['took'];im=PACK['im'].copy();hx_,hy=PACK['hole'];u=ss(q,.0,.34);L=ss(q,.42,1.05);x,y=lp(360,hx_,u)+30*L,lp(330,hy,u)-70*L;J=HN['J'];pt=((np.array(J[2][3])+np.array(J[1][3]))/2);a,m=HN['im'],HN['m'];h,w=m.shape
    if q<.40:ball(im,hx_,hy,7,hx('5a4a5e 8e8092 beb2c0 e0d8e0 f4f0f4 ffffff'),(40,24,44))
    A=np.float32([[1,0,x-pt[0]+8],[0,1,y-pt[1]+16]]);s=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0;im[s]=(im[s]*.55).astype(np.uint8);A=np.float32([[1,0,x-pt[0]],[0,1,y-pt[1]]]);g=cv2.warpAffine(a,A,(W,H),flags=0);s=cv2.warpAffine(m.astype(np.uint8),A,(W,H),flags=0)>0
    if q>=.40:ball(im,x-3,y,8,hx('5a4a5e 8e8092 beb2c0 e0d8e0 f4f0f4 ffffff'),(40,24,44))
    im[s]=g[s];return im
# ---------------------------------------------------------------- kidneys, sink
KBG=ramp(np.clip(.26+.10*noise(H,W,24,5)+.10*noise(H,W,60,6)+.28*np.exp(-(((X_-150)/120)**2+((Y_-250)/190)**2)),0,.99),hx('04100e 081c1a 0e2c28 16403a 20564c 306e60'),.9).astype(np.uint8)
def kidneys(t):
    im=KBG.copy();b=KID['base'];q=cl((level(t)-.60)/.40);d=KID['fr'][int(q*15)];pu=1+.012*max(0,math.sin(t*7));put(im,(b['im']*0+np.array([4,12,12],np.uint8)).astype(np.uint8),b['m'],156,268,al=.6);put(im,b['im'],b['m'],150,260);put(im,d['im'],d['m'],150,260)
    for P,o in((KID['ul'],0.),(KID['ur'],.5)):
        for i in range(5):
            u=(t*.62+i/5+o*.2)%1;j=u*(len(P)-6);k=int(j);x,y=P[k]*(1-(j-k))+P[k+1]*(j-k);x2,y2=P[min(len(P)-1,k+2)];n=math.hypot(x2-x,y2-y)+1e-6
            for e,r,c in((0,5,(70,30,6)),(0,4,(246,180,44)),(-1,2,(255,240,170))):cv2.ellipse(im,(int(x+e),int(y+e)),(r,r+3 if r>2 else r),math.degrees(math.atan2((x2-x)/n,-(y2-y)/n)),0,360,c,-1)
    return im
def sink(t):
    c=C;q=t-c['drink'];lv=cl(ss(q,-.1,c['fill']-c['drink']+.15)*8,0,8);d=SINK['fr'][int(lv)];im=d['im'].copy();wm=d['wm'];P=SINK['pt'];v=.40+.16*np.sin(np.hypot(X_-P['tap'][0],(Y_-P['drain'][1])*1.8)*.42-t*20)+.08*_nw+.10*np.sin(X_*.21+t*5);im[wm]=q_(v,hx('0a3050 125078 1e78a8 3aa2cc 70c8e2 b0e6f2 ecfcff ffffff'),BBB)[wm]
    x,y0=P['tap'];ys=np.nonzero(wm[:,int(x)])[0];y1=(ys.min()+ys.max())/2 if len(ys) else P['drain'][1]
    for y in range(int(y0),int(y1)):a=x+math.sin(y*.2-t*24)*.8;im[y,int(a-6):int(a+7)]=(16,60,92);im[y,int(a-5):int(a+6)]=(96,196,228);im[y,int(a-4):int(a-1)]=(236,252,255);
    for i in range(9):u=(t*3+i*.11)%1;im[int(y1-14*math.sin(math.pi*u)):int(y1-14*math.sin(math.pi*u))+2,int(x+(i-4)*5*u):int(x+(i-4)*5*u)+2]=(236,252,255)
    k=ss(t,c['fill']+.05,c['fill']+.50)
    if k>0:                                                 # over the edge, down the front, on to the floor
        r,l=np.array(P['rim']),np.array(P['low']);n=len(r)
        for i in range(0,n-1):
            for s in range(4):
                a=r[i]*(1-s/4)+r[i+1]*s/4;b=l[i]*(1-s/4)+l[i+1]*s/4;j=i*4+s;g=.55+.45*math.sin(j*.55+t*3)*math.sin(j*.23+1);L=k*(1.0 if g>.35 else .35+g)
                N_=26;w=2 if g>.3 else 1
                for e in range(int(N_*L)):f=e/N_;px_=a[0]+(b[0]-a[0])*f**1.6;py_=a[1]+(b[1]-a[1])*f;hi=math.sin(e*.9-t*26+j*.8);im[int(py_):int(py_)+4,int(px_):int(px_)+w+1]=(236,252,255) if hi>.9 else (60,160,206) if hi>-.1 else (28,112,164)
        yb=float(l[:,1].max())
        for i in range(26):x_=l[int(i*1.5)][0]+3*math.sin(i*7);u=(t*2.1+i*.17)%1;y=lp(yb-4,H-10,u*u);(cv2.line(im,(int(x_),int(y)),(int(x_),int(y+16)),(28,112,164),3),cv2.line(im,(int(x_),int(y)),(int(x_),int(y+13)),(120,212,238),1)) if k>.5 else None
    return im
def order(v,t):
    """1 then 2"""
    c=C;a,b=c['give'],c['room']+.55
    for i,(s,x,w,t0) in enumerate((('1 BLOCKER',12,140,a),('2 TUBE OUT',160,0,b))):
        if i:s,w='2 TUBE',98
        y=72;on=t>=t0;q=ss(t,c['before']+.25+i*.18,c['before']+.40+i*.18)
        if q<=0:continue
        y=int(lp(40,y,q));col=(28,150,132) if on else (58,50,78);v[y+3:y+33,x+3:x+w+3]=(8,6,12);v[y-1:y+31,x-1:x+w+1]=(14,10,20);v[y:y+30,x:x+w]=col;v[y:y+2,x:x+w]=(150,250,220) if on else (120,108,150);txt(v,(x+w//2,y+16),s,VT(32),(255,250,236) if on else (190,180,210),'mm')
def ringsnap(v,p,q):
    if 0<=q<.35:
        x,y=p(150,225)
        for w,cc in((4,(40,4,14)),(2,(255,236,190))):cv2.circle(v,(x,y),int(20+330*q),cc,w)
def tipw(t):
    c=C;q=keys(t,[(c['tube']-.05,(-62.,)),(c['past']-.10,(-17.,)),(c['past']+.10,(-14.,)),(c['cath']-.10,(24.,)),(c['room']+.50,(24.,)),(c['now']-.12,(-66.,))])[0];return q if t<c['now']-.12 and q>-60 else None
# ---------------------------------------------------------------- the film
def frame(t):
    c=C;lv=level(t);K=lambda *a:keys(t,list(a));see=True
    if t<c['burst']:
        q=t-.20;dx,dy=shake(q,8);cx,cy,z=K((0,(140,190,1.30)),(.2,(150,186,1.34)),(c['burst'],(152,196,1.46)));im=man(t,'slap');moths(im,t);v,p=viewf(im,cx+dx/z,cy+dy/z,z);slapfx(v,p,q)
        if t>.35:edge(v,(224,40,54)) if int(t*9)%2 else None
        LB(v,t,.10,c['burst']-.03,"HE'S BURSTING",'TO GO',None,RED)
    elif t<c['nodrop']:
        k=t-c['burst'];cx,cy,z=K((c['burst'],(172,330,1.10)),(c['nodrop'],(172,306,1.24)));a=1.3;v,p=viewf(F.draw(t,1.,1.,1.,dash=-1),cx+a*math.sin(t*57),cy+a*math.cos(t*49),z);edge(v,(224,40,54)) if int(t*9)%2 else None;LB(v,t,c['burst'],c['nodrop']-.03,'HIS BLADDER','IS FULL',None,RED)
    elif t<c['why']:
        q=(t-c['nodrop'])/(c['why']-c['nodrop']);v,p=viewf(bowl(t),158,lp(262,256,q),lp(1.12,1.42,q))
        x,y=p(156,150);y=int(y+3*math.sin(t*4))
        for i in range(26):                                 # the drop that isn't there
            a=i/26*2*math.pi;r=17;X,Y=r*math.sin(a)*(1 if math.cos(a)<0 else (1-math.cos(a))**.6+.0),-r*math.cos(a)*(1.9 if math.cos(a)>0 else 1.)
            if (i+int(t*10))%3:v[int(y+Y)-1:int(y+Y)+2,int(x+X)-1:int(x+X)+2]=(255,236,170)
        LB(v,t,c['nodrop'],c['why']-.03,'NOT ONE DROP','COMES OUT',None,RED)
    elif t<c['follow']:
        q=ss(t,c['why'],c['follow']);im=face(t,FB2,.8*math.sin(t*50),.6*math.cos(t*43),open=(.34+.06*math.sin(t*9),)*2,worry=1.6,brow=(-.30,-.30),mouth=.50+.06*math.sin(t*11));sweat(im,t);v,p=viewf(im,150,lp(196,188,q),lp(1.22,1.44,q));LB(v,t,c['why'],c['follow']-.03,"WHAT'S HOLDING",'IT SHUT?',None,RED)
    elif t<c['plum']:
        fr=1-.0*t;sw=c['mid']+.05
        if t<sw:
            cx,cy,z=K((c['follow'],(150,300,1.18)),(c['leaves'],(160,318,1.40)),(c['runs'],(170,362,1.85)),(sw,(170,400,2.29)));v,p=viewf(F.draw(t,lv,0.,0.,flow=1.),cx,cy,z)
        else:cx,cy,z=K((sw,(150,225,1.10)),(c['pros']+.2,(150,236,1.22)),(c['plum'],(150,225,1.10)));v,p=viewf(N.draw(t,lv,0.,0.,flow=1.),cx,cy,z)
        if t<c['runs']+.4:                                  # the finger that follows the pipe
            x,y=p(170,lp(330,430,ss(t,c['leaves'],c['runs']+.4))) if t>=c['leaves'] else p(150,300);k=int(4*math.sin(t*14));X=x+44+k;cv2.fillPoly(v,[np.array([(X,y),(X+18,y-11),(X+18,y+11)],np.int32)],(20,8,16));cv2.fillPoly(v,[np.array([(X+3,y),(X+16,y-8),(X+16,y+8)],np.int32)],(236,64,60))
        LB(v,t,c['follow'],c['leaves']-.03,'FOLLOW','THE PIPE DOWN',None,GOLD);LB(v,t,c['leaves'],c['runs']-.03,'IT LEAVES','THE BLADDER',None,GOLD);LB(v,t,c['runs'],c['pros']-.03,'STRAIGHT THROUGH','A GLAND',None,RED);LB(v,t,c['pros'],c['plum']-.03,'THE PROSTATE','',p(104,236) if t>=sw else None,RED)
    elif t<c['sq']:
        g=ss(t,c['grew']+.25,c['sq']+.1)*.86;cx,cy,z=K((c['plum'],(150,225,1.10)),(c['grew'],(150,232,1.18)),(c['sq'],(150,236,1.12)));v,p=viewf(plum(t,g),cx,cy,z);LB(v,t,c['plum'],c['grew']-.03,'LIKE A STRAW','THROUGH A PLUM',None,(150,70,180));LB(v,t,c['grew'],c['sq']-.03,'AS HE GOT OLDER','THE PLUM GREW',None,(150,70,180))
    elif t<c['small']:
        g=lp(.30,1.,ss(t,c['sq'],c['small']-.35));cx,cy,z=K((c['sq'],(150,232,1.12)),(c['small'],(150,240,1.42)));v,p=viewf(N.draw(t,lv,g,0.,flow=lp(.85,.30,g)),cx,cy,z);LB(v,t,c['sq'],c['small']-.03,'AND SQUEEZED','THE STRAW',None,RED)
    elif t<c['weak']:
        cx,cy,z=K((c['small'],(150,250,1.12)),(c['weak'],(150,232,1.24)));im=man(t,'relax');moths(im,t);v,p=viewf(im,cx,cy,z);LB(v,t,c['small'],c['weak']-.03,'HE ONLY NOTICED','SMALL THINGS',None,BLU)
    elif t<c['wait']:
        f=lp(.95,.10,ss(t,c['weak']+.10,c['weak']+.62));v,p=viewf(F.draw(t,lv,1.,0.,flow=f),168,lp(396,410,ss(t,c['weak'],c['wait'])),1.62);LB(v,t,c['weak'],c['wait']-.03,'A WEAK STREAM','',None,GOLD,76)
    elif t<c['three']:
        q=(t-c['wait'])/(c['three']-c['wait']);im=man(t,'mild',hands=1.0+3.2*q);moths(im,t);v,p=viewf(im,130,lp(168,158,q),lp(1.44,1.60,q));LB(v,t,c['wait'],c['three']-.03,'A LONG WAIT','',None,GOLD)
    elif t<c['cold']:v=hall(t);LB(v,t,c['three'],c['cold']-.03,'THREE TRIPS','A NIGHT',None,GOLD)
    elif t<c['took']:
        s0=c['cold']+.62;q=t-s0;b=q>0;h=-6*ss(t,c['cold']+.2,s0)+22*math.exp(-max(0,q)*7)*(q>0);dx,dy=shake(q,5);im=face(t,FB,dx,dy+h,cold=1,open=(.0 if b and q<.35 else .5,)*2,worry=.8,brow=(.25,.25),mouth=(.9 if b and q<.22 else .35*ss(t,c['cold']+.25,s0)*(not b)))
        if 0<q<.5:
            for i in range(34):r=np.random.default_rng(i);a=r.uniform(.5,2.64);d=18+260*q*r.uniform(.3,1.);cv2.circle(im,(int(150+d*math.cos(a)),int(222+h+d*math.sin(a)*.8)),2 if i%3 else 3,(226,240,250),-1)
        v,p=viewf(im,150,206,lp(1.16,1.30,ss(t,c['cold'],c['took'])));LB(v,t,c['cold'],c['took']-.03,'THEN HE CAUGHT','A COLD',None,BLU)
    elif t<c['tight']:q=t-c['took'];v,p=viewf(pack(t),lp(172,180,ss(q,0,1.4)),lp(230,214,ss(q,0,1.4)),lp(1.2,1.36,ss(q,0,1.4)));LB(v,t,c['took'],c['tight']-.03,'A TABLET FOR HIS','BLOCKED NOSE',None,BLU)
    elif t<c['kid']:
        q=.80*ss(t,c['musc']+.05,c['last'])*1.+.20*ss(t,c['closed']-.12,c['closed']);cx,cy,z=K((c['tight'],(150,232,1.12)),(c['musc'],(150,232,1.20)),(c['last'],(150,228,1.60)),(c['closed'],(150,222,2.10)),(c['kid'],(150,226,1.9)));dx,dy=shake(t-c['closed'],8);im=N.draw(t,lv,1.,q,flow=.30*(1-q)**1.2 if q<.99 else 0,beads=[('cold',c['tight']+.02,42)]);v,p=viewf(im,cx+dx/z,cy+dy/z,z);ringsnap(v,p,t-c['closed'])
        if t>c['closed']:edge(v,(224,40,54))
        LB(v,t,c['tight'],c['musc']-.03,'THAT TABLET','',None,(130,80,220));LB(v,t,c['musc'],c['last']-.03,'TIGHTENS THIS','MUSCLE AS WELL',None,RED);LB(v,t,c['last'],c['kid']-.03,'THE LAST GAP','CLOSED',None,RED)
    elif t<c['stre']:cx,cy,z=K((c['kid'],(150,224,1.11)),(c['stre'],(150,240,1.16)));v,p=viewf(kidneys(t),cx,cy,z);LB(v,t,c['kid'],c['stre']-.03,'BUT THE KIDNEYS',"DON'T STOP",None,GOLD)
    elif t<c['drink']:
        s=keys(t,[(c['stre'],(.40,)),(c['stre']+.75,(.72,)),(c['stre2'],(.72,)),(c['drink'],(1.,))])[0];a=1.4*ss(t,c['stre2'],c['drink']);cx,cy,z=K((c['stre'],(172,330,1.14)),(c['drink'],(172,318,1.14)));v,p=viewf(F.draw(t,s,1.,1.,dash=-1),cx+a*math.sin(t*57),cy+a*math.cos(t*49),z);LB(v,t,c['stre'],c['stre2']-.03,'THE BLADDER','STRETCHES',None,RED);LB(v,t,c['stre2'],c['drink']-.03,'AND STRETCHES','',None,RED)
    elif t<c['let']:
        q=t-c['drink'];v,p=viewf(sink(t),150,lp(262,284,ss(q,0,2)),lp(1.12,1.20,ss(q,0,2)));b=card(v,q-.04,'DRINK MORE','WATER?',74);cross(v,t-c['fill']+.06,*b);LB(v,t,c['fill'],c['let']-.03,"THAT'S FILLING",'A BLOCKED SINK',None,RED)
    elif t<c['tube']:
        cx,cy,z=K((c['let'],(172,322,1.14)),(c['tube'],(172,344,1.3)));v,p=viewf(F.draw(t,1.,1.,1.,dash=-1),cx+math.sin(t*57),cy+math.cos(t*49),z);edge(v,(224,40,54)) if int(t*8)%2 else None;LB(v,t,c['let'],c['tube']-.03,'LET IT OUT','FIRST',None,GRN)
    elif t<c['cath']-.0:
        cx,cy,z=K((c['tube'],(150,262,1.10)),(c['past'],(150,262,1.14)),(c['cath'],(150,214,1.36)));v,p=viewf(N.draw(t,1.,1.,1.,tip=tipw(t)),cx,cy,z);LB(v,t,c['tube'],c['past']-.25,'A SOFT, THIN','TUBE GOES UP',None,GRN);LB(v,t,c['past']-.22,c['cath']-.03,'PAST','THE SQUEEZE',None,GRN)
    elif t<c['br']:
        cx,cy,z=K((c['cath'],(172,330,1.12)),(c['br'],(172,340,1.2)));v,p=viewf(F.draw(t,lv,1.,1.,tip=24.,dash=ss(t,c['cath'],c['cath']+.35)),cx,cy,z);LB(v,t,c['cath'],c['br']-.03,"THAT'S A",'CATHETER',None,GRN)
    elif t<c['before']:
        q=t-c['br'];b=ss(q,.0,.35);im=face(t,FB,0,-5*b+12*ss(q,.35,1.0),open=(lp(.5,0,b),)*2,worry=.5*(1-b),brow=(.35*(1-ss(q,.4,.9)),)*2,mouth=.10+.42*ss(q,.30,.5),smile=.8*ss(q,.4,1.))
        if q>.36:
            for i in range(26):
                r=np.random.default_rng(i+9);u=(q-.36-r.uniform(0,.35))/.6
                if 0<u<1:a=r.uniform(1.0,2.14);d=110*u;x,y=150+d*math.cos(a)*1.3,238+d*math.sin(a);rr=int(3+9*u);k=(np.hypot(X_-x,Y_-y)<rr)&(BBB+.5<.55*(1-u));im[k]=(238,236,250)
        v,p=viewf(im,150,206,lp(1.34,1.16,ss(q,.2,1.)));LB(v,t,c['br'],c['before']-.03,'LISTEN TO HIM','BREATHE OUT',None,GRN)
    elif t<c['now']:
        rx=ss(t,c['relax']+.10,c['room']+.1);q=1-rx;tp=tipw(t);cx,cy,z=K((c['before'],(150,250,1.10)),(c['give'],(150,250,1.14)),(c['relax'],(150,236,1.34)),(c['room'],(150,232,1.44)),(c['room']+.5,(150,256,1.12)),(c['now'],(150,262,1.10)));v,p=viewf(N.draw(t,lv,1.,q,tip=tp,dash=1. if tp is not None else 0,relax=rx,beads=[('al',c['give']+.05,42)]),cx,cy,z);order(v,t)
        LB(v,t,c['before'],c['give']-.03,'BEFORE THE TUBE','COMES OUT...',None,RED);LB(v,t,c['give'],c['relax']-.03,'GIVE HIM AN','ALPHA BLOCKER',None,BLU);LB(v,t,c['relax'],c['room']-.03,'IT RELAXES','THAT MUSCLE',None,BLU);LB(v,t,c['room'],c['now']-.03,'THE STRAW GETS','SOME ROOM',None,GRN)
    elif t<c['hear']:
        cx,cy,z=K((c['now'],(150,250,1.12)),(c['hear'],(150,240,1.2)));im=man(t,'relax');moths(im,t);v,p=viewf(im,cx,cy,z);LB(v,t,c['now'],c['hear']-.03,"NOW HE'S BACK",'AT THE TOILET',None,BLU)
    elif t<c['end']:
        q=(t-c['hear'])/(c['end']-c['hear']);v,p=viewf(bowl(t,ss(t,c['hear']+.02,c['hear']+.25)),158,lp(262,258,q),lp(1.12,1.32,q));bars(v,t,100,ss(t,c['hear']+.15,c['hear']+.4));LB(v,t,c['hear'],c['end']-.03,'THIS TIME','YOU CAN HEAR IT',None,GRN)
    else:
        cx,cy,z=K((c['end'],(140,206,1.20)),(DUR,(140,190,1.30)));im=man(t,'relax');im=im if t<DUR-.12 else MAN['slap'][0].copy() if 0 else im;moths(im,t);v,p=viewf(im,cx,cy,z)
    hud(v,t);return cuts(v,t,c,['burst','nodrop','why','follow','plum','small','weak','wait','three','cold','took','tight','kid','stre','drink','let','tube','cath','br','before','now','hear','end'])
if __name__=='__main__':main(NM,frame,DUR,sys.argv)
