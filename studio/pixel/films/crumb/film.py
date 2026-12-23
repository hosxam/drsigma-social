"""One eye goes dark for four minutes. A crumb from the right carotid rode up to his right eye."""
import sys;sys.path[:0]=['/home/claude/px/vid/crumb','/home/claude/px']
from geo import *
import geo as Ge, fork as Fo, eyecut as Ey, pov as Po, baketun as Tu
from man import Man
from pov import curtain,lids,table
from fork import crumb
import functools
C,DUR=cues('crumb',dict(dark=('went dark',0,0),four=('for four',0,-.05),back=('then it',0,-.06),why=('so why',0,-.08),neck=('listening',0,-.05),says=('he says',0,-.09),cur=('a curtain',0,0),nopain=('no pain',0,-.05),now=('and now',0,-.09),follow=('follow the',0,-.10),back2=('backwards',0,0),little=('the little',0,-.06),comes=('comes off',0,-.05),big=('a big',0,0),car=('the carotid',0,-.04),down=('down there',0,-.10),fat=('fat has',0,-.06),years=('for years',0,0),morn=('this morning',0,-.05),broke=('broke off',0,.02),rode=('it rode',0,-.09),turn=('it took',0,-.05),stuck=('it got',0,-.02),st2=('stuck',0,0),noblood=('no blood',0,-.08),nopic=('no picture',0,-.03),broke2=('then it broke',0,.30),light=('the light',0,-.10),most=('but most',0,-.10),brain=('it goes',0,-.03),so=('and so',0,-.10),next=('the next',0,-.03),glass=('so he',0,-.10),ng=('new glasses',0,.26),eye=('his eye',1,-.10),warn=('this was',0,-.10),tia=('at tia',0,-.02),spec=('he needs',0,-.10),day=('within a',0,-.03),scan=('scan the',0,-.10),heart=('check the',0,-.10),last=('the curtain',0,-.10),up=('went back',0,-.05),dont=('dont wait',0,-.06),fall=('to fall',0,0)),tail=1.0)
c=C;R5=lambda x:round(x*10)/10
GW=Glass('wide');GN=Glass('near');BUST=Man('bust');HEAD=Man('head');TUN=pk('tun')
def _iris(G,k):
    ex,ey=G.D['eye']['c'];r=12e-3*G.D['s'];h,w=G.im.shape[:2];y,x=np.mgrid[0:h,0:w];e=G.D['eye']['m'];q=e&(x>ex+r*.70)&(x<ex+r*.92)&(np.abs(y-ey)<r*.52);G.im[q]=ramp(np.clip(.55-.02*(y-ey)/k+.1*np.sin(y*1.9),0,.99),hx('2a1208 5a2c10 8e5420 c48a44'),.8)[q];q=e&(x>ex+r*.80)&(x<ex+r*.92)&(np.abs(y-ey)<r*.17);G.im[q]=(10,6,10)
_iris(GN,2);_iris(GW,1)
FXY=GN.px['cca'][-3];EXY=GN.D['eye']['c'];SXY=GN.px['oph'][0]
def blink(t):return 0. if (t*.37+.2)%1>.96 else 1.
# ------------------------------------------------ rooms and people
def _clinic():
    n=noise(H,W,2,3);nb=noise(H,W,26,4);v=.50+.07*nb+.03*n+.14*np.exp(-((X_-70)**2+(Y_-90)**2)/16000);im=ramp(np.clip(v,0,.99),hx('3a1c30 5a2c44 7c4058 a05a6a c27e7e dca698'),.9).astype(np.uint8)
    k=Y_>300;im[k]=ramp(np.clip(.4+.05*nb+.03*n-.0006*(Y_-300),0,.99),hx('241428 3a2038 522e4a 6e4260'),.9)[k];im[(np.abs(Y_-300)<5)]=(214,160,140);im[np.abs(Y_-306)<1]=(40,18,34);im[np.abs(Y_-294)<1]=(40,18,34)
    I=Image.fromarray(im);d=ImageDraw.Draw(I);d.fontmode='1'                         # eye chart, shelf
    d.rectangle((222,40,294,190),fill=(20,12,24));d.rectangle((225,43,291,187),fill=(238,234,220))
    for j,(s,z) in enumerate((('E',48),('FP',32),('TOZ',32),('LPED',16),('PECFD',16))):d.text((258,64+j*26),s,font=VT(z),fill=(30,26,40),anchor='mm')
    d.rectangle((4,60,66,64),fill=(120,72,60),outline=(30,14,20))
    for j,(cc,h) in enumerate(((  (70,120,140),30),((200,150,60),26),((150,60,70),33),((90,130,90),28),((60,70,120),31))):d.rectangle((8+j*11,60-h,17+j*11,60),fill=cc,outline=(24,12,22))
    return np.array(I)
CL=_clinic();CLD=np.clip(CL*np.array([.55,.6,.85]),0,255).astype(np.uint8)
def person(M_,bg,y0,t,**k):
    a=M_.draw(**k);m=M_.m;h,w=m.shape;br=int(round(1.4*math.sin(t*2.1)));im=bg.copy();x0=(w-W)//2;q=np.zeros((H,W),bool);p=np.zeros((H,W,3),np.uint8);sy=max(0,-(y0+br));dy=max(0,y0+br);n=min(h-sy,H-dy);q[dy:dy+n]=m[sy:sy+n,x0:x0+W];p[dy:dy+n]=a[sy:sy+n,x0:x0+W]
    s=np.roll(np.roll(q,9,1),7,0)&~q;im[s]=(im[s]*.55).astype(np.uint8);im[dil(q)]=(22,8,14);im[q]=p[q];return im,(lambda x,y:(M_.px(x,y)[0]-x0,M_.px(x,y)[1]+y0+br))
HND=pickle.load(open('/home/claude/px/vid/appendix/hands.pkl','rb'))
def handat(v,k,x,y,sc=1.,rot=0.,fl=False):
    d=HND[k];a,m=d['im'],d['m'];tx,ty=d['tip'];h,w=m.shape
    if fl:a,m,tx=a[:,::-1],m[:,::-1],w-1-tx
    A=cv2.getRotationMatrix2D((float(tx),float(ty)),rot,sc);A[0,2]+=x-tx;A[1,2]+=y-ty;s=(v.shape[1],v.shape[0]);a=cv2.warpAffine(a,A,s,flags=0);m=cv2.warpAffine(m.astype(np.uint8),A,s,flags=0)>0;q=np.roll(np.roll(m,8,1),7,0)&~m;v[q]=(v[q]*.55).astype(np.uint8);v[dil(m)]=(30,12,16);v[m]=a[m];return m
def coat(v,x,y,rot):pass
def steth(v,x,y,t):
    P=bez([(x,y),(x-26,y+44),(x-70,y+50),(-20,y+140)],16).round().astype(np.int32);cv2.polylines(v,[P],False,(10,12,20),9);cv2.polylines(v,[P],False,(40,60,104),6);cv2.polylines(v,[P-np.array([1,2])],False,(120,150,206),1)
    for r,q in((17,(12,14,24)),(15,(150,162,178)),(12,(214,224,234)),(9,(120,134,154)),(7,(236,242,248))):cv2.circle(v,(x,y),r,q,-1)
    cv2.circle(v,(x-3,y-4),2,(255,255,255),-1)
    for j in range(2):p=(t*1.25+j*.5)%1;cv2.circle(v,(x,y),int(18+30*p),(255,236,190) if p<.5 else (226,150,110),1)
# ------------------------------------------------ instruments
def box(v,x,y,w,h,col):v[y+3:y+h+3,x+3:x+w+3]=(6,6,10);v[y-1:y+h+1,x-1:x+w+1]=(8,8,14);v[y:y+h,x:x+w]=(12,20,32);v[y:y+2,x:x+w]=col
def gauge(v,t,k,t0,x=12,y=26):
    """BLOOD TO THE EYE"""
    y=int(lp(-46,y,ss(t,t0,t0+.16)));w,h=144,36
    if y<2:return
    col=(80,226,170) if k>.6 else (255,190,70) if k>.25 else (255,70,86);box(v,x,y,w,h,col);txt(v,(x+7,y+6),'BLOOD TO THE EYE',SK,(170,200,220))
    if k<.05 and int(t*7)%2:v[y+16:y+31,x+6:x+w-6]=(96,16,30)
    for i in range(12):
        a=x+7+i*11;v[y+17:y+30,a:a+9]=(30,40,54)
        if i<k*12-.05:v[y+17:y+30,a:a+9]=col;v[y+17:y+19,a:a+9]=np.minimum(255,np.array(col)+60)
def _mini():
    a=GW.D['skin']['m'][20:300,30:298];w,h=58,60;m=cv2.resize(a.astype(np.uint8)*255,(w,h),interpolation=cv2.INTER_AREA)>120;return m
MM=_mini();ms=lambda P:np.stack([(P[:,0]-30)*58/268.,(P[:,1]-20)*60/280.],1)
MR=ms(GW.eye_);MB=ms(GW.brain_)
def mini(v,t,u,x=200,y=26):
    """where the crumb is"""
    w,h=58,60;box(v,x,y,w,h,(255,206,84));p=v[y:y+h,x:x+w];p[MM]=(36,78,112);e=MM&~er(MM);p[e]=(120,206,228);cv2.polylines(p,[MB.round().astype(np.int32)],False,(120,40,54),1);cv2.polylines(p,[MR.round().astype(np.int32)],False,(226,70,66),1);p[int(MR[-1,1])-2:int(MR[-1,1])+3,int(MR[-1,0])+1:int(MR[-1,0])+6]=(246,244,236);L=np.r_[0,np.cumsum(np.hypot(*np.diff(MR,axis=0).T))];q=u*L[-1];cx,cy=int(np.interp(q,L,MR[:,0])),int(np.interp(q,L,MR[:,1]));cv2.circle(p,(cx,cy),4 if int(t*7)%2 else 3,(60,30,8),-1);cv2.circle(p,(cx,cy),2,(255,226,110),-1);v[y:y+2,x:x+w]=(255,206,84)
def clock4(v,t,a,b,x=186,y=26):
    """0 to 4 minutes"""
    k=ss(t,a,b);w,h=72,46;yy=int(lp(-60,y,ss(t,a-.12,a+.04)))
    if yy<2:return
    box(v,x,yy,w,h,(255,206,84));cx,cy=x+20,yy+25;cv2.circle(v,(cx,cy),14,(238,232,214),-1);cv2.circle(v,(cx,cy),14,(20,16,30),1)
    for i in range(int(k*96)+1):an=-math.pi/2+i/96*2*math.pi*4/12.;cv2.line(v,(cx,cy),(int(cx+11*math.cos(an)),int(cy+11*math.sin(an))),(226,60,64),1)
    an=-math.pi/2+k*2*math.pi*4/12.;cv2.line(v,(cx,cy),(int(cx+12*math.cos(an)),int(cy+12*math.sin(an))),(20,16,30),2);txt(v,(x+w-8,yy+18),str(int(k*4+.02)),VT(32),(255,226,140),'rm');txt(v,(x+w-7,yy+33),'MIN',SK,(200,200,190),'ra')
def inset(v,t,k,x=182,y=26,cap='WHAT HE SEES'):
    """what his right eye sees: k = curtain"""
    a,_=view(table(t),156,268,1.12);curtain(a,k,t);s=cv2.resize(a[120:480-20,:],(76,96),interpolation=0) if 0 else cv2.resize(a[100:440],(76,96),interpolation=cv2.INTER_AREA);box(v,x-3,y-3,82,114,(255,206,84));v[y+13:y+109,x:x+76]=s;txt(v,(x+1,y+3),cap,SK,(255,226,160))
def ring(v,x,y,t,col=(255,206,84),r0=10,r1=34):
    for j in range(2):
        p=(t*1.3+j*.5)%1;cv2.ellipse(v,(int(x),int(y)),(int(lp(r0,r1,p)),)*2,0,0,360,col,2 if p<.4 else 1)
def arrows(v,P,p,t,back=False,col=(255,236,170),n=6,sz=6):
    """chevrons running along a road given in world pixels"""
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(n):
        q=((i/n+t*.35)%1);q=1-q if back else q;q*=L[-1];x,y=np.interp(q,L,P[:,0]),np.interp(q,L,P[:,1]);x2,y2=np.interp(q+6,L,P[:,0]),np.interp(q+6,L,P[:,1]);x3,y3=np.interp(q-6,L,P[:,0]),np.interp(q-6,L,P[:,1]);d=np.array([x2-x3,y2-y3]);d=d/(np.hypot(*d)+1e-6)*(-1 if back else 1);o=np.array(p(x,y));nn=np.array([-d[1],d[0]]);pts=np.array([o-d*sz+nn*sz,o,o-d*sz-nn*sz]).round().astype(np.int32);cv2.polylines(v,[pts],False,(40,8,16),5);cv2.polylines(v,[pts],False,col,2)
# ------------------------------------------------ the ride inside
_r=np.random.default_rng(5);TC=[(_r.uniform(0,2*np.pi),_r.uniform(.45,.92),_r.uniform(),_r.integers(8)) for i in range(26)]
TCS=[[cv2.resize(q,(s,s),interpolation=0) for q in Fo._RB[0]] for s in(10,14,20,30,44,64)]
def tunride(t,k,stop):
    n=len(TUN['im']);i=int(round(cl(k)*(n-1)));im=TUN['im'][i].copy();s=float(TUN['s'][i]) if stop is not None else cl(k)*TUN['s'][-1];c_,r,u,f=Tu.cam(s);pr=lambda q:(lambda d:(150+215*(d@r)/max(.05,d@f),250+215*(d@u)/max(.05,d@f),d@f))(np.asarray(q)-c_);far=[];near=[]
    for j,(an,rr,w,kk) in enumerate(TC):
        zz=((w*4.2+1.7*min(t,c['st2']))%4.2)+.25;q=s+zz
        if stop is not None:
            if zz>1.5:continue
            zz=min(zz,1.25);q=s+zz
        if q>Tu._q[-1]-.15:continue
        ctr=Tu.at(q);fw=Tu.at(q)-Tu.at(q-.1);fw/=np.linalg.norm(fw)+1e-9;a=np.cross([0,1,0],fw);a/=np.linalg.norm(a);b=np.cross(fw,a);R=float(np.interp(q,[0,4.3,5.,6.,7.,8.,9.,10.],[1,.9,.46,.42,.37,.31,.24,.16]))*rr*.82;p=ctr+R*(math.cos(an+.3*math.sin(t+j))*a+math.sin(an+.3*math.sin(t+j))*b);x,y,d=pr(p)
        if d<.18:continue
        sz=215*.062*2/d*(1 if q<4.6 else .72);o=int(np.argmin([abs(sz-z_[0].shape[0]) for z_ in TCS]));(far if zz>1.4 else near).append((d,x,y,TCS[o][int(kk+t*3)%8]))
    for d,x,y,z_ in sorted(far,key=lambda q:-q[0]):M.spr(im,z_,x,y)
    x,y,d=pr(Tu.at(s+1.35));w=1 if stop is None else math.exp(-stop*4);x+=7*math.sin(t*3.3)*w;y+=6*math.cos(t*2.7)*w;sz=lp(56,74,k) if stop is None else 74+26*ss(stop,0,.08)+3*math.sin(stop*11);crumb(im,x,y,sz,(t*110)%360 if stop is None else 40+4*math.sin(stop*12),.55,t)
    for d,x2,y2,z_ in sorted(near,key=lambda q:-q[0]):M.spr(im,z_,x2,y2)
    return im,(x,y)
# ------------------------------------------------ glasses, scan, heart, clock
def glasses(v,x,y,s,rot):
    I=Image.fromarray(v);d=ImageDraw.Draw(I);a=math.radians(rot);P=lambda u,w:(x+s*(u*math.cos(a)-w*math.sin(a)),y+s*(u*math.sin(a)+w*math.cos(a)))
    for sg in(-1,1):
        pts=[P(sg*41+31*math.cos(q)*(1 if abs(math.cos(q))<.8 else .97),21*math.copysign(abs(math.sin(q))**.7,math.sin(q))) for q in np.linspace(0,2*math.pi,30)];m=Image.new('1',I.size);ImageDraw.Draw(m).polygon(pts,fill=1);g=np.array(m);z=np.array(I);z[g]=np.clip(z[g]*.86+np.array([22,34,40]),0,255).astype(np.uint8);I=Image.fromarray(z);d=ImageDraw.Draw(I)
        d.line(pts+pts[:1],fill=(16,10,20),width=max(3,int(7*s)));d.line(pts+pts[:1],fill=(176,40,52),width=max(1,int(4*s)));d.line([P(sg*41-14,-10),P(sg*41-22,4)],fill=(255,255,255),width=2);d.line([P(sg*72,-6),P(sg*88,-10)],fill=(16,10,20),width=max(3,int(7*s)));d.line([P(sg*72,-6),P(sg*88,-10)],fill=(176,40,52),width=max(1,int(4*s)))
    d.line([P(-11,-6),P(0,-11),P(11,-6)],fill=(16,10,20),width=max(3,int(7*s)));d.line([P(-11,-6),P(0,-11),P(11,-6)],fill=(176,40,52),width=max(1,int(4*s)));v[:]=np.array(I)
def _us():
    """ultrasound of the fork, on its side as the machine shows it"""
    a=np.rot90(Fo.DL,-1);h,w=190,270;d=cv2.resize(a[40:260,100:420].astype(np.float32),(w,h),interpolation=1);T=np.rot90(np.where((Fo.thick(1.)[:,None]-(X_-Fo.XL[:,None])>0)&(Fo.LUM),1.,0.),-1);pl=cv2.resize(T[40:260,100:420].astype(np.float32),(w,h),interpolation=0)>.5
    sp=np.abs(noise(h,w,.8,3));v=.30+.16*noise(h,w,(1.2,7),5)+.0*d;v=np.where(d<0,.03,v);v=np.where((d>0)&(d<4),.85,v);v=np.where((d>10)&(d<16),.62,v);v=np.where(pl,.62,v)*(.45+.75*sp);v*=np.linspace(1.1,.75,h)[:,None];return ramp(np.clip(v,0,.99),hx('04060a 10161c 26303a 48545e 78868e b0bcc0 eef4f4'),.7).astype(np.uint8),d,pl
US,USD,USP=_us()
def scanm(v,t,q,y0=34):
    h,w=US.shape[:2];x0=8;w=254;v[y0-22:y0+h+8,x0-6:x0+w+6]=(14,14,24);v[y0-20:y0+h+6,x0-4:x0+w+4]=(70,78,96);v[y0-16:y0+h+2,x0-1:x0+w+1]=(6,8,12);n=max(12,int(w*cl(q)));s=np.roll(US,int(t*14)%3-1,0)[:,:w];v[y0:y0+h,x0:x0+n]=s[:,:n];txt(v,(x0+4,y0-14),'RIGHT NECK ARTERY',SK,(150,230,220))
    r=np.random.default_rng(int(t*12)%7)
    fl=(USD[:,:n]<-4)&~dil(USP[:,:n],5);yy,xx=np.nonzero(fl)
    if len(yy):
        p=.45+.55*np.sin(xx*.045+t*9+yy*.02);k=(np.tile(B8+.5,(66,38))[:h,:n][yy,xx]<.20+.55*p);col=np.where((np.abs(xx-150)<34)[:,None],np.array([255,214,70]),np.array([226,44,40]));v[y0:y0+h,x0:x0+n][yy[k],xx[k]]=col[k]
    if n<w:v[y0:y0+h,x0+n:x0+n+3]=(200,255,250)
    if q>=1:
        yy,xx=np.nonzero(USP[:,:w]);cx,cy=int(xx.mean())+x0,int(yy.mean())+y0;cv2.ellipse(v,(cx,cy),(48,26),0,0,360,(255,226,90),2 if int(t*8)%2 else 1);return cx,cy
def clock24(t,k):
    im=CLD.copy();cx,cy,R=150,214,104;d=np.hypot(X_-cx,Y_-cy);k0=(np.hypot(X_-cx-9,Y_-cy-10)<R+11);im[k0]=(im[k0]*.45).astype(np.uint8);a=np.arctan2(Y_-cy,X_-cx)
    q=(d<R+11);im[q]=ramp(np.clip(.52-.32*np.cos(a-.9)+.1*np.sin(d*.7),0,.99),hx('1c2430 3c4a5e 6e8096 a8b8c8 e6eef4'),.8)[q];q=d<R;im[q]=ramp(np.clip(.80-.0011*(X_-cx+Y_-cy),0,.99),hx('8a7c70 c8baa4 ece2cc faf4e4 ffffff'),.8)[q]
    an=((a+np.pi/2)%(2*np.pi))/(2*np.pi);q=(d<R-26)&(an<k)&(BB(H,W)<.62);im[q]=(240,96,80);q=(d<R-26)&(np.abs(an-k)<.006);im[q]=(150,20,34)
    for i in range(24):
        b=i/24*2*math.pi-math.pi/2;r0=R-(16 if i%6==0 else 10);cv2.line(im,(int(cx+r0*math.cos(b)),int(cy+r0*math.sin(b))),(int(cx+(R-5)*math.cos(b)),int(cy+(R-5)*math.sin(b))),(30,24,40),4 if i%6==0 else 2)
    for e in(R,R+11):im[np.abs(d-e)<1.1]=(16,12,24)
    for s,i in(('24',0),('6',6),('12',12),('18',18)):
        b=i/24*2*math.pi-math.pi/2;txt(im,(int(cx+(R-33)*math.cos(b)),int(cy+(R-33)*math.sin(b))),s,VT(32),(30,24,40),'mm')
    b=k*2*math.pi-math.pi/2;tip=(int(cx+(R-44)*math.cos(b)),int(cy+(R-44)*math.sin(b)));cv2.line(im,(cx+3,cy+4),(tip[0]+3,tip[1]+4),(160,140,130),5);cv2.line(im,(cx,cy),tip,(24,18,34),6);cv2.circle(im,(cx,cy),8,(24,18,34),-1);cv2.circle(im,(cx,cy),4,(226,60,64),-1);return im
VIS=(156,268,1.12)
def frame(t):
    if t>DUR-.034:t=DUR-.034
    if t<c['why']:                                                  # out through his right eye
        b=c['back'];v,_=view(table(t),*keys(t,[(0,VIS),(1.0,(160,286,1.22)),(b,(160,286,1.26)),(c['why'],VIS)]))
        k=.03+.60*ss(t,.06,.42)+.24*ss(t,.62,1.05)+.012*math.sin(t*7)*(t>1);k*=1-ss(t,b+.10,b+.60);k=k if t<b+.6 else 0
        curtain(v,k,t);lids(v,1);clock4(v,t,c['four'],b-.02)
        LB(v,t,.10,c['four']-.02,'ONE EYE','WENT DARK',None,RED);LB(v,t,c['four'],b-.03,'FOR','FOUR MINUTES',None,GOLD);LB(v,t,b+.02,c['why']-.03,'THEN IT','CAME BACK',None,GRN)
    elif t<c['says']:                                               # the doctor listens to the right side of his neck
        a=c['why'];im,p=person(BUST,CL,40,t,open=(blink(t),)*2,gaze=(R5(2.2*ss(t,a+.2,a+.5)),0),brow=(.1,.1),worry=.3)
        x,y=p(-44,690);v,q=view(im,*keys(t,[(a,(150,236,1.12)),(a+.5,(132,270,1.36)),(c['says'],(126,276,1.52))]));x,y=q(x,y);u=ss(t,a+.18,a+.48);xx,yy=int(lp(-60,x,u)),int(lp(y+90,y,u)+1.5*math.sin(t*7));steth(v,xx,yy,t if u>=1 else 0)
        handat(v,'flat',xx+4,yy+2,.66,24,True) if 0 else handat(v,'point',xx-9,yy+3,.80,16,True)
        LB(v,t,a+.05,c['says']-.03,'WHY LISTEN','TO HIS NECK?',None,RED)
    elif t<c['now']:                                                # one eye, his right one
        a=c['says'];cu=c['cur'];k=ss(t,cu-.05,cu+.55);sh=.55*k;im,p=person(HEAD,CL,-6,t,open=(1. if t<cu+.5 else 1.,blink(t)),brow=(.1,R5(.5*k)),worry=R5(.6*k),gaze=(0,0));v,q=view(im,*keys(t,[(a,(150,262,1.25)),(cu,(140,268,1.45)),(c['nopain'],(134,272,1.62)),(c['now'],(142,268,1.5))]))
        x0,y0=q(*p(-62,829));x1,y1=q(*p(-13,786));hh=int(lp(0,y1-y0,k))                       # a small black curtain falls over that eye only
        z=(v.shape[1]/HEAD.s)
        cv2.line(v,(x0-7,y0-4),(x1+7,y0-4),(20,10,8),7);cv2.line(v,(x0-7,y0-5),(x1+7,y0-5),(232,184,80),3)
        if hh>1:
            xx=np.arange(max(0,x0),min(VW,x1));hem=(y0+hh+3*np.sin(xx*.16+t*3)).astype(int);yy=np.arange(VH)[:,None];m=np.zeros((VH,VW),bool);m[:,xx]=(yy>=y0-1)&(yy<hem[None]);f=np.clip(.42+.32*np.sin(VXX*.34+.5*np.sin(VYY*.03+t*2)),0,.99);cc=ramp(f,hx('030306 08070f 12101e 201a32 342b4c'),.9);o=dil(m)&~m;v[o]=(150,120,190);v[m]=cc[m]
        LB(v,t,a+.05,c['nopain']-.03,'LIKE A CURTAIN','COMING DOWN',None,RED);LB(v,t,c['nopain'],c['now']-.03,'NO PAIN','',None,GRN)
    elif t<c['follow']:                                             # sharp again
        a=c['now'];v,_=view(table(t),*keys(t,[(a,(176,320,1.5)),(c['follow'],(170,300,1.25))]));lids(v,.15+.85*ss(t,a,a+.2)*(1-.9*math.exp(-((t-a-.62)/.05)**2)));LB(v,t,a+.05,c['follow']-.03,'NOW HE SEES','PERFECTLY',None,GRN)
    elif t<c['down']:                                               # against the stream, from the eye to the neck
        a,li,cm,cr=c['follow'],c['little'],c['comes'],c['car'];zt=a+.95
        if t<zt:
            v,p=view(GW.frame(t,back=True),*keys(t,[(a,(150,250,1.12)),(a+.35,(160,240,1.15)),(zt,(232,190,2.2))]));arrows(v,GW.eye_,p,t,True,n=9,sz=5);ex=p(*GW.D['eye']['c']);ring(v,*ex,t);ptr=None
        else:
            im=GN.frame(t,back=True);v,p=viewL(im,*keys(t,[(zt,(440,230,.95)),(li,(420,236,1.35)),(cm,(400,250,1.45)),(cm+.55,(262,300,1.3)),(cr-.1,(270,600,1.15)),(c['down'],(280,690,1.5))]));arrows(v,GN.eye_,p,t,True,n=16,sz=7)
            if li-.2<t<cm+.3:ring(v,*p(*EXY),t,(255,206,84),24,50)
        LB(v,t,a+.05,li-.04,'FOLLOW THE BLOOD','BACKWARDS',None,GOLD);
        if t>=zt:
            LB(v,t,li,cm-.03,'THE LITTLE ARTERY','TO HIS EYE',p(405,204),RED);LB(v,t,cm+.02,cr-.04,'COMES OFF','A BIG ONE',p(212,430) if t>cm+.6 else None,RED);LB(v,t,cr,c['down']-.02,'THE CAROTID','IN HIS NECK',p(262,800) if 0 else None,RED)
        gauge(v,t,1.,a+.5)
    elif t<c['rode']:                                               # the wall, the crumb
        a,f,y_,m_,b=c['down'],c['fat'],c['years'],c['morn'],c['broke'];g=.10+.90*ss(t,f-.15,y_+.35);q=t-b;im=Fo.scene(t,g,1. if q>=0 else 0,1. if t<m_ else .62);hx_,hy_=Fo.HOLE
        if t>=m_-.3 and q<0:j=ss(t,m_+.3,b);crumb(im,hx_+j*1.6*math.sin(t*46),hy_+j*1.2*math.cos(t*39),29,0,.5*j,t)
        if q>=0:crumb(im,lp(hx_+3,118,ss(q,0,.5)),hy_-10-190*max(0,q)**1.5*1.3,29,q*260,.8,t);[cv2.circle(im,(int(hx_+(8+70*q)*math.cos(i*1.1)),int(hy_-60*q+(6+50*q)*math.sin(i*1.1))),1 if q>.2 else 2,((255,226,130),(240,70,60))[i%2],-1) for i in range(9) if q<.45]
        sx,sy=shake(q,4);v,p=view(im,*keys(t,[(a,(150,300,1.12)),(f,(140,262,1.25)),(y_,(126,240,1.6)),(m_,(126,232,1.65)),(b,(128,218,2.3)),(b+.45,(126,170,1.8))]));v=np.roll(v,(int(sy),int(sx)),(0,1)) if abs(sx)+abs(sy)>1 else v
        if t>=m_:gauge(v,t,1.,-9)
        LB(v,t,a+.05,f-.03,'THE FORK','IN HIS NECK',None,GOLD);LB(v,t,f,m_-.04,'FAT BUILT UP','FOR YEARS',p(92,250) if t>f+.4 else None,GOLD);LB(v,t,m_,b-.03,'THIS MORNING','',None,RED);LB(v,t,b,c['rode']-.02,'A CRUMB','BROKE OFF',None,RED);flash(v,q-.0) if 0<=q<.05 else None
    elif t<c['noblood']:                                            # the ride
        a,tu,s1,s2=c['rode'],c['turn'],c['stuck'],c['st2'];z=a+.86
        if t<z:                                                     # up the glass neck, beside the crumb
            u0=GN.ufork('eye_');u=lp(u0+.03,.60,ss(t,a-.25,z+.25));im=GN.frame(t);x,y=GN.at('eye_',u)
            for i in range(1,8):xx,yy=GN.at('eye_',max(u0,u-.012*i));cv2.circle(im,(int(xx),int(yy)),max(1,5-i//2),(255,214,130) if i<3 else (240,150,80),-1)
            crumb(im,x,y,22,t*300,.95,t);v,p=viewL(im,x+40,y-40,lp(1.35,1.7,ss(t,a,z)));gauge(v,t,1.,-9);mu=u
            for i in range(9):r=np.random.default_rng(i);xx=int(r.integers(6,264));yy=int((r.integers(0,480)+t*620)%480);cv2.line(v,(xx,yy),(xx,yy+int(r.integers(14,40))),(110,160,200),1)
        else:
            e=s2+.02;k=(t-z)/(e-z);k=lp(k,k*k*(3-2*k),.35);kk=np.interp(k,[0,.40,.72,1],[0,.36,.78,1]);st=None if t<e else t-e;im,pc=tunride(t,kk,st);sx,sy=shake(st,8) if st is not None else (0,0);v,p=view(im,150+3*math.sin(t*2.2)+sx,250+3*math.cos(t*1.9)+sy,lp(1.13,1.25,cl(kk)) if st is None else 1.25+.12*ss(st,0,.4));mu=lp(.60,.97,kk);gauge(v,t,1. if st is None else max(0,1-st*5),-9)
            if st is not None and st<.6:edge(v,(150,14,34))
            if tu-.05<t<tu+.62:
                w=ss(t,tu-.05,tu+.1);k2=.36
                q=t*2.2%1;[cv2.polylines(v,[np.array([(196+i*13,218),(206+i*13,230),(196+i*13,242)],np.int32)],False,cc,th) for i in range(3) if (q*3)>=i for cc,th in(((30,6,12),6),((255,226,110),3))]
        mini(v,t,mu)
        LB(v,t,a+.04,tu-.04,'IT RIDES','THE BLOOD UP',None,RED);LB(v,t,tu,s1-.03,'IT TURNS','TO THE EYE',None,GOLD);LB(v,t,s1+.05,c['noblood']-.03,'STUCK','',None,RED)
    elif t<c['most']:                                               # the eye loses its picture, then gets it back
        a,n_,b,l=c['noblood'],c['nopic'],c['broke2'],c['light'];jam=1. if t<b+.05 else 0.;lit=1-ss(t,a+.15,n_+.35) if t<b else ss(t,b+.35,l+.45);im=Ey.eye(t,lit,jam,cl((t-b)/1.2));v,p=view(im,*keys(t,[(a,(100,238,1.7)),(n_,(132,236,1.14)),(b-.15,(128,238,1.19)),(b+.1,(88,244,1.75)),(l+.15,(150,236,1.14)),(c['most'],(150,236,1.12))]))
        gauge(v,t,(0 if t<b else ss(t,b+.05,l+.5)),-9);inset(v,t,(lp(.0,1.02,ss(t,a+.2,n_+.3)) if t<b+.3 else 1.02*(1-ss(t,l-.05,l+.45))),188,72 if 0 else 26)
        if t<b:edge(v,(130,12,30))
        LB(v,t,a+.05,n_-.03,'NO BLOOD','',None,RED);LB(v,t,n_,b-.33,'NO PICTURE','',None,RED);LB(v,t,b-.28,l-.03,'THE CRUMB','BREAKS UP',None,GOLD);LB(v,t,l,c['most']-.03,'THE LIGHT','CAME BACK',None,GRN)
    elif t<c['so']:                                                 # the wide road goes to the brain
        a,b=c['most'],c['brain'];h=ss(t,b,b+.5);im=GW.frame(t,hot='brain_' if t>b else None,hotk=h*(.7+.3*math.sin(t*7)));
        if t>b:
            bm=GW.D['brain']['m']&~GW.ves;w=((X_-150)*.9)**2+((Y_-125)*1.1)**2;k=bm&(np.abs(np.sqrt(w)-((t-b)*130)%150)<13)&(BB(H,W)<.5);im[k]=np.clip(im[k]*.7+np.array([255,190,120])*.35,0,255).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(236,170,1.7)),(b-.1,(160,250,1.14)),(c['so'],(136,170,1.45))]));arrows(v,GW.brain_ if t>b-.4 else GW.eye_,p,t,False,n=9,sz=6 if t>b-.4 else 4)
        LB(v,t,a+.05,b-.04,'ONLY A LITTLE','GOES TO THE EYE',None,GOLD);LB(v,t,b,c['so']-.03,'MOST GOES','TO THE BRAIN',None,RED)
    elif t<c['glass']:                                              # the next crumb
        a,n_=c['so'],c['next']
        if t<n_+.22:
            im=Fo.scene(t,1.,1.,.8);x,y=Fo.HOLE2;crumb(im,x+2.2*math.sin(t*41),y+1.6*math.cos(t*37),29,6*math.sin(t*20),.8,t);v,p=view(im,*keys(t,[(a,(130,236,1.7)),(n_+.2,(132,246,2.4))]));ring(v,*p(x,y),t,(255,90,90),22,54);LB(v,t,a+.05,n_+.18,'THE NEXT CRUMB','',None,RED)
        else:
            z=n_+.22;u=lp(GW.ufork('brain_'),1.,ss(t,z-.05,c['glass']-.12));im=GW.frame(t,hot='brain_',hotk=.6);q=u>.97;bm=GW.D['brain']['m']
            if u>.8:x,y=GW.at('brain_',1.);k=bm&(np.hypot(X_-x-10,Y_-y+8)<46*ss(u,.8,1.))&(BB(H,W)<.62);im[k]=(im[k]*.35+np.array([120,8,26])).clip(0,255).astype(np.uint8)
            x,y=GW.at('brain_',u);crumb(im,x,y,15,t*300,1.,t);v,p=view(im,*keys(t,[(z,(150,230,1.4)),(c['glass'],(130,160,1.7))]));edge(v,(150,14,34));LB(v,t,z+.02,c['glass']-.03,'COULD GO','TO THE BRAIN',None,RED)
    elif t<c['eye']:                                                # not glasses
        a,b=c['glass'],c['ng'];im,p=person(HEAD,CL,-6,t,open=(blink(t),)*2,gaze=(0,R5(1.*(t<b))),brow=(.2,.2));v,q=view(im,*keys(t,[(a,(150,236,1.15)),(b,(150,232,1.28)),(c['eye'],(150,240,1.2))]));x,y=q(*p(0,808));u=ss(t,a+.12,a+.38);f=t-b-.12;s=q(*p(36.5,808))[0]-q(*p(-36.5,808))[0];s=s/82.
        gx,gy,gr=(x,lp(-60,y+1,u),0) if f<0 else (x+250*f,y-190*f+620*f*f,f*420);glasses(v,gx,gy,s,gr);bx=card(v,t-a-.2,'BUY NEW','GLASSES',308);cross(v,t-b-.02,*bx)
    elif t<c['warn']:                                               # the back of the eye looks normal
        a=c['eye'];v,_=view(Ey.fundus(t,.25+.75*ss(t,a,a+.35)),*keys(t,[(a,(150,250,1.10)),(c['warn'],(156,246,1.19))]));LB(v,t,a+.08,c['warn']-.03,'HIS EYE CAN','LOOK NORMAL',None,GRN)
    elif t<c['spec']:                                               # a warning stroke
        a,b=c['warn'],c['tia'];im=GW.frame(t,hot='eye_',hotk=.6+.4*math.sin(t*9));k=GW.D['brain']['m']&~GW.ves&(BB(H,W)<.30+.22*math.sin(t*9));im[k]=np.clip(im[k]*.55+np.array([190,20,40])*.5,0,255).astype(np.uint8);v,p=view(im,*keys(t,[(a,(160,180,1.35)),(b,(156,220,1.15)),(c['spec'],(160,200,1.25))]))
        ring(v,*p(*GW.D['eye']['c']),t,(255,206,84),14,40);edge(v,(150,14,34));LB(v,t,a+.05,b-.03,'THIS WAS A','WARNING STROKE',None,RED);LB(v,t,b,c['spec']-.03,'A TIA','',None,RED)
    elif t<c['scan']:
        a,b=c['spec'],c['day'];v,_=view(clock24(t,.995*ss(t,a+.10,b+.45)),*keys(t,[(a,(150,236,1.12)),(c['scan'],(150,232,1.24))]));LB(v,t,a+.05,b-.03,'HE NEEDS','A SPECIALIST',None,GOLD);LB(v,t,b,c['scan']-.03,'WITHIN A DAY','',None,RED)
    elif t<c['heart']:                                              # scan the right side of his neck
        a=c['scan'];im,p=person(BUST,CLD,40,t,open=(blink(t),)*2,gaze=(3,0));v,q=view(im,*keys(t,[(a,(122,268,1.3)),(c['heart'],(124,276,1.4))]));x,y=q(*p(-44,688));x-=2;y+=int(3*math.sin(t*6))
        I=Image.fromarray(v);d=ImageDraw.Draw(I);d.line((x-20,y+22,-30,y+100),fill=(14,16,26),width=9);d.line((x-20,y+22,-30,y+100),fill=(150,164,180),width=5);d.polygon([(x-6,y-12),(x+12,y+2),(x-18,y+34),(x-36,y+20)],fill=(224,232,238),outline=(16,18,30));d.polygon([(x-6,y-12),(x+12,y+2),(x+6,y+9),(x-12,y-5)],fill=(60,120,150),outline=(16,18,30));v[:]=np.array(I);handat(v,'point',x-16,y+16,.80,20,True);scanm(v,t,ss(t,a+.05,a+.32));LB(v,t,a+.05,c['heart']-.03,'1. SCAN','THE NECK',None,GRN,236)
    elif t<c['last']:                                               # and the heart
        a=c['heart'];im=CH.copy();heart(im,t,'beat');panel_ecg(im,t,lambda T:'n',False);v,_=view(im,*keys(t,[(a,(150,240,1.2)),(c['last'],(150,236,1.32))]));LB(v,t,a+.05,c['last']-.03,'2. CHECK','THE HEART',None,GRN)
    else:                                                           # the table again; the hem twitches; loop
        a,b,d,f=c['last'],c['up'],c['dont'],c['fall'];v,_=view(table(t if t<DUR-.7 else t-DUR),*keys(t,[(a,(160,286,1.26)),(b+.6,VIS),(DUR,VIS)]));k=.80*(1-ss(t,b,b+.5));tw=.085*ss(t,d,d+.12)+.05*abs(math.sin((t-d)*5.5))*(t>d)+.10*math.exp(-((t-f-.12)/.10)**2);k=max(k,tw)
        if t>DUR-.35:k=lp(k,.03,ss(t,DUR-.35,DUR-.05))
        curtain(v,k,t if t<DUR-.7 else t-DUR);lids(v,1);LB(v,t,a+.06,d-.04,'THE CURTAIN','WENT BACK UP',None,GRN);LB(v,t,d,DUR-.35,"DON'T WAIT FOR",'IT TO FALL AGAIN',None,RED)
    return cuts(v,t,C,['why','says','now','follow','down','rode','noblood','most','so','glass','eye','warn','spec','scan','heart','last',c['rode']+.86,c['next']+.22])
VYY,VXX=np.mgrid[0:VH,0:VW].astype(float)
if __name__=='__main__':main('crumb',frame,DUR,sys.argv)
