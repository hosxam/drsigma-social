"""block cut-away of her belly wall: neat skin line running away from us on top; skin, fat, white fascia, space, real bowel below. The deep gap opens while the top stays shut"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/pinkgush']
from kit import *
import kit;_b=kit._b
A_='/home/claude/px/vid/pinkgush/a/';X,Y=X_,Y_
RIM=np.tile(B8+.5,(H//8+1,W//8+1))[:H,:W]
n1,n2,n3,n4=noise(H,W,1.6,3),noise(H,W,5,4),noise(H,W,14,5),noise(H,W,2.6,6)
SY,DY,FY0,FY1=176,196,286,312                                  # skin front edge, bottom of dermis, fascia
TOPB=84                                                        # far edge of the top face
SKP=hx('5e2a1c 86432a aa6040 c67e58 dc9c74 ecb894 f8d2b4 fee8d2');DRM=hx('7a2e2a a8503e cc7a5c e6a482 f6c8a8 fee4cc')
FAS=hx('5a5a78 8486a4 a8acc4 c6cadc dfe2ec f0f2f6 fcfcfc ffffff');MUS=hx('2c0612 541020 821e2c ae363c d25c54 f09078 ffc4a8')
PNK=hx('c0607c dc8298 f09cac f9b2bc fdc8cc ffdedc fff2ee')
G_=pickle.load(open(A_+'gut.pkl','rb'))
def _below():
    """the space and the loops, on their own layer so they can move"""
    im=ramp(np.clip(.20+.08*n3+.0006*(Y-300),0,.99),hx('10040e 200a1a 341226 4a1c30 602a3a'),.9).astype(np.uint8);a,m=G_['im'],G_['m'];h,w=m.shape;y0=334;x0=-10
    q=np.zeros((H,W),bool);c=np.zeros((H,W,3),np.uint8);hh=min(h,H-y0);q[y0:y0+hh]=m[:hh,10:10+W];c[y0:y0+hh]=a[:hh,10:10+W];s=np.roll(q,-6,0);im[s]=(im[s]*.55).astype(np.uint8);im[q]=c[q];return im,q
BEL,BM=_below()
def _wall():
    """flat, closed wall; row = height"""
    im=np.zeros((H,W,3),np.uint8);y=Y+2.2*np.sin(X/37.)+1.0*np.sin(X/13.+1)
    # top face, seen at a slant
    d=(SY-Y)/(SY-TOPB);v=.70-.16*d+.05*n3+.035*n1+.08*np.exp(-((X-96)/70)**2);t=ramp(np.clip(v,0,.99),SKP,.8);k=Y<SY;im[k]=t[k];r=np.random.default_rng(3)
    for _ in range(170):a,b=int(r.integers(3,297)),int(r.integers(TOPB+3,SY-3));im[b,a:a+2]=(im[b,a:a+2]*.80).astype(np.uint8);im[b+1,a:a+2]=np.minimum(255,im[b+1,a:a+2].astype(int)+14)
    k=(Y>=SY)&(y<DY);f=.62+.10*np.sin(y*1.3+2*np.sin(X/17.)+n2)+.06*n1-.010*(y-SY);im[k]=ramp(np.clip(f,0,.99),DRM,.7)[k];e=(Y>=SY)&(Y<SY+3);im[e]=(255,232,208)
    for i in range(9):                                      # small vessels in the dermis
        a=18+i*33;c_=(200,50,58) if i%2 else (84,96,190)
        if abs(a-150)>18:cv2.ellipse(im,(a,DY-8),(7,3),0,0,360,(60,14,28),-1);cv2.ellipse(im,(a,DY-8),(5,2),0,0,360,c_,-1)
    fat=cells(H,W,17,13,hx('7a4410 b07a20 dcaa3a f2ce62 fce898 fff6cc'),(92,48,14),5,jit=.45)[0].astype(np.uint8);k=(y>=DY)&(y<FY0);sh=np.clip(.80+.22*np.exp(-((y-DY-30)/36)**2)-.18*st_(y,FY0-22,FY0),.4,1.05)[...,None];im[k]=np.clip(fat*sh,0,255).astype(np.uint8)[k]
    for x0,s in((52,1),(236,-1),(96,-1),(204,1)):           # thin partitions and a vessel in the fat
        P=np.array([(x0+s*6*math.sin(j*.7),DY+j*(FY0-DY)/9) for j in range(10)]).round().astype(np.int32)
        cv2.polylines(im,[P],False,(120,60,30),3);cv2.polylines(im,[P],False,(250,226,180),1)
    im[np.abs(y-DY)<1.0]=(96,34,28)
    # muscle bellies at each side, held in the white sheet
    sd=np.abs(X-150)-98+5*np.sin(y/9.);th=np.clip(sd/34,0,1)**.55*17;c0=FY0+13+2;dm=np.abs(y-c0);mus=(sd>0)&(dm<th)
    k=(y>=FY0)&(y<FY1);k|=(sd>-6)&(dm<th+6);u=y*1.0;f=.66+.13*np.sin(u*1.15+.8*np.sin(X/21.))+.10*np.sin(X*.10+u*.35)+.05*n1-.012*np.clip(y-FY0-8,0,30)+.12*np.exp(-((y-FY0-4)/3.)**2);im[k]=ramp(np.clip(f,0,.99),FAS,.7)[k]
    f=.50+.24*np.sin(X*.9+1.6*np.sin(y*.3)+n2)+.10*np.sin(y*.6)+.05*n1;im[mus]=ramp(np.clip(f,0,.99),MUS,.7)[mus];e=(cv2.dilate(mus.astype(np.uint8),np.ones((3,3)))>0)&~mus;im[e]=(66,20,40)
    al=(y>=SY-400)&(Y<9999);bot=np.where(sd>-6,np.maximum(FY1,c0+th+6),FY1);wall=(Y>=TOPB)&(y<bot)
    e=(Y>=SY)&((np.abs(y-FY0)<.9)|(np.abs(y-bot)<1.1));im[e]=(50,34,60);im[(np.abs(y-bot+3)<1.6)&(Y>SY)]=(236,176,170);return im,wall
st_=lambda x,a,b:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
WALL,WM_=_wall()
def _bg():
    v=.34+.08*n3+.35*np.exp(-((X-90)**2+(Y-20)**2)/16000);im=ramp(np.clip(v,0,.99),hx('0a1a26 12283a 1c3a50 2a5068 3e6a82'),.9).astype(np.uint8)
    # her printed gown behind the block, folded back
    g=pickle.load(open(A_+'cl.pkl','rb'))['bare']['im'];h=TOPB+14;q=g[4:4+h].astype(float);f=np.clip(.45+.62*np.arange(h)/h,0,1)[:,None,None];q=q*f;q[-24:-20]*=.55;q[-20:-17]=np.minimum(255,q[-20:-17]*1.35);im[:h]=np.clip(q,0,255).astype(np.uint8);return im
BG=_bg()
def line3(im,P,c,ws):
    P=[np.asarray(P).round().astype(np.int32)]
    for w,cc in zip(ws,c):cv2.polylines(im,P,False,cc,w)
THR=((10,16,44),(44,86,190),(150,190,255));FTH=((14,10,34),(110,60,176),(206,170,250))
def skinstitches(im,yoff,strain=0.,t=0.):
    """the neat line: a closed seam running away, with small even stitches"""
    for y in range(TOPB+4,SY,1):
        d=(SY-y)/(SY-TOPB);x=150+.4*math.sin(y/7.);yy=y+int(yoff(150));
        if 0<=yy<H:im[yy,int(x)-1:int(x)+2]=((255,214,190),(150,66,62),(196,104,88));
    for i in range(7):
        d=i/6.6;y=SY-7-(SY-TOPB-14)*(1-(1-d)**1.35);w=15*(1-.42*d)+3*strain;h=max(2,int(4-2*d));yy=y+yoff(150);j=strain*1.2*math.sin(t*60+i)
        for s in(-1,1):cv2.circle(im,(int(150+s*w),int(yy)),2,(110,44,42),-1)
        line3(im,[(150-w,yy+j),(150,yy-1.5-2*strain+j),(150+w,yy+j)],THR,(h+2,h,1));cv2.circle(im,(int(150+w*.5),int(yy-1)),h-1 if h>2 else 1,(24,44,120),-1);cv2.circle(im,(int(150+w*.5)-1,int(yy-2)),1,(170,206,255),-1)
def gapw(y,g):
    """half width of the split at height y (closed at the skin)"""
    return g*(np.where(y<FY0-4,46*st_(y,DY+14,FY0-2)**1.7,46+6*st_(y,FY0,FY1)))
def scene(t,g=0.,bulge=0.,fluid=0.,out=0.,sew=None,strain=0.,glow=0.,trk=0.):
    """g 0..1 deep gap; bulge cough push; fluid 0..1 how high the pink fluid has climbed; out 0..1 how much beads on the skin; sew None or 0..1 repair"""
    bx=np.exp(-((X-150)/95.)**2);off=9*bulge*bx;yoff=lambda x:-9*bulge*math.exp(-((x-150)/95.)**2)
    im=BG.copy();a=1.4;by=11*bulge+(9*g*np.exp(-((X-150)/46.)**2))*(0.6+.4*bulge)
    gx=(X+a*np.sin(Y*.07+t*1.7)).astype(np.float32);gy=(Y+by+a*np.sin(X*.06-t*1.5)).astype(np.float32);B=cv2.remap(BEL,gx,gy,0,borderMode=cv2.BORDER_REFLECT);k=Y+off>FY0-60;im[k]=B[k]
    ys=Y+off;w=gapw(ys,g);d=np.abs(X-150);sg=np.sign(X-150)
    w=w+(1.6*np.sin(ys/4.1+sg)+1.2*np.sin(ys/2.3))*np.clip(w/8,0,1)
    curl=-7*g*np.exp(-np.clip(d-w,0,99)/16.)*st_(ys,FY0-16,FY0)     # freed edges curl a little upwards
    sx=np.where(d>w,150+sg*(d-w*np.exp(-np.clip(d-w,0,200)/70.)),150).astype(np.float32);sy=(ys-curl).astype(np.float32)
    A=cv2.remap(WALL,sx,sy,0,borderMode=cv2.BORDER_REPLICATE);m=cv2.remap(WM_.astype(np.uint8),sx,sy,0)>0;split=(d<=w)&(w>1.2)&(ys>DY)&(ys<FY1+3);m&=~split;im[m]=A[m]
    # inside of the split: wet dark walls
    k=split&(ys<FY0+4);q=ramp(np.clip(.30+.10*n2+.16*(sg<0)*np.clip(1-(w-d)/9,0,1)+.0,0,.99),hx('240a14 48161e 74302a a05a3a c88a50'),.9);im[k]=q[k]
    e=m&(d-w<2.2)&(w>1.5)&(ys>DY+12);im[e]=np.where((ys[e]>FY0)[:,None],(255,250,246),(255,226,150));e=split&(w-d<1.2)&(ys<FY1+1);im[e]=(40,10,24)
    if g<.02:                                               # closed line, all the way down
        for y in range(DY,FY1,1):
            x=150+int(round(1.2*math.sin(y/5.)));yy=y+int(yoff(150))
            if 0<=yy<H:im[yy,x]=(150,84,50) if y<FY0 else (140,140,170)
    if glow>0:                                              # a sweep of light along the white sheet
        z=m&(ys>FY0)&(ys<FY1)&(d<96+20);q=np.exp(-((X-(-40+380*((t*.55)%1)))/26.)**2);z&=RIM<(.25+.75*q)*glow;im[z]=np.clip(im[z]*1.05+[26,26,14],0,255).astype(np.uint8)
    # thread in the fascia
    yo=yoff(150)
    if sew is None:
        L=24;wf=46*g
        if g<.03:
            for dx in(-62,0,62):stitch(im,150+dx,yo,20,0)
        else:
            for dx in(-62,62):                             # neighbours still hold on one side only
                s=-1 if dx<0 else 1;fx=150+dx+s*wf*.40;stitch(im,fx,yoff(fx)+0,17,0) if g<.5 else loose(im,fx+s*4,yoff(fx),t,s)
            tear(im,wf,yo,g);loose2(im,wf,yo,t,g)
    else:
        for i,dx in enumerate((0,-62,62)):
            q=cl(sew*3-i)
            if q>0:stitch(im,150+dx,yo,20,0,q)
    skinstitches(im,yoff,strain,t)
    if fluid>0:pinkup(im,t,g,fluid,yo,ys,w,split)
    if out>0:pinkout(im,t,out,yo)
    return im
def stitch(im,x,yo,r,k,q=1.):
    P=[(x-r,FY0+12+yo),(x-r+2,FY0-2+yo),(x-r*.5,FY0-9+yo),(x,FY0-11+yo),(x+r*.5,FY0-9+yo),(x+r-2,FY0-2+yo),(x+r,FY0+12+yo),(x+r*.6,FY1-1+yo),(x,FY1+2+yo),(x-r*.6,FY1-1+yo),(x-r,FY0+12+yo)];P=bez2(P);n=max(2,int(len(P)*q));line3(im,P[:n],FTH,(6,4,1))
    if q>=1:_b(im,x,FY0-11+yo,4,hx('2c1450 6a3aa6 a878e0 e0ccff'),(12,8,28));line3(im,[(x,FY0-12+yo),(x-7,FY0-20+yo)],FTH,(4,2,1));line3(im,[(x,FY0-12+yo),(x+7,FY0-19+yo)],FTH,(4,2,1))
def bez2(P,n=40):
    P=np.array(P,float);u=np.linspace(0,len(P)-1,n);Q=np.stack([np.interp(u,range(len(P)),P[:,i]) for i in(0,1)],1);k=np.ones(5)/5;R=np.stack([np.convolve(np.pad(Q[:,i],2,mode='edge'),k,'valid') for i in(0,1)],1);R[0]=P[0];R[-1]=P[-1];return R
def tear(im,wf,yo,g):
    """notches where the thread cut through the edge"""
    for s in(-1,1):
        x=150+s*(wf+3);y=FY0+10+yo
        for j,dy in enumerate((-4,3,9)):cv2.line(im,(int(x),int(y+dy)),(int(x+s*(7+5*g*(j%2))),int(y+dy+1)),(92,74,110),2)
def loose2(im,wf,yo,t,g):
    """the middle stitch: still knotted, but holding nothing"""
    s=3*math.sin(t*2.6);r=24;y=yo+10*g
    P=bez2([(150-r+s*.3,FY0+8+y),(150-r+6,FY0-4+y),(150,FY0-9+y),(150+r-6,FY0-4+y),(150+r+s*.3,FY0+8+y),(150+r*.5+s,FY1+6+y),(150+s,FY1+13+y),(150-r*.6+s,FY1+5+y),(150-r+s*.3,FY0+8+y)]);line3(im,P,FTH,(6,4,1));_b(im,150,FY0-9+y,4,hx('2c1450 6a3aa6 a878e0 e0ccff'),(12,8,28));line3(im,[(150,FY0-10+y),(143,FY0-18+y)],FTH,(4,2,1));line3(im,[(150,FY0-10+y),(158,FY0-17+y)],FTH,(4,2,1))
def loose(im,x,yo,t,s):
    P=bez2([(x,FY0+12+yo),(x-s*4,FY0-3+yo),(x-s*13,FY0-9+yo),(x-s*22,FY0-2+yo+2*math.sin(t*3)),(x-s*27,FY0+12+yo+2*math.sin(t*3))]);line3(im,P,FTH,(6,4,1));_b(im,x-s*13,FY0-10+yo,4,hx('2c1450 6a3aa6 a878e0 e0ccff'),(12,8,28))
_r=np.random.default_rng(5);DRP=[(_r.uniform(0,1),_r.uniform(-1,1),_r.uniform(1.5,4.5),_r.uniform(0,6.3)) for _ in range(46)]
def goo(im,m,t,al=.84):
    """thin watery pink"""
    dd=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,3);z=cv2.GaussianBlur(np.minimum(dd,12).astype(np.float32),(9,9),0);gy,gx=np.gradient(z);j=int(t*22)%H;v=.60+(.20*(gx+gy))*np.exp(-dd/9.)+.045*np.sin(Y*.33+2.2*np.sin(X*.09+t*3)-t*9)+.05*np.roll(n2,-j,0);q=ramp(np.clip(v,0,.99),PNK,.8);im[m]=(q[m]*al+im[m]*(1-al)).astype(np.uint8);e=(cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0)&~m;im[e]=(im[e]*.5+np.array([60,14,34])).clip(0,255).astype(np.uint8);h=m&(dd>1.5)&(dd<3.2)&(gx+gy>.8);im[h]=(255,244,240)
def pinkup(im,t,g,f,yo,ys,w,split):
    """pool in the space, climbing through the gap to the skin line"""
    top=lp(FY1+26,SY+2,f)+yo;m=np.zeros((H,W),bool);d=np.abs(X-150);ww=np.maximum(w-1.5,np.where((ys>SY+1)&(ys<DY+22),2.6+.8*np.sin(Y*.4-t*9),0));lev=FY1+22+3*np.sin(X/17.+t*2.4)+2*np.sin(X/7.-t*3)
    m|=(d<ww)&(Y>top+2*np.sin(X*.4+t*8))&(ys<FY1+4)&((ys>SY+1))
    lv=np.maximum(FY1+4+yo,lev-12*np.exp(-((X-150)/40.)**2));dep=np.sqrt(np.clip(1-((X-150)/(16+46*g+10*f))**2,0,1))*(12+6*g);m|=(Y>lv)&(Y<lv+dep)&~cv2.erode(BM.astype(np.uint8),np.ones((13,13))).astype(bool)
    m|=(d<np.maximum(4,46*g-3)+np.clip(Y-FY1-yo,0,30)*.5)&(Y>=FY1-2+yo)&(Y<lv+3)&(Y>top);m=cv2.GaussianBlur(m.astype(np.uint8)*255,(5,5),0)>120
    goo(im,m,t,.76)
    for u0,s,r,ph in DRP[:13]:                              # bubbles and streaks riding up
        u=(u0+t*.85)%1;y=lp(FY1+30,top,u);wd=max(1.5,46*g*float(st_(np.array(y-yo),DY+14,FY0-2))**1.7-4);x=150+s*wd*.8+1.5*math.sin(t*5+ph)
        if y>SY+4:cv2.circle(im,(int(x),int(y)),1 if r<3 else 2,(255,240,236),-1)
def pinkout(im,t,o,yo):
    """it wells up between perfect stitches and runs over the front edge"""
    m=np.zeros((H,W),np.uint8)
    for i in range(6):
        d=i/5.6;y=SY-14-(SY-TOPB-26)*(1-(1-d)**1.35);q=cl(o*2.2-.22*i)
        if q>0:cv2.ellipse(m,(150,int(y+yo+2)),(max(1,int((4+10*o)*q*(1-.4*d)+1.5*math.sin(t*5+i))),int((3+5*o)*q*(1-.35*d))+1),0,0,360,1,-1)
    for i,(dx,l,v) in enumerate(((-3,1.,7),(-19,.72,5),(16,.86,6))):
        q=cl(o*1.9-.35-.22*i)
        if q<=0:continue
        L=l*q*96;x=150+dx
        for y in range(SY-10,int(SY-8+L)):cv2.circle(m,(int(x+2*math.sin(y/9.+i)),int(y+yo)),max(1,int(v*.34*(1+.2*math.sin(y*.2-t*7)))),1,-1)
        cv2.circle(m,(int(x+2*math.sin((SY-8+L)/9.+i)),int(SY-8+L+yo)),max(2,int(v*.55)),1,-1)
    goo(im,m>0,t,.66)
if __name__=='__main__':
    import time;T=time.time();G=[scene(1,glow=.6),scene(1.2,.33,.6),scene(2,.66),scene(2.4,1,0,1,1),scene(2.4,1,1,.6,.4,strain=1),scene(3,0,sew=.6)];print((time.time()-T)/6)
    cv2.imwrite('/home/claude/px/vid/pinkgush/t/s.png',cv2.resize(np.concatenate(G,1)[...,::-1],None,fx=1.4,fy=1.4,interpolation=0))
