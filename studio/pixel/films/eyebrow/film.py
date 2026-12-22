import sys;sys.path[:0]=['/home/claude/px/vid/eyebrow','/home/claude/px']
from wires import *
import wires as Wi
C,DUR=cues('eyebrow',dict(but=('but one',0,-.06),why=('why is',0,-.06),two=('two men',0,-.10),same=('same droopy',0,-.05),ask=('ask them',0,-.06),up=('look up',0,-.02),
  cant=('this one',0,-.08),half=('his whole',0,-.05),fore=('forehead',0,-.04),eye=('eye',0,-.05),mouth=('mouth',1,-.04),can=('this one',1,-.08),wr=('his forehead',0,-.05),
  wires=('now look',0,-.08),bottom=('the bottom',0,-.05),one=('from one',0,-.04),both=('but your',0,-.06),fromboth=('from both',0,-.04),
  nerve=('so if',0,-.08),cut=('cut',0,.02),goes=('everything',0,-.03),too=('forehead',3,-.05),bell=('thats bells',0,-.05),
  ster=('steroids',0,-.08),days=('within three',0,-.04),prot=('and protect',0,-.08),shut=('because it',0,-.04),
  dam=('damage is',0,-.77),here=('up here',0,-.06),drops=('the mouth',0,-.05),still=('and the',0,-.05),other=('the other',0,-.10),
  brow=('so the',0,-.08),isnt=('isnt good',0,-.02),fine=('its telling',0,-.08),brain=('the brain',2,-.06),
  stroke=('think stroke',0,-.06),go=('go now',0,-.05),look=('look up',1,-.08),ifit=('if it',0,-.05),you=('you move',0,-.03)),tail=1.1)
HEAD=dict(A=Man('head','A'),B=Man('head','B'));EYES=dict(A=Man('eyes','A'),B=Man('eyes','B'))
r5=lambda x:round(float(x)*16)/16
def blink(t):p=(t*.37+.2)%1;return 0. if p>.965 else 1.
def pil(im):return Image.fromarray(im)
# ------------------------------------------------------------ places
def mk_bath():
    """morning mirror: dark green tiles, a warm bulb rail above"""
    w,h=38,30;gy=(Y_//h).astype(int);ux=(X_+gy%2*19)%w;uy=Y_%h;r=np.random.default_rng(8);T_=r.normal(0,1,(40,40));ton=T_[gy,((X_+gy%2*19)//w).astype(int)]
    lt=np.exp(-((X_-150)**2/(2*150.**2)+(Y_-10)**2/(2*210.**2)));v=.20+.42*lt+.035*ton+.03*noise(H,W,2,4)+.12*np.exp(-((ux-9)/5)**2-((uy-7)/3.5)**2)-.10*(uy>h-6)-.06*(ux>w-6)
    im=ramp(np.clip(v,0,.99),hx('06171a 0b2a2c 124244 1c5c5a 2c7a72 46988a 72b8a2 a8d8c0 d8f2e0'),.9);g=(ux<1.5)|(uy<1.5);im[g]=(8,24,26);g=(uy>=1.5)&(uy<2.5)&(ux>2)&(ux<w-2);im[g]=np.minimum(255,im[g].astype(int)+22).astype(np.uint8)
    im[24:44]=ramp(np.clip(.62-.03*np.abs(Y_-31)+.03*noise(H,W,1.2,5),0,.99),hx('2c1a10 5a3a1e 8a6030 b88a48 dcb670 f4dea4'),.9)[24:44];im[23]=im[44]=(14,8,8)
    for x in range(22,W,51):
        k=np.hypot(X_-x,Y_-34);g=(k<44)&(BT<.55*(1-k/44));im[g]=np.clip(im[g]*.6+np.array([255,214,130])*.45,0,255).astype(np.uint8);cv2.circle(im,(x,34),10,(60,34,14),-1);cv2.circle(im,(x,34),9,(255,220,140),-1);cv2.circle(im,(x-1,33),6,(255,246,214),-1);cv2.circle(im,(x-3,31),2,(255,255,255),-1)
    return im
def mk_bg2(p1,seed):
    im=bgd(p1,seed,(80,150,150))
    for x in range(-200,W+200,26):cv2.line(im,(x,0),(x+190,H),tuple(int(q) for q in im[200,150]*.82),1)
    return im
BATH=mk_bath();BGA=mk_bg2('0a2028 10323c 184852 24626a 348086 54a09e',4);BGB=mk_bg2('1c0c22 2e1434 441f4a 5e2e60 7c4278 a06094',9)
def mk_desk():
    g=noise(H,W,(1.) ,3);yy=(Y_+7*np.sin(X_*.02)+5*noise(H,W,30,5));v=.42+.07*np.sin(yy*.55+3*noise(H,W,40,6))+.05*np.sin(yy*1.7)+.03*g+.16*np.exp(-((X_-70)**2+(Y_-120)**2)/(2*150.**2));im=ramp(np.clip(v,0,.99),hx('1c0c0a 341810 502818 6e3a20 8e502c aa6a3c c48852'),.9)
    for y in(0,132,262,398):im[y:y+2]=(20,8,8);im[y+2]=(150,96,58)
    return im
DESK=mk_desk()
def bright(im,k):return np.clip(im*np.array(k),0,255).astype(np.uint8)
def chev(v,x,y,c,q):
    for j in range(3):
        a=(q*2-j*.22)%1;yy=int(y-j*13-4*a);col=c if a<.6 else tuple(int(z*.45) for z in c);P=np.array([(x-12,yy+8),(x,yy-3),(x+12,yy+8),(x+12,yy+14),(x,yy+3),(x-12,yy+14)],np.int32);cv2.fillPoly(v,[P],col);cv2.polylines(v,[P],True,(14,12,20),1)
def ring(v,x,y,rx,ry,c,t,a0=1.):
    p=1+.05*math.sin(t*9);x,y=int(x),int(y);s=(int(rx*p*a0),int(ry*p*a0));cv2.ellipse(v,(x,y),s,0,0,360,(14,10,18),5);cv2.ellipse(v,(x,y),s,0,0,360,c,2)
# ------------------------------------------------------------ props
def brush(im,x,y,rot,foam=1.):
    L_=150;h,w=40,L_;a=np.zeros((h,w,3),np.uint8);m=np.zeros((h,w),bool);yy,xx=np.mgrid[0:h,0:w]
    hw=np.interp(xx[0],[0,4,60,95,112,149],[3,5.5,5,2.6,3.4,3.4]);hb=np.abs(yy-24)<hw[None];v=np.clip(.85-(yy-24+hw[None])/(2*hw[None])*.7,0,.99);b=np.tile(B8,(6,20))[:h,:w];P=hx('06302e 0c5650 148678 2cb8a0 74e4cc d8fff2');a[hb]=P[np.clip((v*6+b*.8).astype(int),0,5)][hb];m|=hb
    gr=hb&(xx>12)&(xx<58)&(xx%7<2);a[gr]=(240,248,244);br=(xx>116)&(xx<146)&(yy>9)&(yy<21);a[br]=np.where((xx%4<2)[...,None],(236,246,250),(120,196,226))[br];m|=br
    n=noise(h,w,2,3);fo=(((xx-131)/19)**2+((yy-9)/6.5)**2+n*.13<1)&(foam>0);a[fo]=np.where((yy<8)[...,None],(255,255,255),(206,226,238))[fo];m|=fo
    pasta(im,a,m,131,18,x,y,1.,rot,(10,14,20))
def drops(im,q,x,y,n=14,seed=2):
    r=np.random.default_rng(seed)
    for i in range(n):
        vx,vy=r.uniform(-120,40),r.uniform(-150,-20);k=q*r.uniform(.85,1.1);px,py=x+vx*k,y+vy*k+330*k*k
        if 0<k<.8:cv2.circle(im,(int(px),int(py)),3 if i%3==0 else 2,(20,40,46),-1);cv2.circle(im,(int(px),int(py)),2 if i%3==0 else 1,(250,254,255),-1)
def clockf(v,x,y,r,ang,rim=(150,164,172)):
    x,y=int(x),int(y);cv2.circle(v,(x+3,y+4),r+2,(8,6,10),-1);cv2.circle(v,(x,y),r+2,(18,16,24),-1);cv2.circle(v,(x,y),r+1,rim,-1);cv2.circle(v,(x,y),r-r//9,(18,16,24),-1);k=(np.hypot(np.arange(v.shape[1])[None]-x,np.arange(v.shape[0])[:,None]-y)<r-r//9-.5);v[k]=(240,234,216)
    for i in range(12):
        a=i*math.pi/6;q=.78 if i%3 else .66;cv2.line(v,(int(x+r*q*math.sin(a)),int(y-r*q*math.cos(a))),(int(x+r*.84*math.sin(a)),int(y-r*.84*math.cos(a))),(60,52,66),2 if i%3==0 else 1)
    a=ang/12;cv2.line(v,(x,y),(int(x+r*.46*math.sin(a)),int(y-r*.46*math.cos(a))),(22,18,30),4);cv2.line(v,(x,y),(int(x+r*.70*math.sin(ang)),int(y-r*.70*math.cos(ang))),(22,18,30),2);cv2.circle(v,(x,y),3,(224,40,56),-1)
def mk_blister(gone):
    h,w=132,196;yy,xx=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,1.2,4);v=.62+.10*np.sin((xx+yy)*.5)*np.sin((xx-yy)*.5)+.05*n-.0016*(yy-20)-.0008*xx;b=np.tile(B8,(20,30))[:h,:w];P=hx('2c3440 4c5866 74828e 9caab4 c2ced4 e2eaec ffffff');a=P[np.clip((v*7+b*.8).astype(int),0,6)];m=(np.abs(xx-w/2)<w/2-1)&(np.abs(yy-h/2)<h/2-1);a[(np.abs(yy-h/2)<.8)&(xx%6<3)]=(90,104,116)
    for i in range(8):
        cx,cy=27+47*(i%4),36+60*(i//4);d=np.hypot(xx-cx,yy-cy);g=i in gone;rm=d<21;vv=.55+.28*((cy-yy)+(cx-xx))/30;a[rm]=hx('3a4652 62707c 90a0aa bcc8ce e6eef0')[np.clip((vv*5+b*.8).astype(int),0,4)][rm]
        k=d<16
        if g:
            a[k]=hx('12161e 1e2630 2e3844')[np.clip(((.5-.02*(cy-yy))*3+b*.8).astype(int),0,2)][k]
            for j in range(9):
                an=j*.7;p=np.array([(cx+17*math.cos(an),cy+17*math.sin(an)),(cx+9*math.cos(an+.2),cy+9*math.sin(an+.2)),(cx+17*math.cos(an+.4),cy+17*math.sin(an+.4))],np.int32);cv2.fillPoly(a,[p],(214,224,228));
        else:
            t_=d<13;tv=.80+.02*((cy-yy)+(cx-xx)*.6);a[k]=(150,166,176);a[t_]=hx('a89c8c ccc2b0 e8e0d0 faf6ec ffffff')[np.clip((tv*5-.8+b*.8).astype(int),0,4)][t_];cv2.line(a,(int(cx-9),int(cy)),(int(cx+9),int(cy)),(150,138,124),1);cv2.ellipse(a,(int(cx-5),int(cy-7)),(6,3),-30,0,360,(255,255,255),-1)
        cv2.circle(a,(int(cx),int(cy)),21,(70,84,96),1)
    a[(yy<2)|(xx<2)]=(244,250,250);return a,m
BL=[mk_blister(g) for g in((),(5,),(5,2),(5,2,7))]
def tablet(im,x,y,r,rot,sq=1.):
    x,y=int(x),int(y);cv2.ellipse(im,(x+4,y+7),(r+1,max(3,int(r*sq))),0,0,360,(30,14,10),-1);h=max(2,int(6*(1-sq)+3));cv2.ellipse(im,(x,y+h),(r+1,max(3,int(r*sq))+1),0,0,360,(24,16,16),-1);cv2.ellipse(im,(x,y+h),(r,max(3,int(r*sq))),0,0,360,(178,164,148),-1);cv2.ellipse(im,(x,y),(r+1,max(3,int(r*sq))+1),0,0,360,(24,16,16),-1);cv2.ellipse(im,(x,y),(r,max(3,int(r*sq))),0,0,360,(238,230,216),-1);cv2.ellipse(im,(x-1,y-1),(r-3,max(2,int(r*sq)-3)),0,0,360,(252,248,240),-1);c,s=math.cos(rot),math.sin(rot);cv2.line(im,(int(x-c*r*.7),int(y-s*r*.7*sq)),(int(x+c*r*.7),int(y+s*r*.7*sq)),(176,160,142),2)
def desk(t):
    c=C;a=c['ster'];im=DESK.copy();ts=[a+.18,a+.46,a+.74];n=sum(t>q for q in ts);b,m=BL[n];j=0
    for q in ts:
        if 0<t-q<.12:j=3
    A=(150,322);pasta(im,np.zeros_like(b)+np.array([16,8,8],np.uint8),m,98,66,A[0]+5,A[1]+8+j,1.12,-9);pasta(im,b,m,98,66,A[0],A[1]+j,1.12,-9,(18,18,26))
    for i,(q,cx,cy,ex) in enumerate(((ts[0],74,96,64),(ts[1],121,36,158),(ts[2],168,96,238))):
        if t>q:
            th=math.radians(9);dx,dy=(cx-98)*1.12,(cy-66)*1.12;x0,y0=A[0]+dx*math.cos(th)+dy*math.sin(th),A[1]-dx*math.sin(th)+dy*math.cos(th);k=cl((t-q)/.38);x=lp(x0,ex,k);y=lp(y0,236+6*(i==1),k)-70*math.sin(k*math.pi);tablet(im,x,y,17,k*7+i,abs(math.cos(k*9.4))*.7+.3 if k<1 else .86)
    return im
def eyecare(t):
    c=C;a,s=c['prot'],c['shut'];M_=EYES['A'];tp=s+.28;q=t-a
    lo=.98 if t<tp-.1 else lp(.98,0,ss(t,tp-.1,tp+.04));ll=1-ss(t,a+.10,a+.24)+ss(t,a+.42,a+.55)-ss(t,s-.05,s+.08)
    f=M_.face(open=(r5(lo),r5(max(0,ll))),brow=(-.35,-.05),lag=1. if lo>.5 else .3,droop=1,roll=r5(.9*(1-max(0,ll))) if lo>.3 else 0);im=f.copy()
    x,y=M_.px(-36.5,808.5)
    # dropper
    dq=ss(t,a-.02,a+.22)*(1-ss(t,s-.12,s+.12));yb=lp(-90,y-56,dq);xb=x-6
    if dq>0:
        for (y0,y1,w0,w1,c1,c2,c3) in((-96,-34,15,15,(20,70,120),(52,140,206),(150,214,246)),(-34,-22,17,17,(170,184,196),(226,234,238),(255,255,255)),(-22,-6,10,5,(150,170,186),(214,228,236),(255,255,255)),(-6,2,3,2,(150,170,186),(214,228,236),(255,255,255))):
            P=np.array([(xb-w0,yb+y0),(xb+w0,yb+y0),(xb+w1,yb+y1),(xb-w1,yb+y1)],np.int32);cv2.fillPoly(im,[P],c2);cv2.fillPoly(im,[np.array([(xb+w0*.35,yb+y0),(xb+w0,yb+y0),(xb+w1,yb+y1),(xb+w1*.35,yb+y1)],np.int32)],c1);cv2.line(im,(int(xb-w0*.55),int(yb+y0+2)),(int(xb-w1*.55),int(yb+y1-2)),c3,3 if w0>8 else 1);cv2.polylines(im,[P],True,(12,14,22),2)
        for i in range(2):
            u=(t-(a+.26+i*.34))/.16
            if 0<=u<1:yy=lp(yb+4,y-2,u*u);cv2.ellipse(im,(int(xb+2),int(yy)),(5,7),0,0,360,(12,50,80),-1);cv2.ellipse(im,(int(xb+2),int(yy)),(4,6),0,0,360,(110,206,240),-1);cv2.circle(im,(int(xb),int(yy-2)),1,(255,255,255),-1)
            elif 1<=u<3.2:
                k=(u-1)/2.2;cv2.ellipse(im,(int(x),int(y)),(int(6+24*k),int(2+7*k)),0,0,360,(220,248,255),1)
                for j in range(6):an=-math.pi*(j+.5)/6;cv2.circle(im,(int(x+34*k*math.cos(an)),int(y+26*k*math.sin(an)+20*k*k)),2 if k<.5 else 1,(190,240,255),-1)
    if a+.45<t<tp:    # wet shine along the lower lid
        for j in range(9):xx=x-24+j*6;yy=y+8-.012*(xx-x)**2;im[int(yy):int(yy)+2,int(xx):int(xx)+4]=(214,246,255)
    if t>tp:
        for l,(ln,wd,dy,ro,t0) in enumerate(((116,23,-7,7,tp),)):
            k=ss(t,t0,t0+.10)
            if k<=.05:continue
            w_=max(6,int(ln*k));n=noise(wd,140,.8,5+l)[:,:w_];yy,xx=np.mgrid[0:wd,0:w_];vv=.80+.05*n-.16*((xx%5<1)|(yy%5<1))-.10*(yy/wd)+.06*np.exp(-((yy-wd*.45)/5)**2);b=np.tile(B8,(5,18))[:wd,:w_];ta=hx('8a7a68 b8a690 d8c8b0 ece0cc f8f2e4 fffdf6')[np.clip((vv*6+b*.8).astype(int),0,5)];mm=np.ones((wd,w_),bool);mm[:,:2]=(yy[:,:2]%4<2)
            if k>.98:mm[:,-2:]=(yy[:,:2]%4<2)
            pasta(im,ta*0+np.array([120,62,48],np.uint8),mm,w_/2,wd/2,x+2-(ln-w_)/2,y+dy+3,1.,ro);pasta(im,ta,mm,w_/2,wd/2,x+2-(ln-w_)/2,y+dy,1.,ro,(96,64,50))
    return im,(x,y)
# ------------------------------------------------------------ ambulance at night
def mk_amb():
    h,w=170,270;I=Image.new('RGB',(w,h));d=ImageDraw.Draw(I);ol=(12,12,22);k=Image.new('L',(w,h));e=ImageDraw.Draw(k)
    body=[(10,26),(176,26),(182,34),(206,40),(238,80),(258,90),(262,100),(262,136),(10,136)];d.polygon(body,fill=(1,1,1));e.polygon(body,fill=1);m=np.array(k)>0;yy,xx=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,1,3)
    v=.86-.0030*(yy-26)-.0006*xx+.015*n;v-=.22*(yy>118);v+=.10*(np.abs(yy-31)<3);b=np.tile(B8,(22,34))[:h,:w];a=hx('2a3044 525c74 8490a4 b4bfca d8e0e6 f2f6f8 ffffff')[np.clip((v*7+b*.8).astype(int),0,6)]
    s=m&(yy>84)&(yy<104);a[s]=np.where(((xx//11+(yy//10))%2==0)[...,None],(222,44,56),(255,214,60))[s];s=m&(yy>104)&(yy<108);a[s]=(34,60,140)
    a[~m]=0;I=Image.fromarray(a);d=ImageDraw.Draw(I)
    d.polygon([(186,46),(204,46),(229,80),(186,80)],fill=(24,52,84),outline=ol);d.polygon([(189,49),(198,49),(204,77),(189,77)],fill=(74,140,182));d.line([(200,49),(214,77)],fill=(150,210,236),width=3)
    d.line([(181,34),(181,134)],fill=ol,width=2);d.line([(233,82),(233,134)],fill=(90,100,120),width=1);d.rectangle((188,90,198,93),fill=ol);d.line([(100,26),(100,134)],fill=(120,132,150),width=1)
    d.rectangle((20,40,86,70),fill=(24,40,66),outline=ol);d.rectangle((22,42,84,50),fill=(255,232,160));d.rectangle((22,51,84,68),fill=(210,178,108));d.line([(53,41),(53,69)],fill=ol,width=2);d.ellipse((60,50,72,62),fill=(70,52,60));d.rectangle((57,61,75,68),fill=(36,120,120))
    d.rectangle((250,98,261,110),fill=(255,244,190),outline=ol);d.rectangle((10,92,14,112),fill=(200,30,40),outline=ol);d.rectangle((8,128,264,138),fill=(38,42,58),outline=ol)
    d.rectangle((118,20,172,27),fill=(40,44,60),outline=ol);a=np.array(I);txt(a,(141,62),'AMBULANCE',SK,(200,30,44),'mm');a[18:28,20:60]=np.where((yy[18:28,20:60]>19)[...,None],(60,66,86),0);m|=a.any(-1);
    d=ImageDraw.Draw(I);
    for cx in(58,216):cv2.circle(a,(cx,138),25,ol,-1);m|=np.hypot(xx-cx,yy-138)<22
    cv2.polylines(a,[np.array(body,np.int32)],True,ol,2);return a,m
AMB=mk_amb()
def mk_night():
    w=900;r=np.random.default_rng(4);yy,xx=np.mgrid[0:H,0:w].astype(float);im=ramp(np.clip(.08+.75*(yy/310)**1.6+.05*noise(H,w,9,3),0,.99),hx('080a20 101432 1c2048 302a5e 4c3670 704680 985a86'),.9);I=Image.fromarray(im);d=ImageDraw.Draw(I);x=0
    while x<w:
        bw=int(r.integers(44,92));bh=int(r.integers(110,250));c=[(22,22,46),(30,26,54),(18,26,48)][r.integers(3)];d.rectangle((x,318-bh,x+bw,320),fill=c,outline=(8,8,20));d.line((x+2,320-bh,x+2,318),fill=tuple(q+18 for q in c),width=2)
        for y in range(326-bh,304,17):
            for q in range(x+8,x+bw-9,13):
                if r.random()<.5:d.rectangle((q,y,q+6,y+9),fill=(255,206,112) if r.random()<.75 else (120,176,214))
        x+=bw+int(r.integers(0,8))
    for x in range(20,w,150):d.rectangle((x,150,x+4,320),fill=(12,12,24));d.rectangle((x,150,x+34,154),fill=(12,12,24));d.ellipse((x+22,152,x+42,162),fill=(255,238,180))
    return np.array(I)
NIGHT=mk_night()
def road(t):
    c=C;a=c['stroke'];q=t-a;im=np.zeros((H,W,3),np.uint8);o=int(80+q*260)%(900-W);im[:]=NIGHT[:,o:o+W]
    rd=Y_>318;g=noise(H,W,(.7),6);sx=np.roll(g,-int(t*600)%W,1);im[rd]=ramp(np.clip(.32+.06*sx+.10*np.exp(-((Y_-400)/40)**2),0,.99),hx('0c0e18 161a28 22283a 30384c 424c60'),.9)[rd];im[318:324]=(120,126,140);im[324:326]=(12,12,20)
    k=(np.abs(Y_-452)<4)&(((X_+t*620)%90)<52);im[k]=(240,232,196)
    x=lp(-250,34,ss(q,-.05,.42))+4*math.sin(t*7)+ (520*max(0,q-1.32)**1.5);y=248+2*math.sin(t*31);bl=int(t*7)%2;am,mk=AMB;am=am.copy()
    for (x0,x1,cc) in((120,144,(60,120,255) if bl else (30,40,90)),(146,170,(90,20,34) if bl else (255,60,70))):am[8:21,x0:x1]=cc;am[8:11,x0:x1]=np.minimum(255,np.array(cc)+90)
    mk=mk.copy();mk[8:21,120:170]=True
    cv2.ellipse(im,(int(x+116),int(y+141)),(116,8),0,0,360,(6,6,14),-1);pasta(im,am,mk,0,0,x,y,.86,0,(8,8,16))
    for cx in(58,216):
        X0,Y0=int(x+cx*.86),int(y+138*.86);cv2.circle(im,(X0,Y0),19,(8,8,14),-1);cv2.circle(im,(X0,Y0),17,(38,40,52),-1);cv2.circle(im,(X0,Y0),11,(176,186,198),-1);cv2.circle(im,(X0,Y0),9,(110,120,136),-1)
        for j in range(5):an=t*24+j*1.257;cv2.line(im,(X0,Y0),(int(X0+9*math.cos(an)),int(Y0+9*math.sin(an))),(214,222,230),2)
    lx,ly,col=(x+114,y+10,(70,130,255)) if bl else (x+136,y+10,(255,60,70));gd=np.hypot(X_-lx,(Y_-ly)*1.1);k=(gd<135)&(BT<.62*(1-gd/135));im[k]=np.clip(im[k]*.5+np.array(col)*.6,0,255).astype(np.uint8)
    hb=(X_>x+225)&(np.abs(Y_-(y+90)-(X_-x-225)*.12)<4+(X_-x-225)*.30)&(BT<.42);im[hb]=np.clip(im[hb]*.6+np.array([255,240,180])*.5,0,255).astype(np.uint8)
    R=np.random.default_rng(int(t*30))
    for i in range(12):yy=int(R.integers(200,440));x0=int(R.integers(-40,W));cv2.line(im,(x0,yy),(x0+int(R.integers(20,80)),yy),(150,170,210),1)
    return im
# ------------------------------------------------------------ faces on stage
def stage(bg,M_,f,x,y,sc=1.,rot=0.,ol=(12,6,12)):
    """mouth lands on x,y"""
    im=bg.copy();pasta(im,f,M_.m,M_.w/2,M_.px(0,728)[1],x,y,sc,rot,ol);return im
SL=.13
def up_(t):
    b=C['but'];u=ss(t,b+.02,b+.24)
    return u if t<b+.24 else 1-.22*(.5+.5*math.cos((t-b)*6.5))*ss(t,b+.9,b+1.2)
def hook(t):
    c=C;q=t-SL;k=cl(q/.17);d=0. if q<0 else (k*k*1.0 if k<1 else 1-.16*math.exp(-(q-.17)*9)*math.cos((q-.17)*32));b=c['but'];up=ss(t,b+.02,b+.24)*(1+.0*t)
    if t>b+.24:up=1-.22*(.5+.5*math.cos((t-b)*6.5))*ss(t,b+.9,b+1.2)
    w=c['why'];gz=(0,lp(0,3.0,ss(t,b,b+.2))*(1-ss(t,w-.05,w+.1)));f=HEAD['B'].face(open=(blink(t+1.),)*2 if t>.8 else (1.05,1.05),droop=r5(d*.98),brow=(r5(up),r5(up)),gaze=(round(gz[0]),round(gz[1]*2)/2),mouth=.06 if q<0 else 0)
    jy=0 if q<0 else 5*math.exp(-q*8)*math.sin(q*40);im=stage(BATH,HEAD['B'],f,150,326+jy+1.2*math.sin(t*1.9),1.,1.3*math.sin(t*1.1)*ss(t,.6,1.2));xm,ym=150-27,326
    if q<0:brush(im,xm+6,ym-1,-14+5*math.sin(t*60),1.)
    elif q<.75:brush(im,xm+6-46*q,ym+20*q+520*q*q,-14+520*q*.9,1.);drops(im,q,xm,ym)
    return im
_BK=[]
def _bk():
    if not _BK:_BK.append((frame(C['two']-.35)*.4).astype(np.uint8))
    return _BK[0]
def frame(t):
    c=C;v=None;H_B,H_A=HEAD['B'],HEAD['A']
    if t<c['two']:
        im=hook(t);w=c['why'];b=c['but'];sx,sy=shake(t-SL-.17,5);v,p=view(im,*[q+z for q,z in zip(keys(t,[(0,(136,300,1.42)),(SL,(134,302,1.46)),(SL+.3,(136,296,1.36)),(b-.05,(142,270,1.22)),(b+.45,(134,232,1.62)),(w-.05,(134,234,1.66)),(w+.3,(150,262,1.12)),(c['two'],(150,264,1.16))]),(sx,sy,0))])
        LB(v,t,.10,b-.06,'HALF HIS FACE','HAS DROPPED',None);LB(v,t,b,w-.05,'BUT ONE EYEBROW','STILL MOVES',None,GOLD)
        if b+.3<t<w:ring(v,*p(150-49,181+9*(1-up_(t))),50,21,(255,206,70),t)
        LB(v,t,w,c['two']-.04,'WHY IS THAT','WORSE?')
        if w<t<c['two']-.1 and int(t*5)%2==0:edge(v,(224,30,50))
    elif t<c['cant']:
        a,s,k_,u=c['two'],c['same'],c['ask'],c['up'];v=_bk().copy();up=ss(t,u+.06,u+.3);tr_=ss(t,u+.06,u+.3)*(1-.12*(.5+.5*math.sin(t*9)));gz=round(3.2*ss(t,k_+.55,u+.15)*2)/2
        fA=Man_A(t).face(open=(1.,blink(t+.5)),droop=1,brow=(-.35,r5(tr_)),lag=1,gaze=(0,gz));fB=BUST['B'].face(open=(blink(t),)*2,droop=1,brow=(r5(tr_),)*2,gaze=(0,gz));z=1+.35*ss(t,s-.05,s+.2)*(1-ss(t,k_-.1,k_+.15));sA=lp(-1.05,0,ss(t,a-.05,a+.17));sB=lp(1.05,0,ss(t,a+.10,a+.32))
        for i,(bg,mn,f,off,y0,y1) in enumerate(((BGA,'A',fA,sA,0,181),(BGB,'B',fB,sB,185,VH))):
            my=156-40*(z-1) if i==0 else 185+152;im=np.zeros((VH,VW,3),np.uint8);im[:]=bg[20:20+VH,15:15+VW];cy_=(y0+min(y1,366))/2;pasta(im,f,BUST[mn].m,190,BUST[mn].px(0,728)[1],135+1.5*math.sin(t*1.4+i*2),(my-cy_-28*(i==1)-14*(i==0))*z+cy_+28*(i==1)+14*(i==0)+1.2*math.sin(t*2+i),1.0*z,.8*math.sin(t*1.2+i),(12,6,12))
            if s+.1<t<k_-.05:ring(im,135-9,(my-cy_-28*(i==1)-14*(i==0))*z+cy_+28*(i==1)+14*(i==0)+3,52,20,(255,90,80),t)
            if t>k_+.1:chev(im,240,cy_+38,(255,206,70),t)
            o=int(off*VW);pn=np.roll(im,o,1);kk=np.ones(VW,bool)
            if o<0:kk[VW+o:]=False
            if o>0:kk[:o]=False
            v[y0:y1][:,kk]=pn[y0:y1][:,kk]
        v[181:185]=(246,238,214);v[180]=v[185]=(16,12,20);sx,sy=shake(t-a-.17,4);v=np.roll(v,(int(sx),0),(1,0))
        LB(v,t,a+.05,s-.05,'TWO MEN','');LB(v,t,s,k_-.05,'SAME','DROOPY MOUTH');LB(v,t,k_,c['cant']-.05,'ASK THEM BOTH','TO LOOK UP',None,GOLD)
    elif t<c['can']:
        a,h,f1,f2,f3=c['cant'],c['half'],c['fore'],c['eye'],c['mouth'];de=ss(t,h+.02,h+.6);tr_=max(0,(.5+.5*math.sin((t-a)*8-1.4)))*(1-ss(t,f2-.1,f2+.05));cl_=ss(t,f2-.02,f2+.12)*(1-ss(t,f3-.02,f3+.1));sm=ss(t,f3,f3+.15)
        f=H_A.face(open=(1-.10*r5(cl_),1-r5(cl_)),droop=1,brow=(-.35,r5(.25+.75*tr_)),lag=1,roll=r5(cl_),gaze=(0,round(2.5*(1-cl_)*(t<f2))),smile=r5(sm),dead=1. if de>0 else 0,deady=r5(de));im=stage(BGA,H_A,f,150,334+1.2*math.sin(t*2),1.,.8*math.sin(t*1.5));Z=[(a,(150,250,1.12)),(a+.4,(142,240,1.22)),(h,(142,244,1.22)),(f1-.05,(148,262,1.14)),(f1+.2,(120,196,1.62)),(f2-.1,(118,200,1.62)),(f2+.12,(112,238,1.72)),(f3-.12,(112,240,1.72)),(f3+.1,(132,318,1.6)),(c['can'],(134,318,1.66))];v,p=view(im,*keys(t,Z))
        LB(v,t,a+.05,h-.05,'THIS ONE','CAN\'T');LB(v,t,h,f1-.05,'HIS WHOLE HALF','IS DEAD',None,(90,110,170));PX=lambda x,y:p(150+x*1.35,334-(y-728)*1.35)
        LB(v,t,f1,c['can']-.05,'FOREHEAD, EYE','AND MOUTH',PX(-30,848) if t<f2 else PX(-37,802) if t<f3 else PX(-24,717))
    elif t<c['wires']:
        a,w=c['can'],c['wr'];u=ss(t,a+.25,a+.5);u=u if t<w else 1-.45*(.5+.5*math.cos((t-w)*7.5))*(1-ss(t,w+1.0,w+1.2));f=H_B.face(open=(blink(t),)*2,droop=1,brow=(r5(u),)*2,gaze=(0,3)) if t<w-.02 else EYES['B'].face(droop=1,brow=(r5(u),)*2,gaze=(0,3))
        if t<w-.02:im=stage(BGB,H_B,f,150,334+1.2*math.sin(t*2),1.,.8*math.sin(t*1.5));v,p=view(im,*keys(t,[(a,(150,250,1.12)),(a+.35,(150,238,1.2)),(w,(150,190,1.7))]))
        else:im=stage(BGB,EYES['B'],f,150,398+1.*math.sin(t*2));v,p=view(im,*keys(t,[(w-.02,(150,222,1.12)),(c['wires'],(136,206,1.32))]))
        LB(v,t,a+.05,w-.05,'THIS ONE','CAN',None,GRN);LB(v,t,w,c['wires']-.05,'HIS FOREHEAD','WRINKLES',p(150-60,398-(849-728)*2.2),GRN)
    elif t<c['nerve']:
        a,b,o,bo,fb=c['wires'],c['bottom'],c['one'],c['both'],c['fromboth'];ri=ss(t,a+.08,a+.85);n=blink(t)
        rv=dict(m=ss(t,b+.55,b+1.0),tr=ss(t,b+.18,b+.6),br=ss(t,b,b+.25),fl=ss(t,bo+.5,bo+.85),fr=ss(t,fb-.05,fb+.3),aq=ss(t,bo,bo+.3));only=t<bo
        if only:rv['m']=1-ss(t,b,b+.01) if False else ss(t,o-.05,o+.35)
        fw=ss(t,bo,bo+.2);im=Wi.scene(t,'A',BUST['A'].face(open=(n,n),brow=(r5(.9*fw*(.6+.4*math.sin(t*8))),)*2),ri,rv,None,0,0,dict(brow=fw,eye=fw,mouth=ss(t,b,b+.2)))
        v,p=view(im,*keys(t,[(a,(150,300,1.16)),(a+.8,(150,262,1.10)),(b,(138,290,1.3)),(b+.5,(120,286,1.42)),(o-.1,(130,250,1.34)),(o+.4,(166,160,1.62)),(bo-.1,(164,164,1.6)),(bo+.3,(128,232,1.5)),(fb-.1,(130,214,1.42)),(fb+.3,(150,190,1.36)),(c['nerve'],(150,196,1.32))]))
        LB(v,t,a+.05,b-.05,'NOW LOOK AT','THE WIRES',None,GOLD);LB(v,t,b,o-.04,'BOTTOM OF','YOUR FACE',p(*fp(-20,722)),GOLD,None or 40);LB(v,t,o,bo-.05,'ONE SIDE','OF THE BRAIN',p(*CM[0]),GOLD);LB(v,t,bo,fb-.04,'BUT YOUR','FOREHEAD',p(*fp(-28,846)),CY);LB(v,t,fb,c['nerve']-.05,'GETS ORDERS','FROM BOTH SIDES',None,CY)
        if t>fb+.1:
            for P in(CFL,CFR):ring(v,*p(*P[0]),17,17,(130,240,250),t)
    elif t<c['ster']:
        a,k,g,oo,b=c['nerve'],c['cut'],c['goes'],c['too'],c['bell'];cu=ss(t,k,k+.1);z=1-ss(t,k+.08,k+.35);zf=1-ss(t,k+.05,k+.3) if t<k+.5 else 0
        z_=dict(mouth=1-ss(t,g-.02,g+.14),eye=1-ss(t,g+.10,g+.26),brow=1-ss(t,g+.22,g+.4));dr=1-z_['mouth'];db=1-z_['brow'];tw=.5+.5*math.sin(t*7);im=Wi.scene(t,'A',BUST['A'].face(open=(1,blink(t)),droop=r5(dr),lag=r5(1-z_['eye']),brow=(r5(-.35*db),r5(.9*tw*(t>oo-.1)))),1.,None,dict(tr=1. if t<k else 0),cu,0,z_,1-z_['brow'])
        cx,cy_=TR[int(CUT*69)];sx,sy=shake(t-k,8);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(140,220,1.24)),(k-.15,(cx+44,cy_+16,1.95)),(g-.12,(cx+44,cy_+18,2.0)),(g+.12,(134,296,1.36)),(oo-.1,(136,290,1.36)),(oo+.2,(124,258,1.9)),(b-.05,(124,258,1.92)),(b+.25,(150,262,1.10)),(c['ster'],(150,262,1.13))]),(sx,sy,0))]);flash(v,t-k-.02)
        LB(v,t,a+.05,g-.05,'IF THE NERVE','IS CUT',p(cx,cy_));LB(v,t,g,oo-.05,'EVERYTHING','GOES',None,RED,40 if False else 366);LB(v,t,oo,b-.05,'FOREHEAD','TOO',p(*fp(-28,846)));LB(v,t,b,c['ster']-.05,'THAT\'S','BELL\'S PALSY',None,GOLD)
        if t<k and t>a+.35:   # the blades close on it
            q=ss(t,k-.32,k);x,y=p(cx,cy_);an=lp(.62,.06,q)
            for s in(-1,1):
                th=math.radians(8)+s*an;d=np.array([math.cos(th),math.sin(th)]);n_=np.array([-d[1],d[0]])*s;o_=np.array([x+58,y+8]);P=np.array([o_-d*104,o_-d*20+n_*11,o_+d*30+n_*9,o_+d*30-n_*4,o_-n_*3]);P=P.astype(np.int32);cv2.fillPoly(v,[P],(176,190,202));cv2.line(v,tuple(P[0]),tuple(P[4]),(248,252,255),2);cv2.polylines(v,[P],True,(14,16,26),2);h_=(o_+d*62+n_*14).astype(int);cv2.ellipse(v,tuple(h_),(30,17),math.degrees(th),0,360,(14,16,26),11);cv2.ellipse(v,tuple(h_),(30,17),math.degrees(th),0,360,(212,52,62),7);cv2.ellipse(v,tuple(h_-[1,2]),(30,17),math.degrees(th),180,300,(255,140,130),2)
            cv2.circle(v,(int(x+58),int(y+8)),5,(14,16,26),-1);cv2.circle(v,(int(x+58),int(y+8)),3,(230,236,240),-1)
    elif t<c['prot']:
        a,d=c['ster'],c['days'];im=desk(t);v,p=view(im,*keys(t,[(a,(150,262,1.10)),(d,(150,258,1.12)),(c['prot'],(150,250,1.18))]));hr=72*ss(t,a+.12,c['prot']-.35);clockf(v,74,98,50,hr*.5236*2,(224,60,70) if hr>71 and int(t*6)%2 else (150,164,172))
        x0,y0=146,72;v[y0+3:y0+55,x0+3:x0+109]=(8,6,10);v[y0-2:y0+52,x0-2:x0+106]=(150,164,172);v[y0:y0+50,x0:x0+104]=(12,22,30);txt(v,(x0+52,y0+20),f'{int(hr)} H',VT(48),(255,186,70) if hr<71 else (255,84,88),'mm');v[y0+40:y0+45,x0+8:x0+96]=(40,56,66);v[y0+40:y0+45,x0+8:x0+8+int(88*hr/72)]=(255,186,70) if hr<71 else (255,84,88)
        LB(v,t,a+.03,d-.04,'STEROIDS','',None,GRN);LB(v,t,d,c['prot']-.05,'STEROIDS','WITHIN 3 DAYS',None,GRN)
    elif t<c['dam']:
        a,s=c['prot'],c['shut'];im,(x,y)=eyecare(t);v,p=view(im,*keys(t,[(a,(122,240,1.12)),(s,(108,238,1.3)),(c['dam'],(99,238,1.4))]));LB(v,t,a+.03,s-.04,'PROTECT','THAT EYE',None,GRN);LB(v,t,s,c['dam']-.05,'IT CAN\'T CLOSE','DROPS AND TAPE',None,GRN)
    elif t<c['brow']:
        a,h,d,s,o=c['dam'],c['here'],c['drops'],c['still'],c['other'];l=ss(t,h,h+.5);off=t>h+.35;m_=1-ss(t,d-.02,d+.16) if t>h else 1;fu=ss(t,s+.1,s+.35)*(.72+.28*math.sin(t*7));n=blink(t);im=Wi.scene(t,'B',BUST['B'].face(open=(n,n),droop=r5(1-m_),brow=(r5(fu),)*2,gaze=(0,round(3*fu*.8))),1.,None,dict(m=0 if off else 1,fl=0 if off else 1),0,l,dict(mouth=m_))
        if off and t<h+.9:spark(im,*CM[6],t,(255,120,90));spark(im,*CFL[6],t+3,(255,120,90))
        sx,sy=shake(t-h-.3,4);v,p=view(im,*[q+w for q,w in zip(keys(t,[(a,(150,262,1.10)),(h-.12,(170,200,1.3)),(h+.25,(192,136,1.95)),(d-.15,(192,138,1.98)),(d+.15,(134,316,1.62)),(s-.1,(134,316,1.66)),(s+.25,(126,262,1.66)),(o-.1,(126,256,1.6)),(o+.3,(116,176,1.5)),(c['brow'],(120,190,1.42))]),(sx,sy,0))])
        LB(v,t,a+.05,h-.05,'BUT IF THE','DAMAGE IS');LB(v,t,h,d-.04,'UP HERE','IN THE BRAIN',p(*CM[2]));LB(v,t,d,s-.05,'THE MOUTH','DROPS',p(*fp(-22,718)),RED,40);LB(v,t,s,o-.05,'FOREHEAD STILL','GETS ORDERS',p(*fp(-28,846)),CY);LB(v,t,o,c['brow']-.05,'FROM THE','OTHER SIDE',None,CY)
        if t>o+.15:ring(v,*p(*CFR[0]),18,18,(130,240,250),t)
    elif t<c['fine']:
        a,i=c['brow'],c['isnt'];u=.55+.45*math.sin((t-a)*8);f=H_B.face(open=(blink(t),)*2,droop=1,brow=(r5(u),)*2,gaze=(0,1));im=stage(BATH,H_B,f,150,318+1.2*math.sin(t*2),1.,.8*math.sin(t*1.5));v,p=view(im,*keys(t,[(a,(150,252,1.10)),(i,(150,248,1.16)),(c['fine'],(150,246,1.2))]));x=card(v,t-a,'THE BROW MOVES','SO IT\'S FINE',348);cross(v,t-i,*x)
        if t>i+.2 and int(t*6)%2==0:edge(v,(224,30,50))
    elif t<c['stroke']:
        a,b=c['fine'],c['brain'];u=.8+.2*math.sin(t*7);im=Wi.scene(t,'B',BUST['B'].face(open=(blink(t),)*2,droop=1,brow=(r5(u),)*2,gaze=(0,2)),1.,None,dict(m=0,fl=0),0,1.+.05*math.sin(t*8),dict(mouth=0));cx,cy_=TR[int(.62*69)];v,p=view(im,*keys(t,[(a,(cx+50,cy_+24,1.6)),(b-.12,(cx+48,cy_+22,1.74)),(b+.16,(188,140,1.74)),(c['stroke'],(192,136,1.98))]))
        if t<b:ring(v,*p(cx,cy_),30,40,(70,230,160),t)
        else:
            ring(v,*p(*bp(47,853)),62,62,(255,70,80),t)
            if int(t*6)%2:edge(v,(224,30,50))
        LB(v,t,a+.02,b-.04,'THE NERVE','IS FINE',p(cx,cy_),GRN);LB(v,t,b,c['stroke']-.03,'THE BRAIN','ISN\'T',p(*bp(47,845)))
    elif t<c['look']:
        a,g=c['stroke'],c['go'];im=road(t);q=.6*math.sin(t*40);v,p=view(im,150+q,280,1.10+.05*ss(t,g,c['look']));LB(v,t,a+.03,g-.04,'THINK STROKE','');LB(v,t,g,c['look']-.03,'GO NOW','')
    else:
        a,i,y=c['look'],c['ifit'],c['you'];e=DUR-.36;u=ss(t,a+.08,a+.32)
        if t>i:u=1-.5*(.5+.5*math.cos((t-i)*7.5))*(t<y+.4)
        f=H_B.face(open=(1,1),droop=1,brow=(r5(u),)*2,gaze=(0,round(3*u*2)/2));im=stage(BATH,H_B,f,150,326+1.2*math.sin(t*1.9),1.,.6*math.sin(t*1.5));bl=int(t*5)%2;col=(70,130,255) if bl else (255,60,70);gx=lp(20,290,1-bl);k=(BT<.42*np.exp(-((X_-gx)/90)**2));im[k]=np.clip(im[k]*.62+np.array(col)*.42,0,255).astype(np.uint8)
        v,p=view(im,*keys(t,[(a,(150,262,1.12)),(a+.4,(140,238,1.42)),(y-.05,(140,238,1.46)),(e,(140,280,1.34))]));LB(v,t,a+.02,i-.04,'LOOK UP','',None,GOLD);LB(v,t,i,y-.03,'IF IT MOVES','',None,GOLD);LB(v,t,y,e+.02,'IF IT MOVES','YOU MOVE',None,RED)
        if t>e:u=ss(t,e,DUR);v2,_=view(hook(0),136,300,1.42);v=mosaic(v if u<.5 else v2,1-abs(2*u-1) if u<.97 else 0)
    return cuts(v,t,c,['two','cant','can','wires','nerve','ster','prot','dam','brow','fine','stroke','look'])
def Man_A(t):return BUST['A']
if __name__=='__main__':main('eyebrow',frame,DUR,sys.argv)
