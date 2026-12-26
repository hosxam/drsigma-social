"""drawing for the tight collar"""
import sys;sys.path[:0]=['/home/claude/px','/home/claude/px/vid/tightcollar']
from kit import *
import kit
from facepe import paint
HERE='/home/claude/px/vid/tightcollar/';pk=lambda n:pickle.load(open(HERE+'a/'+n+'.pkl','rb'))
FC,HD,NK,AX,SCN=pk('face'),pk('hand'),pk('neck'),pk('ax'),pk('scan')
DZ=np.tile(B8+.5,(66,38))[:H,:W];X,Y=X_,Y_;LG=np.array([.3,.59,.11]);INK=(14,10,28)
TEALC=(20,150,138);AMB=(255,190,80);REDC=(255,64,76);u8=lambda a:np.clip(a,0,255).astype(np.uint8);RR=np.random.default_rng(11).random((500,5))
def paste(im,a,m,x=0,y=0,al=1.,tint=None):
    x,y=int(round(x)),int(round(y));h,w=m.shape;H_,W_=im.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W_,x+w),min(H_,y+h)
    if x1<=x0 or y1<=y0:return
    q=m[y0-y:y1-y,x0-x:x1-x]
    if al<1:q=q&(np.tile(B8+.5,((y1-y0)//8+1,(x1-x0)//8+1))[:y1-y0,:x1-x0]<al)
    b=a[y0-y:y1-y,x0-x:x1-x]
    if tint is not None:b=u8(b*(1-tint[1])+np.array(tint[0])*tint[1])
    im[y0:y1,x0:x1][q]=b[q]
def warp(a,m,x,y,sc=1.,rot=0.,flip=False,piv=(150,260),out=(H,W)):
    if flip:a,m=a[:,::-1],m[:,::-1];piv=(m.shape[1]-1-piv[0],piv[1])
    A=cv2.getRotationMatrix2D(piv,rot,sc);A[0,2]+=x-piv[0];A[1,2]+=y-piv[1];s=(out[1],out[0]);return cv2.warpAffine(np.ascontiguousarray(a),A,s,flags=0),cv2.warpAffine(np.ascontiguousarray(m).astype(np.uint8),A,s,flags=0)>0
def glow(im,x,y,r,k,col=(255,206,96)):
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r)),min(w,int(x+r)),max(0,int(y-r)),min(h,int(y+r))
    if x1<=x0 or y1<=y0 or k<=0:return
    d=np.hypot(X[:y1-y0,:x1-x0]+x0-x,Y[:y1-y0,:x1-x0]+y0-y)/r;q=np.tile(B8+.5,(h//8+1,w//8+1))[y0:y1,x0:x1]<k*np.clip(1-d,0,1)**1.2;z=im[y0:y1,x0:x1];z[q]=u8(z[q]*.45+np.array(col)*.55)
def dust(im,t,n=26,col=(255,214,150)):
    for a,b,c_,d,e in RR[:n]:
        x=int((a*W+t*(5+9*c_)+8*math.sin(t+d*6))%W);y=int((b*H-t*5*(.4+c_))%H)
        if math.sin(t*2+d*20)>-.4:im[y,x]=u8(im[y,x]*.4+np.array(col)*.6)
# ------------------------------------------------- score: a windpipe lying on its side, ring by ring
def bar(v,t,L,t0=0.):
    u=ss(t,t0,t0+.18) if t0 else 1.;x0,w,h=12,246,34;y0=int(lp(-40,22,u))
    if y0<2:return
    col=np.array((90,226,196) if L>.62 else (255,190,70) if L>.33 else (255,84,92));pul=L<=.33 and math.sin(t*7)>0
    v[y0+3:y0+h+3,x0+3:x0+w+3]=(6,6,14);v[y0-2:y0+h+2,x0-2:x0+w+2]=col if pul else (214,224,234);v[y0:y0+h,x0:x0+w]=(12,16,40);txt(v,(x0+8,y0+h//2+1),'AIRWAY',VT(32),(226,236,246),'lm')
    a=x0+100;n=14;p=10;k=L*n
    for i in range(n):
        x=a+i*p;f=cl(k-i);v[y0+6:y0+h-6,x:x+7]=(34,40,74)
        if f>0:
            hh=int(11*f);cy=y0+h//2;v[cy-hh:cy+hh,x:x+7]=col.astype(np.uint8);v[cy-hh:cy-hh+3,x:x+7]=u8(col*.5+128);v[cy-hh:cy+hh,x+5:x+7]=u8(col*.65)
# ------------------------------------------------- ward at night
def _room():
    im=np.zeros((H,W,3));t_=(Y/H)[...,None];im[:]=np.array([30,34,84])*(1-t_)+np.array([44,36,78])*t_
    w=(X>14)&(X<112)&(Y>-5)&(Y<196);g=np.clip(Y/196,0,1)[...,None];im[w]=(np.array([14,24,74])*(1-g)+np.array([52,74,150])*g)[w];r=np.random.default_rng(6);sk=np.zeros((H,W,3))
    for i in range(12):
        x=14+i*8;h=int(r.integers(14,62));sk_=(X>=x)&(X<x+8)&(Y>196-h)&(Y<196);im[sk_]=(18,20,56);
        for j in range(196-h+4,194,6):
            if r.random()<.55:im[j:j+2,x+2:x+5]=(255,204,110)
    d=np.hypot(X-78,Y-40);im[w&(d<15)]=(250,240,206);im+=(np.exp(-(d/34)**2)*w)[...,None]*np.array([60,60,50]);fr=((np.abs(X-14)<4)|(np.abs(X-112)<4)|(np.abs(X-63)<2.5))&(Y<200)|((np.abs(Y-198)<4)&(X>8)&(X<118));im[fr]=(92,96,150)
    k=np.exp(-(((X-262)/110)**2+((Y-150)/130)**2))[...,None];im+=k*np.array([190,108,30]);lm=(Y>84)&(Y<128)&(np.abs(X-268)<18+(Y-84)*.42);im[lm]=np.array([255,214,132]);im[(np.abs(X-268)<3)&(Y>=128)&(Y<250)]=(90,70,80);im[(Y>250)&(Y<258)&(X>216)]=(126,92,96);im[(Y>=258)&(X>222)]=im[(Y>=258)&(X>222)]*.55
    p=(((X-140)/150)**4+((Y-330)/150)**4<1);im[p]=(np.array([150,160,206])+np.array([60,30,-20])*np.clip((X-120)/200,0,1)[...,None])[p]
    im=cv2.GaussianBlur(np.clip(im,0,255).astype(np.float32),(0,0),3.2);n=noise(H,W,9,4)[...,None];im=im*(1+.03*n);s=14.;return u8(np.floor(im/s+DZ[...,None])*s)
ROOM=_room()
def _sheet():
    f=.48+.14*np.sin((X*.035+Y*.05)+1.3*noise(H,W,34,2))+.10*np.sin((X*.09-Y*.03)+2*noise(H,W,20,6))+.05*noise(H,W,3,5)+.14*(X/W-.5);return ramp(np.clip(f+.06,0,.99),hx('20284e 3a4676 5a6a9c 8090bc a8b6d6 d0d8ea f2f2f6'),.9).astype(np.uint8)
SHEET=_sheet();EDGE=398+9*np.sin(X[0]*.03+2.2)+4*np.sin(X[0]*.09)
def _dim(a,k,c=(10,8,36)):return u8(a*(1-k)+np.array(c)*k)
# ------------------------------------------------- her
F_=FC['F'];_o=cv2.dilate(F_['m'].astype(np.uint8),np.ones((3,3)))>0
def _mk():
    x,y,z=F_['P'][...,0],F_['P'][...,1],F_['P'][...,2];u=(x+.0075)/.0345;v=(y-.709)/np.where(y>.709,.040,.027);u=u/np.where(y>.709,1-.40*np.clip((y-.709)/.040,0,1),1.);r=(np.abs(u)**2.4+np.abs(v)**2.4)**(1/2.4);return r,u,v
_mr,_mu,_mv=_mk()
def bust(t,eye=1.,worry=.7,gaze=(0,0),smile=0.,pale=0.,mask=False,mq=1.):
    if (t*.31+.42)%1<.04:eye=.06
    a=paint(F_['im'],F_['P'].astype(float),F_['face'],eye,worry,gaze,1.,0.,smile,0.,0.,pale)
    if mask:
        k=F_['m']&F_['face']&(_mr<1);g=(a@LG)/255.;s=np.clip(.34+.42*g-.20*_mu*.6+.12*_mv,0,.99);c=ramp(s,hx('0a4a52 1c7480 48a0a6 84ccc8 bcece4 eefffa'),.8);a[k]=u8(a[k]*.42+c[k]*.58);e=F_['m']&F_['face']&(np.abs(_mr-1)<.07);a[e]=(206,250,240);k=F_['m']&F_['face']&(_mr>1.07)&(_mr<1.13);a[k]=(16,60,70)
        st=F_['m']&(np.abs(F_['P'][...,1]-(.716+.25*np.abs(F_['P'][...,0]+.0075)))<.0014)&(np.abs(F_['P'][...,0]+.0075)>.034)&F_['face'];a[st]=(150,236,214);h=(np.abs(_mr-.72)<.05)&(_mu<-.3)&(_mv>.1)&F_['face'];a[h]=(250,255,252)
        fog=F_['face']&(_mr<.9)&(DZ<.22+.20*math.sin(t*2*math.pi/1.6));a[fog]=u8(a[fog]*.6+np.array([236,255,250])*.4)
    return a,F_['m']
def person(t,dy=0,breath=1.,bg=None,tube=False,**kw):
    im=(ROOM if bg is None else bg).copy();dust(im,t);a,m=bust(t,**kw);b=int(round(1.2*breath*math.sin(t*2.6)))+dy;m=m.copy();paste(im,np.zeros((H,W,3),np.uint8)+np.array(INK,np.uint8),_o,0,b);paste(im,a,m,0,b)
    if tube:
        p=[bez([(147,232+b),(150,262+b),(196,300+b),(262,322),(312,330)],24).astype(np.int32)]
        for th,c in((11,INK),(8,(60,170,164)),(3,(190,250,236))):cv2.polylines(im,p,False,c,th)
        cv2.rectangle(im,(138,222+b),(156,240+b),INK,-1);cv2.rectangle(im,(140,224+b),(154,238+b),(120,220,206),-1);cv2.rectangle(im,(140,224+b),(145,238+b),(220,255,248),-1)
    k=Y>EDGE[None];im[k]=SHEET[k];k=(Y>EDGE[None])&(Y<EDGE[None]+3);im[k]=(232,236,250);return im
# ------------------------------------------------- the collar that isn't there
CX,CY=147,279
def collar(im,t,q,x=0.,y=0.,rot=0.,op=0.,al=1.,dash=False,side='f'):
    """q 0 wide open .. 1 snapped tight; op: the ring springs open; dash: only an outline left; side b=behind her, f=in front"""
    if al<=0:return
    rx=lp(158,104,q);ry=lp(46,22,q);cx,cy=CX+x,CY+y;c,s=math.cos(rot),math.sin(rot);u=(X-cx)*c+(Y-cy)*s;v=-(X-cx)*s+(Y-cy)*c;n=np.clip(1-(u/rx)**2,0,1);h=15*(.25+.75*np.clip(n*2.2,0,1)**.5);yy=ry*np.sqrt(n)*(1 if side=='f' else -1);d=v-yy;k=(np.abs(u)<rx)&(np.abs(d)<h)
    if op>0:k&=np.abs(u-rx*.0)>op*rx*.55 if side=='f' else True
    e=k&((np.abs(d)>h-2.5)|(np.abs(u)>rx-2.5));st=k&(np.abs(np.abs(d)-h+6)<1)&((u.astype(int)%8)<5)
    if dash:e&=((u+t*16).astype(int)%12<7);im[e]=u8(im[e]*.25+np.array([255,110,116])*.75);return
    al2=al*(.80+.08*math.sin(t*5));lit=np.clip(.52-.42*(u/rx)-.25*(d/h)+.10*np.cos(u*.12),0,.99);col=ramp(lit,hx('4a0418 8a0c28 c81c38 f03e4c ff7e78 ffc4b4'),.9)
    if side=='b':col=col*.55
    q_=k&(DZ<al2);im[q_]=u8(im[q_]*.22+col[q_]*.78);im[e&(DZ<al)]=(255,150,146) if side=='f' else (150,30,56);im[st&(DZ<al)]=(255,206,190)
    if side=='f' and op<=0:                                   # buckle
        bx=cx-rx*.30*c;by=cy+ry*.95+0;cv2.rectangle(im,(int(bx-13),int(by-19)),(int(bx+13),int(by+19)),(60,4,24),6);cv2.rectangle(im,(int(bx-13),int(by-19)),(int(bx+13),int(by+19)),(255,214,150),3);cv2.line(im,(int(bx-13),int(by)),(int(bx+10),int(by)),(255,236,190),3)
def rings(im,x,y,t,t0,col=(255,150,146),n=2):
    for i in range(n):
        q=t-t0-.09*i
        if 0<q<.45:cv2.ellipse(im,(int(x),int(y)),(int(90+150*q),int(26+70*q)),0,0,360,col,2)
CL=HD['cl']
def hand(im,k,x=0.,y=0.,rot=0.):
    """her left hand, back of the hand to us; k 0 open .. 1 clasped"""
    o=CL[int(round(cl(k)*(len(CL)-1)))];s=HD['cs'];m=o['m']|s['m'];a=o['im'].copy();a[s['m']]=s['im'][s['m']]
    if 'px' not in _hc:_hc['px']=1
    a,m=warp(*wide(a,m),100+x,250+y,.98,rot,piv=(100,190),out=(H,W));sh=np.roll(np.roll(m,7,0),4,1)&~m&(DZ<.55);im[sh]=u8(im[sh]*np.array([.5,.45,.62]));im[m]=a[m]
_hc={}
def wide(a,m,n=90):
    """carry the sleeve on past the frame of the sprite, along the arm"""
    a,m=a[:,:-4],m[:,:-4];h,w=m.shape;i=np.arange(n);ys=(np.arange(h)[:,None]-(i*.42).astype(int)[None]);k=ys>=0;ys=np.clip(ys,0,h-1);x_=w-2-np.broadcast_to(np.abs(i%30-15),(h,n));return np.concatenate([a,a[ys,x_]],1),np.concatenate([m,k&m[ys,w-2]],1)
def noisy(im,t,x0,y0,k,calm=False,cyc=1.15,d0=20):
    """air drawn in through the mouth: a torn line when it is noisy, a smooth one when it is not"""
    ph=(t*cyc)%1
    for j,(ang,ln) in enumerate(((-.42,72),(0.,82),(.42,72))):
        n=46;s=np.linspace(0,1,n);d=d0+ln*(1-s);amp=(lp(3,12,1-s) if not calm else 5*np.ones(n))*k
        w=(np.sin(s*46+t*38+j)*.55+np.sign(np.sin(s*88-t*61+j*2))*.55) if not calm else np.sin(s*9+t*5+j*.6)
        px=x0+d*np.cos(ang)+(-np.sin(ang))*w*amp;py=y0+d*np.sin(ang)+np.cos(ang)*w*amp;vis=(s>ph*1.5-.75)&(s<ph*1.5+.15);p=np.stack([px,py],1)[vis].astype(np.int32)
        if len(p)>2:c=(255,120,70) if not calm else (110,236,210);cv2.polylines(im,[p],False,INK,6);cv2.polylines(im,[p],False,c,3);cv2.polylines(im,[p],False,(255,232,200) if not calm else (226,255,248),1)
# ------------------------------------------------- the front of the neck, inset, with the closed wound
NKW=150;WY=168
def _w(x):return WY+13*((x-150)/92.)**2*-1+13*0
def neckskin(q,cut=0,t=0.,seam=0.,opn=0.):
    """300x300 window on the front of the neck only; cut = how many stitches are gone"""
    d=FC['nk'];i=int(round(cl(q)*(len(d)-1)));a=d[i]['im'].copy();a[~d[i]['m']]=(30,26,64);dy=int(6*q);xs=np.arange(72,229);ys=np.array([_w(x) for x in xs])+dy
    for off,c in((-3,(214,150,112)),(3,(120,60,48)),(2,(150,78,60))):
        for x,y in zip(xs,ys):a[int(y+off),x]=c
    for x,y in zip(xs,ys):a[int(y)-1:int(y)+2,x]=(110,40,44);a[int(y),x]=(74,18,30)
    X8=[80+i*20 for i in range(8)]
    for j,x in enumerate(X8):
        if j<cut:continue
        y=int(_w(x)+dy);cv2.line(a,(x,y-9),(x,y+9),(10,14,46),5);cv2.line(a,(x,y-9),(x,y+9),(74,134,240) if seam<.5 else (255,220,100),3);cv2.line(a,(x,y-9),(x+5,y-14),(130,186,255),1);cv2.line(a,(x,y-9),(x-5,y-13),(130,186,255),1);cv2.circle(a,(x,y-9),2,(190,220,255),-1)
    return a
def lens(im,a,x,y,r,cx=150,cy=150,s=1.,rim=(198,214,234)):
    """round inset with a soft rim of her scarf"""
    if r<5:return
    h,w=im.shape[:2];x0,x1,y0,y1=max(0,int(x-r-9)),min(w,int(x+r+10)),max(0,int(y-r-9)),min(h,int(y+r+10));yy,xx=np.mgrid[y0:y1,x0:x1].astype(float);d=np.hypot(xx-x,yy-y);an=np.arctan2(yy-y,xx-x);z=im[y0:y1,x0:x1];rr=r+2.2*np.sin(an*5+.6)+1.2*np.sin(an*11);k=d<rr+7;z[k]=INK;v=np.clip(.62-.30*np.cos(an-.9)+.22*np.sin((d-r)*1.2),0,.99);c=ramp_(v,hx('24304e 54688e 92a8c4 cadae8 f0f8fc'));k=d<rr+5.5;z[k]=c[k];k=d<rr-1;z[k]=INK;k=d<rr-2.5;u=np.clip((xx-x)/s+cx,0,a.shape[1]-1).astype(int);w_=np.clip((yy-y)/s+cy,0,a.shape[0]-1).astype(int);z[k]=a[w_,u][k]
def ramp_(v,p):h,w=v.shape;return p[np.clip(np.floor(v*len(p)+np.tile(B8,(h//8+1,w//8+1))[:h,:w]*.8),0,len(p)-1).astype(int)].astype(np.uint8)
# ------------------------------------------------- without the skin
BGN=bgd('0a0820 14103a 221a56 342a74 4a3c92',5,(150,250,130)).astype(np.uint8);BGL=bgd('08142a 0e2444 183a62 26547e 3a7298 5894b0',4,(150,260,140)).astype(np.uint8)
NQ=NK['q']
def neck(t,q,ghost=0.,lift=0.,drip=0.,pres=0.):
    i=int(np.argmin([abs(a-q) for a in NQ]));s=NK['st'][i];im=BGN.copy();dust(im,t,30,(190,170,240));im[s['m']]=s['im'][s['m']]
    if ghost>0:
        a,m=NK['thy'];g=(a@LG)[...,None];b=u8(g*np.array([.75,.70,1.0])*.8+np.array([40,30,80]));ly=int(-lift*330);paste(im,b,m&(DZ<ghost*.55),0,ly);e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0)&((X+Y+t*20).astype(int)%8<5);paste(im,np.zeros((H,W,3),np.uint8)+np.array([232,214,255],np.uint8),e,0,ly)
    x,y=NK['tip']
    if drip>0:
        for j in range(3):
            p=(t*1.5+j/3)%1
            if p<.25:cv2.circle(im,(int(x-1),int(y+4+p*8)),int(1+p*14),(80,8,20),-1)
            else:yy=y+6+(p-.25)**2*170;cv2.ellipse(im,(int(x-1),int(yy)),(4,6),0,0,360,(60,4,16),-1);cv2.ellipse(im,(int(x-1),int(yy)),(3,5),0,0,360,(196,30,40),-1);im[int(yy)-2:int(yy),int(x)-2]=(255,190,180)
    # red cells keep moving in the big arteries
    for j in range(16):
        a_,b_,c_,d_,e_=RR[60+j];yy=(b_*560-t*(70+40*c_))%560-20;xx=(lp(30,46,yy/520) if j%2 else lp(270,252,yy/520))+(c_-.5)*8
        if 0<yy<518:im[int(yy):int(yy)+3,int(xx):int(xx)+3]=(255,176,160)
    return im
def arrow(im,x,y,dx,dy,L=26,col=(255,206,80),w=9):
    n=math.hypot(dx,dy);dx,dy=dx/n,dy/n;px,py=-dy,dx;P=np.array([(x,y),(x-dx*13+px*w*1.3,y-dy*13+py*w*1.3),(x-dx*13+px*w*.5,y-dy*13+py*w*.5),(x-dx*L+px*w*.5,y-dy*L+py*w*.5),(x-dx*L-px*w*.5,y-dy*L-py*w*.5),(x-dx*13-px*w*.5,y-dy*13-py*w*.5),(x-dx*13-px*w*1.3,y-dy*13-py*w*1.3)]).round().astype(np.int32);cv2.polylines(im,[P],True,INK,5);cv2.fillPoly(im,[P],col);cv2.polylines(im,[P[:4]],False,(255,244,200),1)
pick=lambda L,q:L[int(round(cl(q)*(len(L)-1)))]
def fillim(q):return pick(AX['fill'],q).copy()
def cellsin(im,t,cx,cy,rx,ry,n=16):
    for j in range(n):
        a,b,c_,d,e=RR[120+j];an=a*6.283+t*.5*(1 if d>.5 else -1);r=.25+.55*b;x=cx+rx*r*math.cos(an);y=cy+ry*r*math.sin(an);M.spr(im,RB[0][int(j+t*3)%8],x,y)
# clot that leaves
def _clot():
    h,w=110,130;yy,xx=np.mgrid[0:h,0:w].astype(float);n=noise(h,w,9,3);n2=noise(h,w,4,8);u=(xx-65)/50;v=(yy-55)/40;r=np.hypot(u,v)+.07*n+.02*n2;m=r<1;z=np.sqrt(np.clip(1-r**2,0,1));f=np.clip(.40+.30*z-.24*(u*.6+v*.75)+.07*n+.05*n2+.35*(np.hypot(u+.34,v+.42)<.10),0,.99);a=ramp_(f,hx('12030a 2a0612 480c1a 6c1622 8e262c b0403e d8786a f8c0b0'));e=m&~(cv2.erode(m.astype(np.uint8),np.ones((3,3)))>0);a[e]=(12,2,10);return a,m
CLO,CLM=_clot()
def clotout(im,x,y,sx,sy,rot=0.):
    a=cv2.resize(CLO,(max(4,int(130*sx)),max(4,int(110*sy))),interpolation=0);m=cv2.resize(CLM.astype(np.uint8),(a.shape[1],a.shape[0]),interpolation=0)>0;paste(im,a,m,x-a.shape[1]/2,y-a.shape[0]/2)
# ------------------------------------------------- arm with a bruise
def arm(t,q):
    im=BGL.copy();dust(im,t,30,(190,220,250));o=HD['arm'];a=o['im'].copy();m=o['m'];A,B=o['a'].astype(float),o['b'].astype(float);n=noise(H,W,7,5);n2=noise(H,W,3,6);r=np.hypot((A+.92)/.34,(B-.10)/.19)+.10*n+.05*n2;g=((a@LG)/255.)
    for lim,pal,al in((1.0,'4a4a14 7a7a28 aaa446 d2c874 f0e6a8',.62),(.80,'2a1040 4c2066 743a88 a062a8 d09cc8',.82),(.46,'1c0828 3a1046 5c1e62 84387e b86aa4',.9)):
        k=m&(r<lim*q)&(DZ<al);im_=ramp(np.clip(g*.95,0,.99),hx(pal),.8);a[k]=u8(a[k]*.25+im_[k]*.75)
    s=HD['as'];dx,dy=-6,6+1.5*math.sin(t*2);z=np.roll(np.roll(m|s['m'],14,0),10,1)&(DZ<.5);im[z]=u8(im[z]*.45);paste(im,a,m,dx,dy);paste(im,s['im'],s['m'],dx,dy);return im
# ------------------------------------------------- scan room
def _sr():
    fl=Y>330+(X-150)*.10;a=ramp(np.clip(.36+.05*noise(H,W,20,4)+.03*noise(H,W,2,5)+.22*np.exp(-(((X-90)/120)**2+((Y-90)/120)**2)),0,.99),hx('0c0a2c 1a1650 2c2674 443c98 6a60b8'),.9);b=ramp(np.clip(.42+.03*noise(H,W,2,7)+.05*(((X+Y*1.6)%56)<2)-.0007*(Y-330),0,.99),hx('0a0a24 14163e 22265a 343a78 4e5698'),.9);a[fl]=b[fl];return a.astype(np.uint8)
SRM=_sr()
def scanroom(t,u):
    im=SRM.copy();d=pick(SCN,u);sh=np.roll(np.roll(d['m'],14,0),-10,1)&(DZ<.5);im[sh]=u8(im[sh]*.45);im[d['m']]=d['im'][d['m']];dust(im,t,20,(200,200,255));return im
# ------------------------------------------------- phones
def call(v,t,k,x,y,ttl,t0,ok=False):
    """a caller tile with a face"""
    u=ss(t,t0,t0+.2)
    if u<=0:return
    w,h=226,150;x=int(x+(1-u)*280*(1 if k else -1));x0=x
    r=np.array([28,40,92] if k==0 else [20,72,82]);xs=slice(max(0,x0),min(VW,x0+w));v[y+5:y+h+5,max(0,x0+5):min(VW,x0+w+5)]=(6,6,18);v[y-2:y+h+2,max(0,x0-2):min(VW,x0+w+2)]=(214,224,240);v[y:y+h,xs]=ramp_(np.clip(.35+.3*(1-np.mgrid[0:h,0:VW][0]/h),0,.99),np.stack([r*.7,r,r*1.35]))[:,xs]
    d=FC['doc'][k];a=paint(d['im'],d['P'].astype(float),d['face'],.95 if (t*.5+k*.4)%1>.05 else .06,.25,(0,0),1,0,0);m=d['m'].copy();a=a[:h];m=m[:h];paste(v[y:y+h],np.zeros_like(a)+np.array(INK,np.uint8),cv2.dilate(m.astype(np.uint8),np.ones((3,3)))>0,x0-12,4);paste(v[y:y+h],a,m,x0-12,4)
    cx,cy=x0+w-46,y+46;g=(70,220,140);ri=(t*1.7)%1;
    if 30<cx<VW-20:
        for i in range(2):rr=int(22+16*((ri+i*.5)%1));cv2.circle(v,(cx,cy),rr,(130,236,190),1)
        cv2.circle(v,(cx,cy),21,INK,-1);cv2.circle(v,(cx,cy),19,g,-1);p=bez([(cx-9,cy-9),(cx-9,cy+4),(cx-4,cy+9),(cx+9,cy+9)],12).round().astype(np.int32);cv2.polylines(v,[p],False,(255,255,255),5);cv2.circle(v,(cx-9,cy-8),4,(255,255,255),-1);cv2.circle(v,(cx+9,cy+8),4,(255,255,255),-1)
    if u>.95:
        W_=12*len(ttl)+14;bx=x0+w-W_-6;v[y+h-36:y+h-6,bx:bx+W_]=INK;txt(v,(bx+W_//2+1,y+h-20),ttl,VT(32),(255,244,220),'mm')
# ------------------------------------------------- theatre doors at the end of the corridor
def _doors():
    im=np.zeros((H,W,3));f=.40+.05*noise(H,W,20,3)+.02*noise(H,W,2,4);wall=ramp(np.clip(f+.18*np.exp(-(((X-150)/120)**2+((Y-70)/90)**2)),0,.99),hx('0a0c2a 141a46 222e66 344684 4e66a2'),.9);fl=ramp(np.clip(.38+.02*noise(H,W,2,8)+.30*np.exp(-((X-150)/70)**2)*np.exp(-(Y-430)/60)*(Y>430)+.06*(np.abs((X-150)/(Y-300+1e-3)*6%1)<.05),0,.99),hx('080a20 121838 202a56 36487a 5a74a0 8aa6c2'),.9);im=np.where((Y>430)[...,None],fl,wall)
    k=(X>38)&(X<262)&(Y>96)&(Y<432);im[k]=INK;k=(X>41)&(X<259)&(Y>99)&(Y<432);im[k]=(120,134,170)
    for s in(-1,1):
        x0,x1=(50,149) if s<0 else (151,250);k=(X>x0)&(X<x1)&(Y>108)&(Y<430);v=np.clip(.55-.25*(X-x0)/99+.03*noise(H,W,3,9)-.0004*(Y-108)+.02*np.sin(Y*1.1),0,.99);p=ramp(v,hx('0c3a48 145a68 22808a 3ca6a8 72cac2 b0e8dc'),.8);im[k]=p[k];e=k&((X<x0+3)|(X>x1-3)|(Y<111));im[e]=(10,44,54)
        cx=(x0+x1)/2;d=np.hypot(X-cx,Y-206);im[d<34]=INK;im[d<31]=(176,190,206);im[d<27]=INK;w=d<25;g=ramp(np.clip(.70+.25*(1-d/25)-.3*((X+Y-cx-206)%30<3)*0,0,.99),hx('6a5a2a c89a3a ffd470 fff0c0 fffbe8'),.8);im[w]=g[w];k=(np.abs(X-(x1-14 if s<0 else x0+14))<4)&(Y>262)&(Y<330);im[k]=(214,224,232);k=(X>x0+4)&(X<x1-4)&(Y>384)&(Y<424);im[k]=ramp(np.clip(.6-.2*(X-x0)/99+.05*noise(H,W,3,2),0,.99),hx('4a5674 707e9c 9cacc4 ccd8e4'),.8)[k]
    im=u8(im);im[62:96,84:216]=INK;im[65:93,87:213]=(196,60,40);im[65:68,87:213]=(255,150,110);txt(im,(151,80),'THEATRE',VT(32),(255,240,214),'mm');return im
DOORS=_doors()
def doors(t):
    im=DOORS.copy();dust(im,t,20,(255,230,170))
    for s in(100,200):                                       # someone in scrubs passes behind the glass
        x=s+((t*30+s)%120)-60;k=(np.hypot(X-s,Y-206)<25);b=k&((((X-x)/11)**2+((Y-200)/11)**2<1)|((np.abs(X-x)<17)&(Y>212)));im[b]=u8(im[b]*.35+np.array([20,70,90])*.65)
    return im
# ------------------------------------------------- gloves
def glove(im,k,x,y,sc=.8,rot=0.,flip=False,tool=None,cutq=0.):
    o=HD[k];piv=tuple(np.mean([o['jp'][1][3],o['jp'][2][3]],0));a,m=wide(o['im'],o['m'],110) if not flip else (o['im'],o['m']);a,m=warp(a,m,x,y,sc,rot,flip,piv)
    if tool=='sc':                                          # small stitch scissors, closed or open
        for s in(-1,1):
            b_=math.radians(204);an=b_+s*(.03+.17*(1-cutq));pv=np.array([x,y])+30*np.array([math.cos(b_),math.sin(b_)]);p0=pv-34*np.array([math.cos(an),math.sin(an)]);p1=pv+30*np.array([math.cos(an),math.sin(an)]);cv2.circle(im,tuple((p0+[4,2]).astype(int)),9,INK,7);cv2.circle(im,tuple((p0+[4,2]).astype(int)),9,(196,208,224),4);cv2.line(im,tuple(p0.astype(int)),tuple(p1.astype(int)),INK,8);cv2.line(im,tuple(p0.astype(int)),tuple(p1.astype(int)),(176,190,208),5);cv2.line(im,tuple((p0-[0,1]).astype(int)),tuple((p1-[0,1]).astype(int)),(244,250,255),2)
    sh=np.roll(np.roll(m,8,0),5,1)&~m&(DZ<.5);im[sh]=u8(im[sh]*.5);im[m]=a[m]
